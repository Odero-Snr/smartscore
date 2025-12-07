from flask import Flask, request

app = Flask(__name__)

@app.route('/callback', methods=['POST'])
def callback():
    data = request.json
    print("Received Callback:", data)
    return {"ResultCode":0,"ResultDesc":"Callback received successfully"}

@app.route('/')
def home():
    return "Smartscore is live!"
