import sqlite3

# Connect to the database
connection = sqlite3.connect("cybernews.db")

# Create a cursor
cursor = connection.cursor()

# Create the articles table
cursor.execute("""
CREATE TABLE IF NOT EXISTS articles (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    category TEXT NOT NULL,
    source TEXT NOT NULL,
    date TEXT,
    description TEXT
)
""")

# Save changes
connection.commit()

print("Articles table created successfully!")

# Close the connection
connection.close()