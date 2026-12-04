import sqlite3
from visualizer import display

connection = sqlite3.connect("countries.db")
cursor = connection.cursor()

new_table = '''CREATE TABLE IF NOT EXISTS
            countries(
            "CountryCode" text,
            "CountryName" text,
            "Latitude" real,
            "Longitude" real,
            "Hint" text
)'''

cursor.execute(new_table)
table = cursor.execute("SELECT * FROM countries")
display(table)

cursor.execute(new_table)
table = cursor.execute("SELECT * FROM countries")
display(table)

query_items = '''INSERT INTO countries VALUES
    ("AR", "Argentina", -34.6037, -58.3816, "Tango is closely associated with this city."),
    ("AU", "Australia", -35.2809, 149.1300, "This planned capital was a compromise between two major cities."),
    ("AT", "Austria", 48.2082, 16.3738, "This capital is strongly associated with classical music."),
    ("BE", "Belgium", 50.8503, 4.3517, "This capital hosts major European Union institutions."),
    ("BR", "Brazil", -15.7939, -47.8828, "This planned capital is known for modernist architecture."),
    ("CA", "Canada", 45.4215, -75.6972, "This capital has a canal used for winter skating."),
    ("CL", "Chile", -33.4489, -70.6693, "The Andes form a backdrop to this capital."),
    ("CN", "China", 39.9042, 116.4074, "The Forbidden City is found here."),
    ("CO", "Colombia", 4.7110, -74.0721, "This high-altitude capital has a famous gold museum."),
    ("CZ", "Czechia", 50.0755, 14.4378, "A medieval astronomical clock is a famous attraction here."),
    ("DK", "Denmark", 55.6761, 12.5683, "A Little Mermaid statue sits by the harbor."),
    ("EG", "Egypt", 30.0444, 31.2357, "Ancient pyramids stand near this capital."),
    ("ET", "Ethiopia", 9.0300, 38.7400, "The African Union has its headquarters here."),
    ("FI", "Finland", 60.1699, 24.9384, "A white cathedral overlooks Senate Square."),
    ("FR", "France", 48.8566, 2.3522, "This capital has an iron tower built for an 1889 exhibition."),
    ("DE", "Germany", 52.5200, 13.4050, "A wall once divided this capital."),
    ("GH", "Ghana", 5.6037, -0.1870, "This coastal capital contains Independence Square."),
    ("GR", "Greece", 37.9838, 23.7275, "An ancient temple overlooks this capital."),
    ("HU", "Hungary", 47.4979, 19.0402, "The Danube separates two historic halves of this city."),
    ("IS", "Iceland", 64.1466, -21.9426, "Geothermal energy is widely used in this northern capital."),
    ("IN", "India", 28.6139, 77.2090, "A large war memorial arch stands in this capital."),
    ("IE", "Ireland", 53.3498, -6.2603, "The River Liffey divides this capital."),
    ("IT", "Italy", 41.9028, 12.4964, "An ancient amphitheater stands in this capital."),
    ("JP", "Japan", 35.6762, 139.6503, "This capital is famous for the Shibuya crossing."),
    ("KE", "Kenya", -1.2921, 36.8219, "A national park sits next to this capital."),
    ("MY", "Malaysia", 3.1390, 101.6869, "Two famous twin towers dominate the skyline."),
    ("MX", "Mexico", 19.4326, -99.1332, "This capital was built over an ancient Aztec city."),
    ("MA", "Morocco", 34.0209, -6.8416, "This capital stands near the mouth of the Bou Regreg River."),
    ("NP", "Nepal", 27.7172, 85.3240, "This capital lies in a valley near the Himalayas."),
    ("NL", "Netherlands", 52.3676, 4.9041, "Canals and bicycles are common in this capital."),
    ("NZ", "New Zealand", -41.2866, 174.7756, "This windy capital lies near the Cook Strait."),
    ("NG", "Nigeria", 9.0765, 7.3986, "Aso Rock overlooks this planned capital."),
    ("NO", "Norway", 59.9139, 10.7522, "This capital lies at the northern end of a fjord."),
    ("PK", "Pakistan", 33.6844, 73.0479, "The Faisal Mosque stands in this planned capital."),
    ("PE", "Peru", -12.0464, -77.0428, "This capital overlooks the Pacific Ocean."),
    ("PH", "Philippines", 14.5995, 120.9842, "A historic walled district called Intramuros is found here."),
    ("PL", "Poland", 52.2297, 21.0122, "Much of this capital's historic old town was reconstructed after WWII."),
    ("PT", "Portugal", 38.7223, -9.1393, "This hilly capital is famous for yellow trams."),
    ("SA", "Saudi Arabia", 24.7136, 46.6753, "This desert capital contains the Masmak Fortress."),
    ("SG", "Singapore", 1.3521, 103.8198, "This city-state is home to the Gardens by the Bay."),
    ("ZA", "South Africa", -25.7479, 28.2293, "Jacaranda trees line streets in this administrative capital."),
    ("KR", "South Korea", 37.5665, 126.9780, "The Han River runs through this capital."),
    ("ES", "Spain", 40.4168, -3.7038, "This capital contains the Prado Museum."),
    ("SE", "Sweden", 59.3293, 18.0686, "This capital stretches across several islands."),
    ("CH", "Switzerland", 46.9480, 7.4474, "A medieval clock tower stands in this federal city."),
    ("TH", "Thailand", 13.7563, 100.5018, "Ornate temples and the Grand Palace are found here."),
    ("TR", "Türkiye", 39.9334, 32.8597, "The mausoleum of Atatürk stands here."),
    ("GB", "United Kingdom", 51.5074, -0.1278, "A famous clock tower overlooks the River Thames."),
    ("US", "United States", 38.9072, -77.0369, "This capital sits along the Potomac River."),
    ("VN", "Vietnam", 21.0278, 105.8342, "Hoan Kiem Lake lies in this capital.")
'''

cursor.execute(query_items)
table = cursor.execute("SELECT * FROM countries")
display(table)