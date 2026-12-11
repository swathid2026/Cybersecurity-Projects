import sqlite3

connection = sqlite3.connect("cybernews.db")
cursor = connection.cursor()

cursor.execute(
    "UPDATE users SET role = 'admin' WHERE username = ?",
    ("cyberadmin",)
)

connection.commit()
connection.close()

print("Admin role assigned successfully!")