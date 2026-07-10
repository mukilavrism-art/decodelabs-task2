from flask import Flask, render_template, request, redirect, url_for
from dotenv import load_dotenv
import google.generativeai as genai
import os

# ==========================
# Load Environment Variables
# ==========================

load_dotenv()

API_KEY = os.getenv("API_KEY")

if not API_KEY:
    raise Exception("API_KEY not found in .env file")

# ==========================
# Configure Gemini
# ==========================

genai.configure(api_key=API_KEY)

model = genai.GenerativeModel("models/gemini-2.5-flash")

chat = model.start_chat(history=[])

# ==========================
# Flask App
# ==========================

app = Flask(__name__)

chat_history = []

# ==========================
# Home
# ==========================

@app.route("/", methods=["GET", "POST"])
def home():

    global chat_history

    if request.method == "POST":

        user_message = request.form.get("message", "").strip()

        if user_message:

            try:

                response = chat.send_message(user_message)

                bot_reply = response.text.replace("*", "")

            except Exception as e:

                error = str(e)

                if "429" in error:

                    bot_reply = (
                        "⚠ Gemini API quota exceeded.\n\n"
                        "Please wait for some time or use another API Key."
                    )

                elif "permission" in error.lower():

                    bot_reply = (
                        "❌ Invalid API Key.\n"
                        "Please check your .env file."
                    )

                elif "connection" in error.lower():

                    bot_reply = (
                        "🌐 Internet connection error.\n"
                        "Please check your network."
                    )

                else:

                    bot_reply = error

            chat_history.append(
                {
                    "user": user_message,
                    "bot": bot_reply
                }
            )

    return render_template(
        "index.html",
        chats=chat_history
    )

# ==========================
# Clear Chat
# ==========================

@app.route("/clear")
def clear():

    global chat
    global chat_history

    chat = model.start_chat(history=[])

    chat_history.clear()

    return redirect(url_for("home"))

# ==========================
# Run Flask
# ==========================

if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )