from connect import connect

connection = connect()
cursor = connection.cursor()

cursor.execute("""
               CREATE TABLE IF NOT EXISTS highscores
               (
               name TEXT
               score INTEGER
               )
               """)

def PutHighScores(name, score):
    cursor.execute("""
        INSERT INTO highscores (name, score)
        VALUES (?, ?)
        ON CONFLICT(name)
        DO UPDATE SET score = MAX(score, excluded.score)
    """, (name, score))

def ReadHighScores():
    cursor.execute("""
        SELECT name, score
        FROM highscores
        ORDER BY score DESC
    """)
    return cursor.fetchall()

def DeleteHighScores():
    cursor.execute("""
        DELETE FROM highscores
    """)