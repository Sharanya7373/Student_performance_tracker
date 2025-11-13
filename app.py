from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

# DB connection
def get_db_connection():
    conn = sqlite3.connect("students.db")
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    conn = get_db_connection()
    students = conn.execute("SELECT * FROM students").fetchall()
    marks = conn.execute("SELECT * FROM marks").fetchall()
    conn.close()



    # Group marks by student
    student_dict = {}
    for s in students:
        student_dict[s["id"]] = {"name": s["name"], "roll": s["roll_number"], "marks": []}

    for m in marks:
        if m["student_id"] in student_dict:
            student_dict[m["student_id"]]["marks"].append(
                {"id": m["id"], "subject": m["subject"], "marks": m["marks"]}
            )

    # Calculate averages
    for sid, data in student_dict.items():
        if data["marks"]:
            total = sum([m["marks"] for m in data["marks"]])
            data["average"] = round(total / len(data["marks"]), 2)
        else:
            data["average"] = 0

    return render_template("index.html", students=student_dict, title="Student Performance Tracker")

# ---------------- Students ----------------
@app.route('/add_student', methods=['POST'])
def add_student():
    name = request.form['name']
    roll = request.form['roll_number']
    conn = get_db_connection()
    conn.execute("INSERT INTO students (name, roll_number) VALUES (?, ?)", (name, roll))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

@app.route('/edit_student/<int:student_id>', methods=['GET', 'POST'])
def edit_student(student_id):
    conn = get_db_connection()
    student = conn.execute("SELECT * FROM students WHERE id=?", (student_id,)).fetchone()

    if request.method == 'POST':
        name = request.form['name']
        roll = request.form['roll_number']
        conn.execute("UPDATE students SET name=?, roll_number=? WHERE id=?", (name, roll, student_id))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))

    conn.close()
    return render_template("edit_student.html", student=student, title="Edit Student - Student Performance Tracker")

@app.route('/delete_student/<int:student_id>')
def delete_student(student_id):
    conn = get_db_connection()
    conn.execute("DELETE FROM marks WHERE student_id=?", (student_id,))
    conn.execute("DELETE FROM students WHERE id=?", (student_id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

# ---------------- Marks ----------------
@app.route('/add_marks', methods=['POST'])
def add_marks():
    student_id = request.form['student_id']
    subject = request.form['subject']
    marks = float(request.form['marks'])
    conn = get_db_connection()
    conn.execute("INSERT INTO marks (student_id, subject, marks) VALUES (?, ?, ?)", (student_id, subject, marks))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

@app.route('/edit_marks/<int:marks_id>', methods=['GET', 'POST'])
def edit_marks(marks_id):
    conn = get_db_connection()
    mark = conn.execute("SELECT * FROM marks WHERE id=?", (marks_id,)).fetchone()

    if request.method == 'POST':
        subject = request.form['subject']
        marks = float(request.form['marks'])
        conn.execute("UPDATE marks SET subject=?, marks=? WHERE id=?", (subject, marks, marks_id))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))

    conn.close()
    return render_template("edit_marks.html", mark=mark, title="Edit Marks - Student Performance Tracker")

@app.route('/delete_marks/<int:marks_id>')
def delete_marks(marks_id):
    conn = get_db_connection()
    conn.execute("DELETE FROM marks WHERE id=?", (marks_id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

if __name__ == "__main__":
    app.run(debug=True, port=5001)



