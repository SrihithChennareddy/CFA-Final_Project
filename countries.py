from connect import connect

connection = connect()
cursor = connection.cursor()

def ReadRandomCountry ():
    cursor.execute("SELECT * FROM countries ORDER BY RANDOM() LIMIT 1")
    result = cursor.fetchone()
    return result

def ReadCountryDetails(country_code):
    cursor.execute("SELECT * FROM countries WHERE code = ?", (country_code,))
    result2 = cursor.fetchone()
    return result2

