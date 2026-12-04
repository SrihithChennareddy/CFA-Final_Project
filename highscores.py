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

