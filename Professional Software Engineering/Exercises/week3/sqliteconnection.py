import sqlite3
conn = sqlite3.connect("example.db")
cursor = conn.cursor()

#create table
# cursor.execute("""
#     CREATE TABLE IF NOT EXISTS users (
#         id INTEGER PRIMARY KEY,
#         name TEXT NOT NULL,
#         address TEXT NOT NULL
#     )
# """)

# insert data
users = [
    ("Mia Chen", "Albany, Auckland", "02425253253"),
    ("Mahesh Chen", "New lynn, Auckland", "02142142142"),
    ("Krishal Chen", "Avondale, Auckland", "02412352321"),
    ("Dev Chen", "CBD, Auckland", "0982347238"),
]

cursor.executemany("""
INSERT INTO users (name, address, phone)
VALUES(?,?,?)
""", users)

cursor.execute("SELECT id, name, address, phone FROM users ORDER by id")
for row in cursor.fetchone():
    print(row)

conn.commit()
conn.close()



