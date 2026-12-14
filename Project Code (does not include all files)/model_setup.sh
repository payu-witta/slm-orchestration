#!/bin/bash

set -euo pipefail

# Locate project relative to this script
PROJECT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
PORT="${PORT:-38303}"
MODEL_PATH="${MODEL_PATH:-$PROJECT_DIR/models/Qwen3.5-4B}"
SERVED_MODEL_NAME="${SERVED_MODEL_NAME:-qwen3.5-4b}"
MAX_MODEL_LEN="${MAX_MODEL_LEN:-8192}"

# If not already in a Slurm allocation, request one.
if [[ -z "${SLURM_JOB_ID:-}" ]]; then
    echo "Requesting GPU allocation..."
    
    exec salloc -p gpu-preempt \
        --gpus=1 \
        --constraint="sm_80&vram16" \
        -c 4 --mem=16G -t 02:00:00 \
        srun --ntasks=1 --cpus-per-task=4 --pty \
        env MODEL_PATH="$MODEL_PATH" SERVED_MODEL_NAME="$SERVED_MODEL_NAME" MAX_MODEL_LEN="$MAX_MODEL_LEN" PORT="$PORT" \
        "$PROJECT_DIR/model_setup.sh"
fi

cd "$PROJECT_DIR"
mkdir -p "$PROJECT_DIR/logs"

# Verify the GPU is compatible with the requested setup.
GPU_NAME="$(nvidia-smi --query-gpu=name --format=csv,noheader | head -n 1)"
echo "Allocated GPU: $GPU_NAME"

if [[ "$GPU_NAME" != *"A16"* && "$GPU_NAME" != *"RTX A4000"* ]]; then
    echo "ERROR: This GPU isn't the expected A16 / RTX A4000 class."
    echo "Please launch from a Unity login shell, not the GTX TITAN X VS Code allocation."
    exit 1
fi

# Verify existing files.
[[ -f vllm-openai.sif ]] || { echo "Missing Apptainer image"; exit 1; }
[[ -d "$MODEL_PATH" ]] || { echo "Missing model directory: $MODEL_PATH"; exit 1; }
[[ -f "$MODEL_PATH/config.json" ]] || { echo "Missing config.json in model directory: $MODEL_PATH"; exit 1; }
[[ -f query_model.py ]] || { echo "Missing query_model.py"; exit 1; }

# Start vLLM.
echo "Starting vLLM server on port $PORT with model $MODEL_PATH (served as $SERVED_MODEL_NAME)..."
apptainer exec --nv --bind "$PROJECT_DIR" \
    --env HF_HUB_OFFLINE=1 \
    --env PYTHONNOUSERSITE=1 \
    "$PROJECT_DIR/vllm-openai.sif" \
    vllm serve "$MODEL_PATH" \
        --served-model-name "$SERVED_MODEL_NAME" \
        --host 127.0.0.1 \
        --port "$PORT" \
        --max-model-len "$MAX_MODEL_LEN" \
        --max-num-seqs 4 \
        --reasoning-parser qwen3 \
        --language-model-only \
    > logs/vllm-interactive.log 2>&1 &

SERVER_PID=$!

cleanup() {
    echo "Stopping Qwen server..."
    kill "$SERVER_PID" 2>/dev/null || true
    wait "$SERVER_PID" 2>/dev/null || true
}

trap cleanup EXIT
trap 'exit 130' INT
trap 'exit 143' TERM

# Wait for server readiness.
echo "Waiting for vLLM to become ready..."
READY=false

for i in $(seq 1 120); do
    if curl -fsS "http://127.0.0.1:$PORT/health" >/dev/null 2>&1; then
        READY=true
        break
    fi

    if ! kill -0 "$SERVER_PID" 2>/dev/null; then
        echo "ERROR: vLLM exited unexpectedly."
        tail -n 50 logs/vllm-interactive.log
        exit 1
    fi

    sleep 2
done

if [[ "$READY" != true ]]; then
    echo "ERROR: Server did not become ready within 4 minutes."
    tail -n 50 logs/vllm-interactive.log
    exit 1
fi

echo "Qwen is ready!"
echo "API endpoint: http://127.0.0.1:$PORT/v1"
echo "Model: $SERVED_MODEL_NAME ($MODEL_PATH)"
echo "Press Ctrl+C to stop the server."

wait "$SERVER_PID"