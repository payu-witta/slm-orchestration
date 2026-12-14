#!/bin/bash -l
# qwen_vllm.sh (v3) - Serve Qwen3.5-4B with vLLM (via Apptainer) on Unity and run a test prompt.
# Everything (container image, model, caches, logs, results) is stored in the folder this script is in.
# No venv is needed: vLLM, PyTorch, CUDA libs and the Hugging Face downloader all live in the container.
#
# Usage (run from the folder containing this script):
#   STAGE=here bash ./qwen_vllm.sh     # prep (image pull + model download) in THIS CPU session, then submit the GPU job
#   STAGE=status bash ./qwen_vllm.sh   # show what's running, what's finished, and the latest result
#   bash ./qwen_vllm.sh                # submit both prep (CPU) and serve (GPU) as batch jobs instead
#   STAGE=local bash ./qwen_vllm.sh    # run everything right here (this session must have a GPU)
#
# Re-running is safe: the image pull is skipped once the .sif exists, leftovers from a crashed
# build are cleaned up automatically, and the model download resumes/skips.

set -eo pipefail

# ------------------------------- Settings -------------------------------
# Logs and test results go in logs/ and results/ next to this script.
# (Batch jobs run a spooled copy of the script, so they receive this path via OUT_DIR.)
OUT_DIR="${OUT_DIR:-$(cd "$(dirname "$0")" && pwd)}"
IMAGE="docker://vllm/vllm-openai:latest"
HF_MODEL="Qwen/Qwen3.5-4B"
SERVED_NAME="qwen3.5-4b"
MAX_LEN=8192
GPU_PARTITION="gpu-preempt"   # use "gpu" (and a longer GPU_TIME) for runs over 2 hours
GPU_TIME="01:00:00"
KEEP_SERVER_UP=true        # true = keep serving after the test until the job's time limit
PROMPT="Write a simple HTML and JavaScript file for a counter app."
# ------------------------------------------------------------------------

# Ignore any active venv/conda env so it can't leak into the container or the batch jobs.
for env_dir in "${VIRTUAL_ENV:-}" "${CONDA_PREFIX:-}"; do
  if [[ -n "$env_dir" ]]; then
    PATH=$(tr ':' '\n' <<<"$PATH" | grep -vxF "$env_dir/bin" | paste -sd: -)
  fi
done
unset VIRTUAL_ENV CONDA_PREFIX PYTHONHOME PYTHONPATH

load_apptainer() {
  if ! command -v apptainer >/dev/null; then
    type module >/dev/null 2>&1 || source /etc/profile
    module load apptainer/latest
  fi
}

setup_paths() {
  SIF="$BASE/vllm-openai.sif"
  MODEL_DIR="$BASE/models/Qwen3.5-4B"
  export APPTAINER_CACHEDIR="$BASE/apptainer/cache"
  # Build on the node's local disk when it has room: far faster than network storage.
  local tmp_root="${TMPDIR:-/tmp}" free_gb
  free_gb=$(df -BG --output=avail "$tmp_root" 2>/dev/null | tail -n 1 | tr -dc '0-9')
  if [[ "${free_gb:-0}" -ge 40 ]]; then
    APPTAINER_TMPDIR="$tmp_root/apptainer-$(id -un)"; export APPTAINER_TMPDIR
  else
    export APPTAINER_TMPDIR="$BASE/apptainer/tmp"
  fi
}

