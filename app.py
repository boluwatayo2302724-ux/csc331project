# app.py
from flask import Flask, render_template, request
import requests
import os

app = Flask(__name__)

# === Groq API (free tier, open-source LLMs) ===
GROQ_API_KEY = os.getenv("GROQ_API_KEY")          # set in Render env vars
GROQ_ENDPOINT = "https://api.groq.com/openai/v1/chat/completions"

@app.route("/", methods=["GET", "POST"])
def index():
    answer = None
    if request.method == "POST":
        question = request.form.get("question", "").strip()
        if question:
            payload = {
                "model": "llama3-8b-8192",          # any non-ChatGPT model on Groq
                "messages": [{"role": "user", "content": question}],
                "temperature": 0.7,
                "max_tokens": 1024
            }
            headers = {
                "Authorization": f"Bearer {GROQ_API_KEY}",
                "Content-Type": "application/json"
            }
            try:
                resp = requests.post(GROQ_ENDPOINT, json=payload, headers=headers, timeout=30)
                resp.raise_for_status()
                data = resp.json()
                answer = data["choices"][0]["message"]["content"]
            except Exception as e:
                answer = f"API error: {e}"
    return render_template("index.html", answer=answer)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 5000)))