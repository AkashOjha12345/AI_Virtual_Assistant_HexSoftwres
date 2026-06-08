from flask import Flask, render_template, request, jsonify
from assistant.chatbot import get_response
from assistant.reminder import add_reminder, get_reminders
from assistant.voice_assistant import listen, speak
from assistant.users import register_user, authenticate_user


app = Flask(__name__)
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/assistant")
def assistant():
    return render_template("assistant.html")


@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        ok, msg = register_user(username, password)
        if ok:
            return render_template('login.html', message='Registration successful. Please log in.')
        return render_template('register.html', error=msg)
    return render_template('register.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        if authenticate_user(username, password):
            return render_template('assistant.html', user=username)
        return render_template('login.html', error='Invalid username or password')
    return render_template('login.html')

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json["message"]
    response = get_response(user_message)
    return jsonify({"response": response})


@app.route("/reminders")
def reminders():
    reminders_list = get_reminders()
    return jsonify(reminders=reminders_list)

@app.route("/listen")
def listen_route():
    text = listen()
    return jsonify(text=text)

@app.route("/speak", methods=["POST"])
def speak_route():
    text = request.json.get("text", "")
    if not text:
        return jsonify(status="error", error="No text provided"), 400
    speak(text)
    return jsonify(status="ok", text=text)

if __name__ == "__main__":
    app.run(debug=True)