prep() {
  load_apptainer
  mkdir -p "$APPTAINER_CACHEDIR" "$APPTAINER_TMPDIR" "$BASE/models" "$BASE/hf"
  if [[ ! -f "$SIF" ]]; then
    if ! pgrep -u "$(id -u)" -f 'apptainer pull' >/dev/null; then
      rm -rf "$BASE/apptainer/tmp"/build-temp-* "$APPTAINER_TMPDIR"/build-temp-* "$SIF.partial"
    fi
    echo "[prep] Building in: $APPTAINER_TMPDIR"
    echo "[prep] Pulling $IMAGE (one-time, roughly 30-60 min; long quiet stretches are normal)..."
    apptainer pull --force "$SIF.partial" "$IMAGE"
    mv "$SIF.partial" "$SIF"
    apptainer cache clean --force >/dev/null 2>&1 || true   # layer cache isn't needed once the .sif exists
  else
    echo "[prep] Image already present: $SIF"
  fi
  echo "[prep] Downloading $HF_MODEL to $MODEL_DIR ..."
  HF_CLI=$(apptainer exec "$SIF" sh -c 'command -v hf || command -v huggingface-cli')
  apptainer exec --bind "$BASE" --env HF_HOME="$BASE/hf" "$SIF" \
    "$HF_CLI" download "$HF_MODEL" --local-dir "$MODEL_DIR"
  echo "[prep] Done."
}

serve() {
  load_apptainer
  [[ -f "$SIF" && -f "$MODEL_DIR/config.json" ]] || { echo "Image or model missing - prep didn't finish."; exit 1; }

  echo "[serve] Node: $(hostname)"
  nvidia-smi --query-gpu=name,memory.total,compute_cap --format=csv
  apptainer exec --nv --env PYTHONNOUSERSITE=1 "$SIF" python3 -c "import torch; print('CUDA available:', torch.cuda.is_available()); print(torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'No GPU')"

  PORT=$((20000 + RANDOM % 20000))
  JOB="${SLURM_JOB_ID:-local}"
  VLLM_LOG="$OUT_DIR/logs/vllm-$JOB.log"
  echo "[serve] Starting vLLM on port $PORT (server log: $VLLM_LOG)"
  apptainer exec --nv --bind "$BASE" \
    --env HF_HUB_OFFLINE=1 --env PYTHONNOUSERSITE=1 \
    "$SIF" vllm serve "$MODEL_DIR" \
      --served-model-name "$SERVED_NAME" \
      --host 127.0.0.1 --port "$PORT" \
      --max-model-len "$MAX_LEN" \
      --max-num-seqs 4 \
      --reasoning-parser qwen3 \
      --language-model-only > "$VLLM_LOG" 2>&1 &
  VLLM_PID=$!
  trap 'kill $VLLM_PID 2>/dev/null || true' EXIT

  echo "[serve] Waiting for the server to come up (up to 15 min)..."
  for _ in $(seq 180); do
    curl -sf "http://127.0.0.1:$PORT/health" >/dev/null && break
    kill -0 "$VLLM_PID" 2>/dev/null || { echo "[serve] vLLM exited early. Last log lines:"; tail -n 40 "$VLLM_LOG"; exit 1; }
    sleep 5
  done
  curl -sf "http://127.0.0.1:$PORT/health" >/dev/null || { echo "[serve] Server never became ready."; tail -n 40 "$VLLM_LOG"; exit 1; }

  OUT="$OUT_DIR/results/test-$JOB"
  echo "[serve] Server ready. Sending test prompt..."
  apptainer exec --bind "$OUT_DIR" --env PYTHONNOUSERSITE=1 "$SIF" \
    python3 - "$PORT" "$SERVED_NAME" "$PROMPT" "$OUT" <<'PY'
import json, sys, urllib.request
port, model, prompt, out = sys.argv[1:]
body = {
    "model": model,
    "messages": [{"role": "user", "content": prompt}],
    "max_tokens": 2000,
    "temperature": 0.7, "top_p": 0.8, "top_k": 20, "presence_penalty": 1.5,
    "chat_template_kwargs": {"enable_thinking": False},
}
req = urllib.request.Request(f"http://127.0.0.1:{port}/v1/chat/completions",
                             data=json.dumps(body).encode(),
                             headers={"Content-Type": "application/json"})
resp = json.load(urllib.request.urlopen(req, timeout=600))
with open(out + ".json", "w") as f:
    json.dump(resp, f, indent=2)
text = resp["choices"][0]["message"]["content"]
with open(out + ".txt", "w") as f:
    f.write(text)
print(text)
PY
  echo "[serve] Saved response to $OUT.txt (full JSON in $OUT.json)"

  if [[ "$KEEP_SERVER_UP" == true ]]; then
    echo "[serve] Server stays up on $(hostname):$PORT until the time limit."
    echo "        From another terminal: srun --jobid=$JOB --overlap --pty bash   then   curl localhost:$PORT/v1/models"
    wait "$VLLM_PID"
  fi
}

