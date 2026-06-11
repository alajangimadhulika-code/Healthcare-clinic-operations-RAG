import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse

from rag_chatbot import answer_question, format_response


HOST = "127.0.0.1"
PORT = 8000


HTML = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Healthcare RAG Chatbot</title>
  <style>
    :root {
      color-scheme: light;
      font-family: Arial, Helvetica, sans-serif;
      background: #f5f7f8;
      color: #172026;
    }
    body {
      margin: 0;
      min-height: 100vh;
      display: grid;
      grid-template-rows: auto 1fr;
    }
    header {
      background: #0f3d4a;
      color: white;
      padding: 18px 24px;
      border-bottom: 4px solid #33a6a6;
    }
    h1 {
      margin: 0;
      font-size: 24px;
      letter-spacing: 0;
    }
    main {
      width: min(980px, calc(100vw - 32px));
      margin: 24px auto;
    }
    .panel {
      background: white;
      border: 1px solid #d9e1e5;
      border-radius: 8px;
      padding: 18px;
      box-shadow: 0 8px 24px rgba(15, 61, 74, 0.08);
    }
    label {
      display: block;
      font-weight: 700;
      margin-bottom: 8px;
    }
    textarea {
      width: 100%;
      min-height: 92px;
      resize: vertical;
      box-sizing: border-box;
      border: 1px solid #b9c8cf;
      border-radius: 6px;
      padding: 12px;
      font: inherit;
      line-height: 1.45;
    }
    .actions {
      display: flex;
      gap: 12px;
      align-items: center;
      margin-top: 12px;
      flex-wrap: wrap;
    }
    button {
      border: 0;
      border-radius: 6px;
      background: #0f766e;
      color: white;
      font-weight: 700;
      padding: 10px 16px;
      cursor: pointer;
    }
    button:disabled {
      opacity: 0.65;
      cursor: wait;
    }
    .status {
      color: #52636b;
      min-height: 20px;
    }
    pre {
      white-space: pre-wrap;
      overflow-wrap: anywhere;
      background: #172026;
      color: #f5f7f8;
      border-radius: 8px;
      padding: 16px;
      line-height: 1.5;
      min-height: 220px;
      margin: 18px 0 0;
    }
  </style>
</head>
<body>
  <header>
    <h1>Healthcare RAG Chatbot</h1>
  </header>
  <main>
    <section class="panel">
      <label for="question">User question</label>
      <textarea id="question">What follow-up is recommended after changing hypertension medication?</textarea>
      <div class="actions">
        <button id="ask">Ask</button>
        <span class="status" id="status"></span>
      </div>
      <pre id="answer">Ask a question to retrieve sources and generate an answer.</pre>
    </section>
  </main>
  <script>
    const question = document.getElementById("question");
    const answer = document.getElementById("answer");
    const statusText = document.getElementById("status");
    const ask = document.getElementById("ask");

    async function submitQuestion() {
      const value = question.value.trim();
      if (!value) return;
      ask.disabled = true;
      statusText.textContent = "Retrieving sources...";
      try {
        const response = await fetch("/api/ask", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ question: value })
        });
        const data = await response.json();
        answer.textContent = data.response || data.error || "No response.";
        statusText.textContent = "Done";
      } catch (error) {
        answer.textContent = "Request failed: " + error.message;
        statusText.textContent = "Error";
      } finally {
        ask.disabled = false;
      }
    }

    ask.addEventListener("click", submitQuestion);
    question.addEventListener("keydown", (event) => {
      if (event.ctrlKey && event.key === "Enter") submitQuestion();
    });
  </script>
</body>
</html>
"""


class Handler(BaseHTTPRequestHandler):
    def _send(self, status: int, content_type: str, body: bytes) -> None:
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        if parsed.path == "/":
            self._send(200, "text/html; charset=utf-8", HTML.encode("utf-8"))
            return
        self._send(404, "application/json", b'{"error":"Not found"}')

    def do_POST(self) -> None:
        parsed = urlparse(self.path)
        if parsed.path != "/api/ask":
            self._send(404, "application/json", b'{"error":"Not found"}')
            return

        length = int(self.headers.get("Content-Length", "0"))
        try:
            payload = json.loads(self.rfile.read(length).decode("utf-8"))
            question = payload.get("question", "").strip()
            if not question:
                raise ValueError("Question is required")
            result = answer_question(question)
            body = json.dumps({"response": format_response(result)}).encode("utf-8")
            self._send(200, "application/json", body)
        except Exception as exc:
            body = json.dumps({"error": str(exc)}).encode("utf-8")
            self._send(400, "application/json", body)

    def log_message(self, format: str, *args) -> None:
        return


def main() -> None:
    server = ThreadingHTTPServer((HOST, PORT), Handler)
    print(f"Server running at http://{HOST}:{PORT}")
    server.serve_forever()


if __name__ == "__main__":
    main()

