import sqlite3
from algorithm import calculate_priority
from flask import Flask, render_template, request, redirect, url_for
from statistics_utils import calculate_statistics
from flask import flash
from validation import validate_task
from database import init_db


app = Flask(__name__)
import os
import secrets

app.secret_key = os.environ.get("SECRET_KEY") or secrets.token_hex(32)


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

    # Sort tasks
    tasks.sort(
        key=lambda task: (
            task["completed"],
            -task["score"],
            task["days_left"]
        )
    )

    # Get unfinished tasks
    pending_tasks = [
        task for task in tasks
        if task["completed"] == 0
    ]

    # Recommend the next task
    recommended_task = (
        pending_tasks[0]
        if pending_tasks
        else None
    )

    # Calculate learning statistics
    statistics = calculate_statistics(tasks)

    return render_template(
        "dashboard.html",
        tasks=tasks,
        recommended_task=recommended_task,
        statistics=statistics
    )



# ADD TASK



@app.route("/add-task", methods=["GET", "POST"])
def add_task():

    if request.method == "POST":

        title = request.form.get("title", "").strip()
        subject = request.form.get("subject", "").strip()
        deadline = request.form.get("deadline", "")
        difficulty = request.form.get("difficulty", "Medium")
        estimated_time = request.form.get("estimated_time", "")
        priority = request.form.get("priority", "Medium")

        error = validate_task(
            title,
            subject,
            deadline,
            difficulty,
            estimated_time,
            priority
        )

        if error:
            flash(error, "error")
            return render_template("add_task.html"), 400

        conn = sqlite3.connect("study_planner.db")
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO tasks (
                title,
                subject,
                deadline,
                difficulty,
                estimated_time,
                priority
            )
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            title,
            subject,
            deadline,
            difficulty,
            float(estimated_time),
            priority
        ))

        conn.commit()
        conn.close()

        flash("Task created successfully!", "success")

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

    deleted = cursor.rowcount

    conn.commit()
    conn.close()

    if deleted:
        flash("Task deleted successfully!", "success")
    else:
        flash("Task not found.", "error")

    return redirect(url_for("dashboard"))


@app.route("/edit-task/<int:task_id>",
           methods=["GET", "POST"])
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
        flash("Task not found.", "error")
        return redirect(url_for("dashboard"))

    if request.method == "POST":

        title = request.form.get("title", "").strip()
        subject = request.form.get("subject", "").strip()
        deadline = request.form.get("deadline", "")
        difficulty = request.form.get("difficulty", "Medium")
        estimated_time = request.form.get("estimated_time", "")
        priority = request.form.get("priority", "Medium")

        error = validate_task(
            title,
            subject,
            deadline,
            difficulty,
            estimated_time,
            priority
        )

        if error:
            conn.close()
            flash(error, "error")
            return render_template(
                "edit_task.html",
                task=task
            ), 400

        cursor.execute("""
            UPDATE tasks
            SET title = ?,
                subject = ?,
                deadline = ?,
                difficulty = ?,
                estimated_time = ?,
                priority = ?
            WHERE id = ?
        """, (
            title,
            subject,
            deadline,
            difficulty,
            float(estimated_time),
            priority,
            task_id
        ))

        conn.commit()
        conn.close()

        flash("Task updated successfully!", "success")

        return redirect(url_for("dashboard"))

    conn.close()

    return render_template("edit_task.html", task=task)

@app.route("/toggle-task/<int:task_id>", methods=["POST"])
def toggle_task(task_id):

    conn = sqlite3.connect("study_planner.db")
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE tasks
        SET completed = CASE
            WHEN completed = 0 THEN 1
            ELSE 0
        END
        WHERE id = ?
    """, (task_id,))

    updated = cursor.rowcount

    conn.commit()
    conn.close()

    if updated:
        flash("Task status updated!", "success")
    else:
        flash("Task not found.", "error")

    return redirect(url_for("dashboard"))




if __name__ == "__main__":
    init_db()
    app.run(debug=True)