submit_serve() {   # $1 = optional job ID that must finish successfully first
  local dep=()
  if [[ -n "${1:-}" ]]; then dep=(--dependency=afterok:"$1"); fi
  SERVE_ID=$(sbatch --parsable -J qwen-serve -p "$GPU_PARTITION" --gpus=1 --constraint="sm_80&vram16" \
    -c 4 --mem=32G -t "$GPU_TIME" "${dep[@]}" \
    -o "$OUT_DIR/logs/serve-%j.log" --export=ALL,STAGE=serve,BASE="$BASE",OUT_DIR="$OUT_DIR" "$0")
  echo "Submitted serve job $SERVE_ID (GPU)"
  echo "Check status:  squeue --me"
  echo "Serve log:     tail -f $OUT_DIR/logs/serve-$SERVE_ID.log"
  echo "Result:        cat $OUT_DIR/results/test-$SERVE_ID.txt"
}

status() {
  echo "== Running processes =="
  pgrep -u "$(id -u)" -af 'qwen_vllm|apptainer|mksquashfs' | grep -v "^$$ " || echo "(none)"
  echo "== Files =="
  if [[ -f "$SIF" ]]; then ls -lh "$SIF"; else echo "image: not built yet"; fi
  if [[ -f "$MODEL_DIR/config.json" ]]; then echo "model: downloaded ($(du -sh "$MODEL_DIR" | cut -f1))"; else echo "model: not downloaded yet"; fi
  echo "== Slurm jobs (ST: PD = waiting, R = running) =="
  squeue --me -o "%.10i %.12j %.3t %.10M %.10L"
  echo "== Latest log lines (here.log) =="
  tail -n 3 "$OUT_DIR/here.log" 2>/dev/null || echo "(no here.log)"
  echo "== Latest result =="
  latest=$(ls -t "$OUT_DIR"/results/*.txt 2>/dev/null | head -n 1 || true)
  if [[ -n "$latest" ]]; then echo "$latest"; else echo "(none yet)"; fi
}

# --------------------------------- Main ---------------------------------
mkdir -p "$OUT_DIR/logs" "$OUT_DIR/results"

# Big files live next to this script too (batch jobs receive the path as BASE).
BASE="${BASE:-$OUT_DIR}"
[[ -d "$BASE" ]] || { echo "Directory not found: $BASE"; exit 1; }
setup_paths

case "${STAGE:-submit}" in
  prep)  prep ;;
  serve) serve ;;
  local) prep; serve ;;
  here)  prep; submit_serve ;;
  status) status ;;
  submit)
    PREP_ID=$(sbatch --parsable -J qwen-prep -p cpu -c 8 --mem=32G -t 02:00:00 \
      -o "$OUT_DIR/logs/prep-%j.log" --export=ALL,STAGE=prep,BASE="$BASE",OUT_DIR="$OUT_DIR" "$0")
    echo "Submitted prep job  $PREP_ID  (CPU: image pull + model download)"
    echo "Prep log:      tail -f $OUT_DIR/logs/prep-$PREP_ID.log"
    submit_serve "$PREP_ID"
    ;;
  *) echo "Unknown STAGE=$STAGE (use here, status, prep, serve, local, or leave unset)"; exit 1 ;;
esac