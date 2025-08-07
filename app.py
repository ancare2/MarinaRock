# app.py
from flask import Flask, request, jsonify
import feedparser
import openai
import os

app = Flask(__name__)


openai.api_key = os.getenv("OPENAI_API_KEY")

# Cambia esto por tu URL del feed del blog
BLOG_FEED_URL = "https://marinarockk.blogspot.com/feeds/posts/default?alt=rss"

def get_blog_posts():
    feed = feedparser.parse(BLOG_FEED_URL)
    posts = []
    for entry in feed.entries:
        posts.append(f"Título: {entry.title}\nContenido: {entry.summary}")
    return "\n\n".join(posts)

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message")
    blog_content = get_blog_posts()

    prompt = f"""Actúa como un asistente inteligente del blog. Basado en el siguiente contenido del blog, responde preguntas del usuario:

{blog_content}

Usuario: {user_message}
Asistente:"""

    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",  # O "gpt-4" si tienes acceso
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    reply = response.choices[0].message["content"]
    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
