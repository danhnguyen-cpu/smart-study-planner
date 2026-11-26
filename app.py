import sqlite3
from algorithm import calculate_priority
from flask import Flask, render_template, request, redirect, url_for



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

    rows = cursor.fetchall()

    conn.close()

    tasks = []

    for row in rows:

        task = dict(row)

        result = calculate_priority(
            task["deadline"],
            task["difficulty"],
            task["estimated_time"]
        )

        task["score"] = result["score"]
        task["auto_priority"] = result["auto_priority"]
        task["days_left"] = result["days_left"]

        tasks.append(task)

    # Sort tasks by priority score
    tasks.sort(
        key=lambda task: (
            -task["score"],
            task["days_left"]
        )
    )

    # Recommend the highest-priority task
    recommended_task = tasks[0] if tasks else None

    return render_template(
        "dashboard.html",
        tasks=tasks,
        recommended_task=recommended_task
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
        difficulty = request.form.get("difficulty", "Medium")
        priority = request.form.get("priority", "Medium")

        try:
            estimated_time = float(
                request.form.get("estimated_time", "1")
            )
        except ValueError:
            return "Estimated time must be a number.", 400

        if not title or not subject or not deadline:
            return "Please fill in all required fields.", 400

        if difficulty not in ("Easy", "Medium", "Hard"):
            return "Invalid difficulty.", 400

        if priority not in ("Low", "Medium", "High"):
            return "Invalid priority.", 400

        if not 0 < estimated_time <= 1000:
            return "Estimated time must be between 0 and 1000.", 400

        conn = sqlite3.connect("study_planner.db")
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO tasks
            (title, subject, deadline, difficulty, estimated_time, priority)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            title, subject, deadline,
            difficulty, estimated_time, priority
        ))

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

    cursor.execute(
        "SELECT * FROM tasks WHERE id = ?",
        (task_id,)
    )
    task = cursor.fetchone()

    if task is None:
        conn.close()
        return "Task not found!", 404

    if request.method == "POST":
        title = request.form.get("title", "").strip()
        subject = request.form.get("subject", "").strip()
        deadline = request.form.get("deadline", "").strip()
        difficulty = request.form.get("difficulty", "Medium")
        priority = request.form.get("priority", "Medium")

        try:
            estimated_time = float(
                request.form.get("estimated_time", "1")
            )
        except ValueError:
            conn.close()
            return "Estimated time must be a number.", 400

        if not title or not subject or not deadline:
            conn.close()
            return "Please fill in all required fields.", 400

        if difficulty not in ("Easy", "Medium", "Hard"):
            conn.close()
            return "Invalid difficulty.", 400

        if priority not in ("Low", "Medium", "High"):
            conn.close()
            return "Invalid priority.", 400

        if not 0 < estimated_time <= 1000:
            conn.close()
            return "Estimated time must be between 0 and 1000.", 400

        cursor.execute("""
            UPDATE tasks
            SET title = ?, subject = ?, deadline = ?,
                difficulty = ?, estimated_time = ?, priority = ?
            WHERE id = ?
        """, (
            title, subject, deadline,
            difficulty, estimated_time, priority, task_id
        ))

        conn.commit()
        conn.close()

        return redirect(url_for("dashboard"))

    conn.close()
    return render_template("edit_task.html", task=task)


if __name__ == "__main__":
    app.run(debug=True)
