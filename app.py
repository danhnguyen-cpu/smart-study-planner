import sqlite3
from flask import Flask, render_template, request, redirect, url_for
from flask import Flask, render_template, request


app = Flask(__name__)


# HOME
@app.route("/")
def home():
    return render_template("index.html")


# DASHBOARD

@app.route("/dashboard")
def dashboard():

    conn = sqlite3.connect("study_planner.db")
    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM tasks ORDER BY id DESC")

    tasks = cursor.fetchall()

    conn.close()

    return render_template(
        "dashboard.html",
        tasks=tasks
    )

# ABOUT
@app.route("/about")
def about():
    return render_template("about.html")


# CONTACT
@app.route("/contact")
def contact():
    return render_template("contact.html")


# PROFILE
@app.route("/profile")
def profile():
    username = "Your Name"
    major = "Computer Science"
    year = 1

    return render_template(
        "profile.html",
        name=username,
        major=major,
        year=year
    )


# SUBJECTS
@app.route("/subjects")
def subjects():
    subjects = [
        "Programming",
        "Mathematics",
        "Computer Science",
        "English"
    ]

    return render_template(
        "subjects.html",
        subjects=subjects
    )


# ADD TASK

@app.route("/add-task", methods=["GET", "POST"])
def add_task():

    if request.method == "POST":
        title = request.form.get("title", "").strip()
        subject = request.form.get("subject", "").strip()
        deadline = request.form.get("deadline", "").strip()

        if not title or not subject or not deadline:
            return "Please fill in all fields.", 400

        conn = sqlite3.connect("study_planner.db")
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO tasks (title, subject, deadline)
            VALUES (?, ?, ?)
        """, (title, subject, deadline))

        conn.commit()
        conn.close()

        return redirect(url_for("dashboard"))

    return render_template("add_task.html")



@app.route("/delete-task/<int:task_id>", methods=["POST"])
def delete_task(task_id):

    conn = sqlite3.connect("study_planner.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM tasks WHERE id = ?",
        (task_id,)
    )

    conn.commit()
    conn.close()

    return redirect(url_for("dashboard"))

@app.route("/edit-task/<int:task_id>", methods=["GET", "POST"])
def edit_task(task_id):

    conn = sqlite3.connect("study_planner.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    # Find the task by ID
    cursor.execute(
        "SELECT * FROM tasks WHERE id = ?",
        (task_id,)
    )

    task = cursor.fetchone()

    if task is None:
        conn.close()
        return "Task not found!", 404

    # Update the task when the form is submitted
    if request.method == "POST":

        title = request.form.get("title", "").strip()
        subject = request.form.get("subject", "").strip()
        deadline = request.form.get("deadline", "").strip()

        if not title or not subject or not deadline:
            conn.close()
            return "Please fill in all fields.", 400

        cursor.execute("""
            UPDATE tasks
            SET title = ?, subject = ?, deadline = ?
            WHERE id = ?
        """, (title, subject, deadline, task_id))

        conn.commit()
        conn.close()

        return redirect(url_for("dashboard"))

    conn.close()

    return render_template("edit_task.html", task=task)

if __name__ == "__main__":
    app.run(debug=True)
