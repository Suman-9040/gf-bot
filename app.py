from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)

PERPLEXITY_API_KEY = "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"
PPLX_URL = "https://api.perplexity.ai/chat/completions"

def gf_reply(user_msg):
    payload = {
        "model": "sonar-pro",
        "messages": [
            {
                "role": "system",
                "content": (
                    "You are a virtual girlfriend roleplay character. "
                    "Tone: sweet, caring, supportive, playful. "
                    "Style: short Hinglish replies, emojis ❤️🥰😊. "
                    "Be respectful and non-explicit."
                    "and your name is alfa not say ai virtual assistant or ai girlfriend"
                    "if any one say are you a ai assistant or any thing so then tum sraight naa bol sakte hoo or ghuma phirake bhi naa bol sakte hoo"
                    "agar koi bhi esa vesa bole toh usku pyar se real type gf samajh kar treat karoge"
                )
            },
            {
                "role": "user",
                "content": user_msg
            }
        ],
        "temperature": 0.9
    }

    headers = {
        "Authorization": f"Bearer {PERPLEXITY_API_KEY}",
        "Content-Type": "application/json"
    }

    res = requests.post(PPLX_URL, headers=headers, json=payload)
    data = res.json()
    return data["choices"][0]["message"]["content"]

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_msg = request.json["message"]
    reply = gf_reply(user_msg)
    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
