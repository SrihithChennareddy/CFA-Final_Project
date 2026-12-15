from flask import Flask
app = Flask(__name__)

from countries import ReadRandomCountry
from countries import ReadCountryDetails

#connection = connect()
#cursor = connection.cursor()

@app.route("/")
def hello_world():
    return "<p>Hello, World!</p>"

@app.get('/login')
def login_get():
    #connect()
    return "get login sucessful"

@app.post('/login')
def login_post():
    return "post login sucessful"

##
target = ReadRandomCountry()
guesses = []
score = 1000

@app.post('/start')
def start_post():
    target = ReadRandomCountry()
    #cursor.execute("DELETE FROM session")
    #cursor.execute("INSERT INTO session (guesses, score) VALUES (5, 1000)")
    guesses = [

    ]
    score = 1000
    return "Your Country Hint: " + target[4]
##

@app.get('/status')
def status_get():
    return "get status successful"

@app.delete('/exit')
def exit_delete():
    return "delete exit sucecssful"

##

@app.post('/guess/<string:countryCode>')
def guess_post(countryCode):
    result = ReadCountryDetails(countryCode)
    if (result[0] == target[0]):
        return "You have won the game!"
    else:
        latitude = target[2] - result[2]
        longitude = target[1] - result [1]
        return "You're " + str(latitude) + " latitude and " + str(longitude) + " longitude away from the target country!"

##

@app.put('/highscore')
def highscore_put():
    return "put highscore successful"

@app.get('/highscore')
def highscore_get():
    return "get highscore successful"

@app.delete('/highscore')
def highscore_delete():
    return "delete highscore successful"