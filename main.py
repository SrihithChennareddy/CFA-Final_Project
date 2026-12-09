from countries import ReadRandomCountry
from countries import ReadCountryDetails

connection = connect()
cursor = connection.cursor()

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

##

@app.post('/start')
def start_post():
    target = ReadRandomCountry()
    cursor.execute("DELETE FROM session")
    cursor.execute("INSERT INTO session (guesses, score) VALUES (5, 1000)")
    connection.commit()
    return "Your Game has Started! Max guesses: 5. Starting score: 1000. Hint: " + target[4]

##

@app.get('/status')
def status_get():
    return "get status successful"

@app.delete('/exit')
def exit_delete():
    return "delete exit sucecssful"

##

@app.post('/guess')
def guess_post():
    guessed = "FR"
    result = ReadCountryDetails(guessed)
    return "Your guess: " + str(result)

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