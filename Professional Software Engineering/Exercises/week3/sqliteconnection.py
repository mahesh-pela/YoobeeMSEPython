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
# users = [
#     ("Mia Chen", "Albany, Auckland", "02425253253"),
#     ("Mahesh Chen", "New lynn, Auckland", "02142142142"),
#     ("Krishal Chen", "Avondale, Auckland", "02412352321"),
#     ("Dev Chen", "CBD, Auckland", "0982347238"),
# ]

# cursor.executemany("""
# INSERT INTO users (name, address, phone)
# VALUES(?,?,?)
# """, users)

# cursor.execute("SELECT id, name, address, phone FROM users ORDER by id")
# for row in cursor.fetchone():
#     print(row)

# ****** where clause ******
# sql = "SELECT * FROM users WHERE name = 'Mahesh Chen'"
# cursor.execute(sql)
# for row in cursor.fetchall():
#     print(row)

# ******* sort ********
# sql = "SELECT * FROM users ORDER BY name ASC"

# ******* DELETE ******
# sql = "DELETE FROM users WHERE name = 'Mahesh CHen'"

# ***** Update ******
# sql = "UPDATE users SET name = 'Mahesh Pela' where name = 'Mahesh Chen'"

# ****** Limit *****
# sql = "SELECT * from users LIMIT 5 offset 2"


# creating new table orders
cursor.execute("""
    CREATE TABLE IF NOT EXISTS orders(
        id integer PRIMARY KEY,
        user_id integer not null references users(id),
        total_cents integer not null
    )
""")

cursor.execute("""
INSERT into orders (user_id, total_cents)
select id, 2450
from users where name = ?
""", ("Mahesh Pela"))

sql = "Select orders.id, users.name, orders.total_cents from orders inner join users on orders.user_id = users.id"
cursor.execute(sql)
for row in cursor.fetchall():
    print(row)

conn.commit()
conn.close()



