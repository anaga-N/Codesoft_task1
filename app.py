"""Web page for the rule-based chatbot."""
import os

from flask import Flask, jsonify, render_template_string, request, session

from chatbot import reply

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY") or os.urandom(24)

PAGE = """
<!doctype html>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Rule-Based Chatbot</title>
<style>
  body { font-family: sans-serif; max-width: 500px; margin: 30px auto; padding: 0 12px; }
  #chat { border: 1px solid #ccc; height: 350px; overflow-y: auto; padding: 10px; }
  form { display: flex; gap: 6px; margin-top: 8px; }
  input { flex: 1; padding: 8px; }
</style>
<h2>Rule-Based Chatbot</h2>
<div id="chat"><p><b>Bot:</b> Hello! Type 'help' to see what I can do.</p></div>
<form id="form">
  <input id="box" placeholder="Type a message" autocomplete="off" required>
  <button>Send</button>
</form>
<script>
  const chat = document.getElementById("chat");
  const box = document.getElementById("box");
  function show(who, text) {
    const line = document.createElement("p");
    line.textContent = who + ": " + text;
    chat.appendChild(line);
    chat.scrollTop = chat.scrollHeight;
  }
  document.getElementById("form").onsubmit = async (event) => {
    event.preventDefault();
    const message = box.value;
    box.value = "";
    show("You", message);
    try {
      const response = await fetch("/chat", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({message})
      });
      show("Bot", (await response.json()).reply);
    } catch (error) {
      show("Bot", "Could not reach the server. Please try again.");
    }
  };
</script>
"""


@app.route("/")
def home():
    return render_template_string(PAGE)


@app.route("/chat", methods=["POST"])
def chat():
    message = (request.get_json(silent=True) or {}).get("message", "")
    memory = dict(session.get("memory", {}))
    answer = reply(message, memory)
    session["memory"] = memory
    return jsonify(reply=answer)


if __name__ == "__main__":
    app.run()
