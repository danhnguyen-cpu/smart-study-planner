from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/contact")
def contact():
    return render_template("contact.html")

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



if __name__ == "__main__":
    app.run(debug=True)

