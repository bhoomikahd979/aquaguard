from flask import Flask, render_template, request, redirect, url_for, session
from database import create_tables, get_connection
from ai_helper import ask_ai
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)

app.secret_key = "aquaguard_secret_key"

# Create database tables
create_tables()


# Home page and other sections
@app.route("/")
def home():
    page = request.args.get("page", "home")
    return render_template("index.html", page=page)


# User registration
@app.route("/register", methods=["POST"])
def register():

    username = request.form["username"]
    email = request.form["email"]
    password = generate_password_hash(request.form["password"])

    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(
            "INSERT INTO users (username, email, password) VALUES (?, ?, ?)",
            (username, email, password)
        )
        conn.commit()
        return redirect(url_for("home", page="login"))

    except:
        return "Email already registered!"

    finally:
        conn.close()


# User login
@app.route("/login", methods=["POST"])
def login():

    email = request.form["email"]
    password = request.form["password"]

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users WHERE email=?", (email,))
    user = cursor.fetchone()

    conn.close()

    if user and check_password_hash(user[3], password):
        session["username"] = user[1]
        return redirect(url_for("home"))

    return "Invalid email or password!"


# User logout
@app.route("/logout")
def logout():
    session.pop("username", None)
    return redirect(url_for("home"))


# AI assistant
@app.route("/ask", methods=["POST"])
def ask():

    question = request.form["question"]
    answer = ask_ai(question)

    return render_template(
        "index.html",
        page="assistant",
        question=question,
        answer=answer
    )


# Submit pollution report
@app.route("/report", methods=["POST"])
def report():

    location = request.form["location"]
    pollution_type = request.form["pollution_type"]
    description = request.form["description"]

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """INSERT INTO reports
        (location, pollution_type, description)
        VALUES (?, ?, ?)""",
        (location, pollution_type, description)
    )

    conn.commit()
    conn.close()

    return redirect(url_for("home", page="report"))


# Save quiz score
@app.route("/quiz", methods=["POST"])
def quiz():

    username = session.get("username", "Guest")
    score = request.form["score"]

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO quiz_scores (username, score) VALUES (?, ?)",
        (username, score)
    )

    conn.commit()
    conn.close()

    return redirect(url_for("home", page="quiz"))


# Complete a challenge
@app.route("/challenge", methods=["POST"])
def challenge():

    username = session.get("username", "Guest")
    challenge_name = request.form["challenge_name"]

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """INSERT INTO challenges
        (username, challenge_name)
        VALUES (?, ?)""",
        (username, challenge_name)
    )

    conn.commit()
    conn.close()

    return redirect(url_for("home", page="challenges"))


# Dashboard
@app.route("/dashboard")
def dashboard():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM reports")
    reports = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM users")
    users = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM quiz_scores")
    quizzes = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM challenges")
    challenges = cursor.fetchone()[0]

    conn.close()

    return render_template(
        "index.html",
        page="dashboard",
        reports=reports,
        users=users,
        quizzes=quizzes,
        challenges=challenges
    )


if __name__ == "__main__":
    app.run(debug=True)