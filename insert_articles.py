import sqlite3

# Connect to the database
connection = sqlite3.connect("cybernews.db")

cursor = connection.cursor()

# Insert four CyberNews articles
articles = [
    (
        "Critical OpenSSL Zero-Day Under Active Exploit",
        "Vulnerabilities",
        "SecurityWeek",
        "December 7, 2026",
        "Emergency update addressing a serious OpenSSL vulnerability."
    ),
    (
        "New Malware Family Targets Enterprise Systems",
        "Malware",
        "The Hacker News",
        "December 6, 2026",
        "Researchers investigate a malware campaign targeting businesses."
    ),
    (
        "New Phishing Campaign Targets Online Users",
        "Phishing",
        "SecurityWeek",
        "December 4, 2026",
        "Attackers use fraudulent messages to steal sensitive information."
    ),
    (
        "AI Security Tools Detect Emerging Threats",
        "AI Security",
        "The Hacker News",
        "December 5, 2026",
        "AI tools help security teams identify suspicious activity."
    )
]

cursor.executemany("""
INSERT INTO articles (title, category, source, date, description)
VALUES (?, ?, ?, ?, ?)
""", articles)

connection.commit()

print("Four articles inserted successfully!")

connection.close()