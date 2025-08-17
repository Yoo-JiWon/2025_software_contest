from flask import Flask, request, render_template
from drug_emojis import drug_emoji_dict

app = Flask(__name__)

def detect_drug_emojis(text):
    detected = []
    score = 0
    for emoji, meaning in drug_emoji_dict.items():
        if emoji in text:
            detected.append((emoji, meaning))
            score += 30   # 기본 점수
    return detected, score

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    if request.method == "POST":
        text = request.form.get("text", "")
        detected, score = detect_drug_emojis(text)
        if detected:
            result = {
                "input": text,
                "detected": detected,
                "score": score,
                "status": "🚨 위험" if score >= 50 else "⚠️ 주의"
            }
        else:
            result = {"input": text, "detected": [], "score": 0, "status": "✅ 안전"}
    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
