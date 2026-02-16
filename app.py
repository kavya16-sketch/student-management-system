from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# create database
def init_db():
    conn = sqlite3.connect("students.db")
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS students(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        roll TEXT,
        branch TEXT
    )
    """)

    conn.commit()
    conn.close()

init_db()

# home page
@app.route("/")
def home():
    conn = sqlite3.connect("students.db")
    cur = conn.cursor()

    cur.execute("SELECT * FROM students")
    data = cur.fetchall()

    conn.close()
    return render_template("index.html", students=data)

# add student
@app.route("/add", methods=["GET","POST"])
def add():
    if request.method == "POST":
        name = request.form["name"]
        roll = request.form["roll"]
        branch = request.form["branch"]

        conn = sqlite3.connect("students.db")
        cur = conn.cursor()

        cur.execute("INSERT INTO students(name,roll,branch) VALUES(?,?,?)",
                    (name, roll, branch))

        conn.commit()
        conn.close()

        return redirect("/")

    return render_template("add.html")

# delete student
@app.route("/delete/<id>")
def delete(id):
    conn = sqlite3.connect("students.db")
    cur = conn.cursor()

    cur.execute("DELETE FROM students WHERE id=?", (id,))
    conn.commit()
    conn.close()

    return redirect("/")
@app.route("/edit/<id>", methods=["GET", "POST"])
def edit(id):
    conn = sqlite3.connect("students.db")
    cur = conn.cursor()

    if request.method == "POST":
        name = request.form["name"]
        roll = request.form["roll"]
        branch = request.form["branch"]

        cur.execute("UPDATE students SET name=?, roll=?, branch=? WHERE id=?",
                    (name, roll, branch, id))
        conn.commit()
        conn.close()
        return redirect("/")

    cur.execute("SELECT * FROM students WHERE id=?", (id,))
    data = cur.fetchone()
    conn.close()

    return render_template("edit.html", student=data)

app.run(debug=True)