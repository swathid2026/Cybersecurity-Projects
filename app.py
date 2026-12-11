
import sqlite3
import os

from flask import Flask, render_template, request, redirect, url_for, flash, session
from functools import wraps
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)


app.secret_key = os.environ.get("SECRET_KEY")

def admin_required(view):
    @wraps(view)
    def wrapped_view(*args, **kwargs):

        if session.get("role") != "admin":
            return "Access denied. Admin permission required.", 403

        return view(*args, **kwargs)

    return wrapped_view

# Homepage - Load articles from the database
@app.route("/")
def home():

    connection = sqlite3.connect("cybernews.db")
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM articles")
    articles = cursor.fetchall()

    connection.close()

    return render_template("index.html", articles=articles)


# OpenSSL article
@app.route("/article.html")
def article():
    return render_template("article.html")


# Malware article
@app.route("/malware.html")
def malware():
    return render_template("malware.html")


# Phishing article
@app.route("/phishing.html")
def phishing():
    return render_template("phishing.html")


# AI Security article
@app.route("/ai-security.html")
def ai_security():
    return render_template("ai-security.html")

# Add a new article
@app.route("/add-article", methods=["GET", "POST"])
@admin_required
def add_article():

    if request.method == "POST":

        title = request.form["title"].strip()
        category = request.form["category"]
        source = request.form["source"].strip()
        date = request.form.get("date", "")
        description = request.form["description"].strip()

        if not title or not category or not source or not description:
            return "Please fill in all required fields.", 400

        connection = sqlite3.connect("cybernews.db")
        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO articles (title, category, source, date, description)
            VALUES (?, ?, ?, ?, ?)
        """, (title, category, source, date, description))

        connection.commit()
        connection.close()

        return redirect(url_for("home"))

    return render_template("add_article.html")
# Edit an existing article
@app.route("/edit-article/<int:article_id>", methods=["GET", "POST"])
@admin_required
def edit_article(article_id):

    connection = sqlite3.connect("cybernews.db")
    cursor = connection.cursor()

    if request.method == "POST":

        title = request.form["title"].strip()
        category = request.form["category"]
        source = request.form["source"].strip()
        date = request.form.get("date", "")
        description = request.form["description"].strip()

        if not title or not category or not source or not description:
            connection.close()
            return "Please fill in all required fields.", 400

        cursor.execute("""
            UPDATE articles
            SET title = ?, category = ?, source = ?, date = ?, description = ?
            WHERE id = ?
        """, (title, category, source, date, description, article_id))

        connection.commit()
        connection.close()

        return redirect(url_for("home"))

    cursor.execute("SELECT * FROM articles WHERE id = ?", (article_id,))
    article = cursor.fetchone()

    connection.close()

    if article is None:
        return "Article not found.", 404

    return render_template("edit_article.html", article=article)
# Delete an article
@app.route("/delete-article/<int:article_id>", methods=["POST"])
@admin_required
def delete_article(article_id):

    connection = sqlite3.connect("cybernews.db")
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM articles WHERE id = ?",
        (article_id,)
    )

    connection.commit()
    connection.close()

    return redirect(url_for("home"))
# User registration
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form["username"].strip()
        password = request.form["password"]

        if not username or not password:
            return "Username and password are required.", 400

        password_hash = generate_password_hash(password)

        connection = sqlite3.connect("cybernews.db")
        cursor = connection.cursor()

        try:
            cursor.execute("""
                INSERT INTO users (username, password)
                VALUES (?, ?)
            """, (username, password_hash))

            connection.commit()

        except sqlite3.IntegrityError:
            connection.close()
            return "Username already exists. Please choose another.", 400

        connection.close()

        return redirect(url_for("home"))

    return render_template("register.html")
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"].strip()
        password = request.form["password"]

        connection = sqlite3.connect("cybernews.db")
        cursor = connection.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE username = ?",
            (username,)
        )

        user = cursor.fetchone()
        connection.close()

        if user and check_password_hash(user[2], password):

            session["user_id"] = user[0]
            session["username"] = user[1]
            session["role"] = user[3]

            return redirect(url_for("home"))

        return "Invalid username or password.", 401

    return render_template("login.html")

@app.route("/logout")
def logout():

    session.clear()

    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True)
