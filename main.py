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

#

@app.post('/start')
def start_post():
    return "post start successful"

@app.get('/status')
def status_get():
    return "get status successful"

@app.delete('/exit')
def exit_delete():
    return "delete exit sucecssful"

@app.post('/guess')
def guess_post():
    return "post guess successful"

@app.put('/highscore')
def highscore_put():
    return "put highscore successful"

@app.get('/highscore')
def highscore_get():
    return "get highscore successful"

@app.delete('/highscore')
def highscore_delete():
    return "delete highscore successful"