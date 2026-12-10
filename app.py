from flask import Flask, request, render_template_string
from openai import OpenAI
import os

app = Flask(__name__)

API_KEY = os.environ.get("OPENAI_API_KEY", "PASTE-YOUR-KEY-HERE")
USE_GPT = API_KEY.startswith("sk-")

if USE_GPT:
    client = OpenAI(api_key=API_KEY)

def local_answer(q):
    q_low = q.lower()
    if "love" in q_low or "boyfriend" in q_low or "girlfriend" in q_low or "crush" in q_low:
        return "Love advice from Merlyne and Levy: Talk honestly. If he/she respects you, listens to you, and makes you feel safe, that is real love. Don't rush. Watch actions, not just words. What happened in your love life?"
    if "money" in q_low or "ksh" in q_low or "business" in q_low or "job" in q_low:
        return "Money advice: Start small. Save 20% of anything you get. In Kenya, you can start with M-PESA, selling clothes, hair, or food on TikTok. Don't borrow to show off. What business do you want to start?"
    if "school" in q_low or "exam" in q_low or "study" in q_low or "kcse" in q_low:
        return "School advice: Study 1 hour every day, not 10 hours one day. Read, write notes, teach someone else. For KCSE, past papers are the secret. What subject is hard for you?"
    if "sad" in q_low or "depress" in q_low or "stress" in q_low or "lonely" in q_low:
        return "We are here for you. Feeling sad is normal. Talk to someone you trust, take a walk, drink water. You are not alone. What is making you sad?"
    if "hello" in q_low or q_low.strip() == "hi":
        return "Hello! Welcome to Ask Merlyne and Levy! Ask me ANYTHING about Love, Life, School, Money. I am here for you!"
    return f"Great question about '{q}'! As Merlyne and Levy, my advice is: Take it one step at a time. Be honest, be kind, and keep working hard. Tell me more details so I can help you better."

def ask_gpt(question):
    if USE_GPT:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are Merlyne and Levy, a friendly Kenyan AI for young people. Help with Love, Life, School, Money. Speak simple, warm English. Use Ksh, M-PESA, KCSE examples. Be kind, short, helpful. End with a question."},
                {"role": "user", "content": question}
            ]
        )
        return response.choices[0].message.content
    return local_answer(question)

HTML = """
<!DOCTYPE html>
<html><head><title>Ask Merlyne and Levy</title>
<style>
body{font-family:Arial;background:#f5f5f5;margin:0}
.header{background:#000;color:#fff;text-align:center;padding:25px}
.header h1{margin:0;font-size:32px}
.header p{color:#ffd700}
.box{max-width:650px;margin:20px auto;background:white;padding:20px;border-radius:15px}
input{width:75%;padding:12px;border-radius:8px;border:1px solid #ccc}
button{background:#25D366;color:white;padding:12px 18px;border:none;border-radius:8px;cursor:pointer;font-weight:bold}
.ai{background:#e8f5e9;padding:15px;border-radius:10px;margin-top:15px;white-space:pre-wrap}
</style></head>
<body>
<div class="header"><h1>ASK MERLYNE AND LEVY</h1><p>Love Life School Money - Ask Anything!</p></div>
<div class="box">
<h2>Ask AI - ALL Topics</h2>
<form method="POST">
<input name="q" placeholder="Ask about Love, Life, School, Money..." required>
<button>Send to AI</button>
</form>
{% if reply %}
<div class="ai"><b>Merlyne & Levy AI:</b><br><br>{{ reply }}</div>
{% endif %}
<p style="text-align:center;margin-top:20px"><b>Weekly: Ksh 130 | Monthly: Ksh 450</b><br>M-PESA: 0701 417 939<br>Follow on TikTok @MerlyneAndLevy</p>
</div></body></html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    reply = None
    if request.method == "POST":
        q = request.form.get("q", "")
        reply = ask_gpt(q)
    return render_template_string(HTML, reply=reply)

if __name__ == "__main__":
    app.run(debug=True)
