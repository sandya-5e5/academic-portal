from flask import Flask, request, render_template_string, redirect
import mysql.connector

app = Flask(__name__)

# ------------------ DATABASE CONNECTION ------------------
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",   # XAMPP default
        database="academic_portal"
    )

# ------------------ STYLE ------------------
style = """
<style>
body { font-family: Arial; background:#f0f4f7; }
.container { max-width:600px; margin:30px auto; background:white; padding:20px; border-radius:8px; }
input { padding:5px; margin:5px 0; }
a { margin-right:10px; text-decoration:none; }
</style>
"""

# ------------------ HTML ------------------
login_html = style + """
<div class="container">
<h2>Login</h2>
<form method="POST">
Username:<br><input type="text" name="username"><br>
Password:<br><input type="password" name="password"><br><br>
<input type="submit" value="Login">
</form>
{% if error %}<p style="color:red;">{{ error }}</p>{% endif %}
</div>
"""

home_html = style + """
<div class="container">
<h2>Academic Portal</h2>
<a href="/courses">Courses</a>
<a href="/students">Students</a>
<a href="/announcements">Announcements</a>
</div>
"""

courses_html = style + """
<div class="container">
<h2>Courses</h2>
<ul>{% for c in courses %}<li>{{ c }}</li>{% endfor %}</ul>
<form method="POST">
<input type="text" name="course" placeholder="Add Course" required>
<input type="submit" value="Add">
</form>
<a href="/home">Back</a>
</div>
"""

students_html = style + """
<div class="container">
<h2>Students</h2>
<ul>{% for s in students %}<li>{{ s }}</li>{% endfor %}</ul>
<form method="POST">
<input type="text" name="student" placeholder="Add Student" required>
<input type="submit" value="Add">
</form>
<a href="/home">Back</a>
</div>
"""

announcements_html = style + """
<div class="container">
<h2>Announcements</h2>
<ul>{% for a in announcements %}<li>{{ a }}</li>{% endfor %}</ul>
<form method="POST">
<input type="text" name="announcement" placeholder="Add Announcement" required>
<input type="submit" value="Add">
</form>
<a href="/home">Back</a>
</div>
"""

# ------------------ ROUTES ------------------

@app.route("/", methods=["GET","POST"])
def login():
    if request.method == "POST":
        if request.form["username"] == "admin" and request.form["password"] == "1234":
            return redirect("/home")
        return render_template_string(login_html, error="Invalid login")
    return render_template_string(login_html, error=None)

@app.route("/home")
def home():
    return render_template_string(home_html)

# ------------------ COURSES ------------------
@app.route("/courses", methods=["GET","POST"])
def courses_page():
    conn = get_db_connection()
    cursor = conn.cursor()

    if request.method == "POST":
        course = request.form["course"]
        cursor.execute("INSERT INTO courses (name) VALUES (%s)", (course,))
        conn.commit()

    cursor.execute("SELECT name FROM courses")
    courses = [row[0] for row in cursor.fetchall()]

    cursor.close()
    conn.close()

    return render_template_string(courses_html, courses=courses)

# ------------------ STUDENTS ------------------
@app.route("/students", methods=["GET","POST"])
def students_page():
    conn = get_db_connection()
    cursor = conn.cursor()

    if request.method == "POST":
        student = request.form["student"]
        cursor.execute("INSERT INTO students (name) VALUES (%s)", (student,))
        conn.commit()

    cursor.execute("SELECT name FROM students")
    students = [row[0] for row in cursor.fetchall()]

    cursor.close()
    conn.close()

    return render_template_string(students_html, students=students)

# ------------------ ANNOUNCEMENTS ------------------
@app.route("/announcements", methods=["GET","POST"])
def announcements_page():
    conn = get_db_connection()
    cursor = conn.cursor()

    if request.method == "POST":
        msg = request.form["announcement"]
        cursor.execute("INSERT INTO announcements (message) VALUES (%s)", (msg,))
        conn.commit()

    cursor.execute("SELECT message FROM announcements")
    announcements = [row[0] for row in cursor.fetchall()]

    cursor.close()
    conn.close()

    return render_template_string(announcements_html, announcements=announcements)

# ------------------ RUN ------------------
if __name__ == "__main__":
    app.run(debug=True)