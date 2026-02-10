from flask import Flask, render_template, request
from datetime import datetime

app = Flask(__name__)

def generate_ai_plan(subjects, exam_date, start_time, end_time):
    today = datetime.today().date()
    exam = datetime.strptime(exam_date, "%Y-%m-%d").date()

    days_left = (exam - today).days

    if days_left <= 0:
        return ["Exam date must be in the future!"]

    subject_list = [s.strip() for s in subjects.split(",")]

    plan = []
    for i in range(days_left):
        subject = subject_list[i % len(subject_list)]
        plan.append(
            f"Day {i+1}: Study {subject} — {start_time} to {end_time}"
        )

    return plan

@app.route("/", methods=["GET", "POST"])
def index():
    plan = None

    if request.method == "POST":
        subjects = request.form["subjects"]
        exam_date = request.form["examDate"]
        start_time = request.form["startTime"]
        end_time = request.form["endTime"]

        plan = generate_ai_plan(subjects, exam_date, start_time, end_time)

    return render_template("index.html", plan=plan)

if __name__ == "__main__":
    app.run(debug=True)
