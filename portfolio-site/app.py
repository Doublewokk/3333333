from flask import Flask, render_template, request, jsonify
import sqlite3

app = Flask(__name__)

# =========================================
# DATABASE
# =========================================

conn = sqlite3.connect("database.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS portfolios (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    name TEXT,
    about TEXT,
    skills TEXT,
    projects TEXT,
    contacts TEXT,
    github TEXT,
    category TEXT,
    education TEXT,
    experience TEXT,
    achievements TEXT,
    photo TEXT,
    views INTEGER DEFAULT 0

)
""")

conn.commit()

# =========================================
# MAIN PAGE
# =========================================

@app.route("/")
def home():

    return render_template("index.html")

# =========================================
# SAVE
# =========================================

@app.route("/save", methods=["POST"])
def save():

    data = request.json

    cursor.execute("""
    INSERT INTO portfolios (

        name,
        about,
        skills,
        projects,
        contacts,
        github,
        category,
        education,
        experience,
        achievements,
        photo

    )
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (

        data["name"],
        data["about"],
        data["skills"],
        data["projects"],
        data["contacts"],
        data["github"],
        data["category"],
        data["education"],
        data["experience"],
        data["achievements"],
        data["photo"]

    ))

    conn.commit()

    return jsonify({"status":"ok"})

# =========================================
# USERS
# =========================================

@app.route("/users")
def users():

    cursor.execute("""
    SELECT
    id,
    name,
    skills,
    category,
    contacts,
    github,
    photo,
    views
    FROM portfolios
    """)

    users = cursor.fetchall()

    result = []

    for user in users:

        result.append({

            "id": user[0],
            "name": user[1],
            "skills": user[2],
            "category": user[3],
            "contacts": user[4],
            "github": user[5],
            "photo": user[6],
            "views": user[7]

        })

    return jsonify(result)

# =========================================
# SEARCH
# =========================================

@app.route("/search/<query>")
def search(query):

    cursor.execute("""
    SELECT
    id,
    name,
    skills,
    category,
    contacts,
    github,
    photo,
    views

    FROM portfolios

    WHERE
    name LIKE ?
    OR skills LIKE ?
    OR contacts LIKE ?
    OR github LIKE ?
    """, (

        f"%{query}%",
        f"%{query}%",
        f"%{query}%",
        f"%{query}%"

    ))

    users = cursor.fetchall()

    result = []

    for user in users:

        result.append({

            "id": user[0],
            "name": user[1],
            "skills": user[2],
            "category": user[3],
            "contacts": user[4],
            "github": user[5],
            "photo": user[6],
            "views": user[7]

        })

    return jsonify(result)

# =========================================
# STATS
# =========================================

@app.route("/stats")
def stats():

    cursor.execute("""
    SELECT COUNT(*)
    FROM portfolios
    """)

    users = cursor.fetchone()[0]

    cursor.execute("""
    SELECT SUM(views)
    FROM portfolios
    """)

    views = cursor.fetchone()[0]

    if views is None:
        views = 0

    return jsonify({

        "users": users,
        "views": views,
        "active": users

    })

# =========================================
# RUN
# =========================================

if __name__ == "__main__":

    app.run(debug=True)