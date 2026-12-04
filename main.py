from flask import Flask
from connect import connect

app = Flask(__name__)

@app.route("/")
def hello_world():
    return "<p>Hello, World!</p>"

@app.get('/login')
def login_get():
    connect()
    return "get login sucessful"

@app.post('/login')
def login_post():
    return "post login sucessful"


