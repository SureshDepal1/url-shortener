from flask import Flask, request, jsonify, redirect, render_template
import sqlite3
import string
import random

app = Flask(__name__, template_folder="../templates")


# ==========================================
# 1. CREATE DATABASE
# ==========================================

def init_db():
    connection = sqlite3.connect("urls.db")

    connection.execute("""
        CREATE TABLE IF NOT EXISTS urls (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            short_code TEXT UNIQUE NOT NULL,
            original_url TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


# ==========================================
# 2. GENERATE UNIQUE SHORT CODE
# ==========================================

def generate_short_code(length=6):

    characters = string.ascii_letters + string.digits

    while True:

        short_code = ''.join(
            random.choices(characters, k=length)
        )

        connection = sqlite3.connect("urls.db")

        result = connection.execute(
            "SELECT short_code FROM urls WHERE short_code = ?",
            (short_code,)
        ).fetchone()

        connection.close()

        if result is None:
            return short_code


# ==========================================
# 3. HOME PAGE
# ==========================================

@app.route("/")
def home():

    return render_template("index.html")


# ==========================================
# 4. SHORTEN URL API
# ==========================================

@app.route("/shorten", methods=["POST"])
def shorten_url():

    # Get JSON data
    data = request.get_json()

    # Check if URL exists
    if not data or "url" not in data:
        return jsonify({
            "error": "URL is required"
        }), 400

    # Get original URL
    original_url = data["url"]

    # Generate unique short code
    short_code = generate_short_code()

    # Connect to database
    connection = sqlite3.connect("urls.db")

    # Store URL
    connection.execute(
        """
        INSERT INTO urls (short_code, original_url)
        VALUES (?, ?)
        """,
        (short_code, original_url)
    )

    connection.commit()
    connection.close()

    # Send response
    return jsonify({
        "short_code": short_code,
        "short_url": f"http://127.0.0.1:5000/{short_code}"
    })


# ==========================================
# 5. REDIRECT SHORT URL
# ==========================================

@app.route("/<short_code>")
def redirect_url(short_code):

    # Connect to database
    connection = sqlite3.connect("urls.db")

    # Find original URL
    result = connection.execute(
        """
        SELECT original_url
        FROM urls
        WHERE short_code = ?
        """,
        (short_code,)
    ).fetchone()

    connection.close()

    # If short code doesn't exist
    if result is None:
        return "Short URL not found", 404

    # Get original URL
    original_url = result[0]

    # Redirect
    return redirect(original_url)


# ==========================================
# 6. START APPLICATION
# ==========================================

if __name__ == "__main__":

    # Initialize database
    init_db()

    # Start Flask server
    app.run(debug=True)