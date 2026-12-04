import sqlite3
connection = sqlite3.connect("locations.db")
sql = connection.cursor()

sql.execute("""
            CREATE TABLE IF NOT EXISTS countries(
            name TEXT
            centerpoint_longitude REAL
            centerpoint_latitude REAL
            code TEXT
            hint TEXT
            )""")

sql.execute("""
            CREATE TABLE IF NOT EXISTS session(
            guesses INTEGER
            score INTEGER
            guessed TEXT
            time INTEGER
            )""")

def connect():
    return connection