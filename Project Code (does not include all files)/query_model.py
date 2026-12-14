import json
import sys
import urllib.request
import urllib.error

PORT = int(sys.argv[1])
MODEL = sys.argv[2] if len(sys.argv) > 2 else os.environ.get("MODEL_NAME", "qwen3.5-4b")
ONE_SHOT_PROMPT = None
if "--prompt" in sys.argv:
    idx = sys.argv.index("--prompt")
    if idx+1 < len("--prompt"):
        ONE_SHOT_PROMPT = sys.argv[idx+1]
URL = f"http://127.0.0.1:{PORT}/v1/chat/completions"

def send_chat(messages):
    body = {
        "model": MODEL,
        "messages": messages,
        "max_tokens": 1500,
        "temperature": 0.7,
        "top_p": 0.8,
        "chat_template_kwargs": {
            "enable_thinking": False
        }
    }
    request = urllib.request.Request(
        URL,
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json"}
    )
    with urllib.request.urlopen(request, timeout=600) as response:
        result = json.loads(response.read())

    return result["choices"][0]["message"]["content"]

if ONE_SHOT_PROMPT is not None:
    answer = send_chat([{"role": "user", "content": ONE_SHOT_PROMPT}])
    print(answer)
    sys.exit(0)

messages = []
print(f"Connected to {MODEL} on port {PORT}")
print("Type 'exit' to quit.\n")

while True:
    prompt = input("You: ").strip()

    if prompt.lower() in ("exit", "quit"):
        break

    if not prompt:
        continue

    messages.append({"role": "user", "content": prompt})

    try:
        answer = send_chat(messages)
        print(f"\nQwen: {answer}\n")

        messages.append({
            "role": "assistant",
            "content": answer
        })

    except Exception as e:
        print(f"\nRequest failed: {e}\n")
        messages.pop()
