# from flask import Flask, render_template, request, redirect, session
# import mysql.connector

# app = Flask(__name__)
# app.secret_key = "secret123"

# db = mysql.connector.connect(
#     host="localhost",
#     user="root",
#     password="Mysql@123",
#     database="aptitude_system"
# )
# cursor = db.cursor(dictionary=True)

# # HOME
# @app.route("/")
# def home():
#     return redirect("/login")

# # LOGIN
# @app.route("/login", methods=["GET","POST"])
# def login():
#     if request.method=="POST":
#         roll = request.form["roll_no"]
#         password = request.form["password"]

#         cursor.execute("SELECT * FROM students WHERE roll_no=%s AND password=%s",(roll,password))
#         user = cursor.fetchone()

#         if user:
#             session["id"] = user["id"]
#             session["name"] = user["name"]
#             return redirect("/dashboard")
#         else:
#             return render_template("login (1).html", error="Invalid credentials")

#     return render_template("login (1).html")

# # REGISTER
# @app.route("/register", methods=["GET", "POST"])
# def register():
#     if request.method == "POST":
#         roll = request.form["roll_no"]
#         name = request.form["name"]
#         password = request.form["password"]

#         # check if user already exists
#         cursor.execute("SELECT * FROM students WHERE roll_no=%s", (roll,))
#         existing = cursor.fetchone()

#         if existing:
#             return render_template("register.html", error="User already exists")

#         # insert new user
#         cursor.execute(
#             "INSERT INTO students (roll_no, name, password) VALUES (%s, %s, %s)",
#             (roll, name, password)
#         )
#         db.commit()

#         return redirect("/login")

#     return render_template("register (1).html")

# # DASHBOARD
# @app.route("/dashboard")
# def dashboard():
#     if "name" not in session:
#         return redirect("/login")
#     return render_template("dashboard (1).html", name=session["name"])

# # TEST HOME
# @app.route("/test")
# def test_home():
#     return render_template("test (1).html", mode="home")

# # INSTRUCTIONS
# @app.route("/instructions")
# def instructions():
#     return render_template("instructions.html")

# # START TEST
# @app.route("/start_test")
# def start_test():
#     session["q_index"] = 0
#     session["completed"] = []
#     return redirect("/sections")

# # SECTIONS
# @app.route("/sections")
# def sections():
#     cursor.execute("SELECT * FROM sections")
#     sections = cursor.fetchall()
#     return render_template("test (1).html", mode="sections", sections=sections, completed=session["completed"])

# # QUESTION
# @app.route("/question/<int:section_id>", methods=["GET","POST"])
# def question(section_id):

#     cursor.execute("SELECT * FROM questions WHERE section_id=%s LIMIT 10",(section_id,))
#     questions = cursor.fetchall()

#     if "q_index" not in session:
#         session["q_index"] = 0

#     if "completed" not in session:
#         session["completed"] = []

#     if "test_id" not in session:
#         cursor.execute("INSERT INTO tests(student_id) VALUES(%s)",(session["id"],))
#         db.commit()
#         cursor.execute("SELECT LAST_INSERT_ID() as id")
#         session["test_id"] = cursor.fetchone()["id"]

#     if request.method=="POST":
#         selected = request.form.get("ans")
#         time_taken = request.form.get("time_taken",0)

#         correct_ans = questions[session["q_index"]]["correct_option"]
#         is_correct = 1 if selected == correct_ans else 0

#         cursor.execute("""
#         INSERT INTO test_answers(test_id,question_id,selected_option,is_correct,time_taken)
#         VALUES(%s,%s,%s,%s,%s)
#         """,(session["test_id"], questions[session["q_index"]]["id"], selected, is_correct, time_taken))
#         db.commit()

#         session["q_index"] += 1

#     if session["q_index"] >= len(questions):

#         if section_id not in session["completed"]:
#             session["completed"].append(section_id)

#         session["q_index"] = 0

#         if len(session["completed"]) == 5:
#             session.pop("completed")
#             session.pop("test_id")
#             return redirect("/dashboard")

#         return redirect("/sections")

#     return render_template("test (1).html",
#                            mode="question",
#                            q=questions[session["q_index"]],
#                            index=session["q_index"]+1,
#                            total=len(questions))

# # ================= RESULT =================
# @app.route("/result")
# def result():

#     student_id = session["id"]

#     # ONLY LATEST TEST
#     cursor.execute("SELECT MAX(id) as test_id FROM tests WHERE student_id=%s",(student_id,))
#     test_id = cursor.fetchone()["test_id"]

#     cursor.execute("""
#         SELECT q.section_id, ta.is_correct
#         FROM test_answers ta
#         JOIN questions q ON ta.question_id=q.id
#         WHERE ta.test_id=%s
#     """,(test_id,))

#     data = cursor.fetchall()

#     total = len(data)
#     correct = sum(1 for d in data if d["is_correct"])
#     score = correct

#     section_perf = {}

#     for d in data:
#         sec = d["section_id"]
#         if sec not in section_perf:
#             section_perf[sec] = {"correct":0,"total":0}

#         section_perf[sec]["total"] += 1
#         if d["is_correct"]:
#             section_perf[sec]["correct"] += 1

#     return render_template("result (1).html",
#                            total=total,
#                            score=score,
#                            section_perf=section_perf)

# @app.route("/analysis")
# def analysis():

#     if "id" not in session:
#         return redirect("/login")

#     student_id = session["id"]

#     # Check if student has taken any tests
#     cursor.execute("SELECT MAX(id) as test_id FROM tests WHERE student_id=%s",(student_id,))
#     res = cursor.fetchone()
    
#     if not res or res["test_id"] is None:
#         # Return zeros if no tests taken
#         return render_template("analysis (1).html",
#                                fast_correct=0,
#                                fast_wrong=0,
#                                slow_correct=0,
#                                slow_wrong=0)

#     test_id = res["test_id"]

#     cursor.execute("""
#         SELECT time_taken, is_correct
#         FROM test_answers
#         WHERE test_id=%s
#     """,(test_id,))

#     data = cursor.fetchall()

#     if not data:
#         return render_template("analysis (1).html",
#                                fast_correct=0,
#                                fast_wrong=0,
#                                slow_correct=0,
#                                slow_wrong=0)

#     fast_correct = sum(1 for d in data if d["time_taken"]<=30 and d["is_correct"])
#     fast_wrong = sum(1 for d in data if d["time_taken"]<=30 and not d["is_correct"])
#     slow_correct = sum(1 for d in data if d["time_taken"]>30 and d["is_correct"])
#     slow_wrong = sum(1 for d in data if d["time_taken"]>30 and not d["is_correct"])

#     return render_template("analysis (1).html",
#                            fast_correct=fast_correct,
#                            fast_wrong=fast_wrong,
#                            slow_correct=slow_correct,
#                            slow_wrong=slow_wrong)

# if __name__ == "__main__":
#     app.run(debug=True)

from flask import Flask, render_template, request, redirect, session
import mysql.connector

app = Flask(__name__)
app.secret_key = "secret123"

# ── Fresh DB connection per request (fixes shared-cursor bug) ─────────────────
def get_cursor():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Mysql@123",
        database="aptitude_system"
    )
    return conn, conn.cursor(dictionary=True)

# HOME
@app.route("/")
def home():
    return redirect("/login")

# LOGIN
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        roll     = request.form["roll_no"]
        password = request.form["password"]

        db, cursor = get_cursor()
        cursor.execute("SELECT * FROM students WHERE roll_no=%s AND password=%s", (roll, password))
        user = cursor.fetchone()
        cursor.close(); db.close()

        if user:
            session.clear()
            session["id"]   = user["id"]
            session["name"] = user["name"]
            return redirect("/dashboard")
        else:
            return render_template("login (1).html", error="Invalid credentials")

    return render_template("login (1).html")

# REGISTER
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        roll     = request.form["roll_no"]
        name     = request.form["name"]
        password = request.form["password"]

        db, cursor = get_cursor()
        cursor.execute("SELECT * FROM students WHERE roll_no=%s", (roll,))
        existing = cursor.fetchone()

        if existing:
            cursor.close(); db.close()
            return render_template("register (1).html", error="User already exists")

        cursor.execute(
            "INSERT INTO students (roll_no, name, password) VALUES (%s, %s, %s)",
            (roll, name, password)
        )
        db.commit()
        cursor.close(); db.close()
        return redirect("/login")

    return render_template("register (1).html")

# LOGOUT
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")

# DASHBOARD  ── dynamic stats ──────────────────────────────────────────────────
@app.route("/dashboard")
def dashboard():
    if "name" not in session:
        return redirect("/login")

    student_id = session["id"]
    db, cursor = get_cursor()

    # 1. Total tests attempted
    cursor.execute("SELECT COUNT(*) as cnt FROM tests WHERE student_id=%s", (student_id,))
    tests_attempted = cursor.fetchone()["cnt"]

    latest_score   = 0
    accuracy_trend = 0

    # 2. Latest test score
    cursor.execute("SELECT MAX(id) as test_id FROM tests WHERE student_id=%s", (student_id,))
    row = cursor.fetchone()

    if row and row["test_id"]:
        latest_test_id = row["test_id"]

        cursor.execute("""
            SELECT COUNT(*) as total, SUM(is_correct) as correct
            FROM test_answers WHERE test_id=%s
        """, (latest_test_id,))
        r = cursor.fetchone()
        if r and r["total"]:
            latest_score = round((r["correct"] / r["total"]) * 100)

        # 3. Previous test score for trend
        cursor.execute("""
            SELECT id FROM tests
            WHERE student_id=%s AND id < %s
            ORDER BY id DESC LIMIT 1
        """, (student_id, latest_test_id))
        prev_row = cursor.fetchone()

        if prev_row:
            cursor.execute("""
                SELECT COUNT(*) as total, SUM(is_correct) as correct
                FROM test_answers WHERE test_id=%s
            """, (prev_row["id"],))
            pr = cursor.fetchone()
            if pr and pr["total"]:
                prev_score     = round((pr["correct"] / pr["total"]) * 100)
                accuracy_trend = latest_score - prev_score

    cursor.close(); db.close()

    trend_str = f"+{accuracy_trend}%" if accuracy_trend >= 0 else f"{accuracy_trend}%"

    return render_template("dashboard (1).html",
                           name=session["name"],
                           tests_attempted=tests_attempted,
                           latest_score=f"{latest_score}%",
                           accuracy_trend=trend_str)

# TEST HOME
@app.route("/test")
def test_home():
    return render_template("test (1).html", mode="home")

# INSTRUCTIONS
@app.route("/instructions")
def instructions():
    return render_template("instructions.html")

# START TEST
@app.route("/start_test")
def start_test():
    session["q_index"]   = 0
    session["completed"] = []
    return redirect("/sections")

# SECTIONS
@app.route("/sections")
def sections():
    if "completed" not in session:
        session["completed"] = []

    db, cursor = get_cursor()
    cursor.execute("SELECT * FROM sections")
    sections = cursor.fetchall()
    cursor.close(); db.close()

    return render_template("test (1).html", mode="sections",
                           sections=sections, completed=session["completed"])

# QUESTION
@app.route("/question/<int:section_id>", methods=["GET", "POST"])
def question(section_id):

    db, cursor = get_cursor()
    cursor.execute("SELECT * FROM questions WHERE section_id=%s LIMIT 10", (section_id,))
    questions = cursor.fetchall()

    if "q_index" not in session:
        session["q_index"] = 0

    if "completed" not in session:
        session["completed"] = []

    if "test_id" not in session:
        cursor.execute("INSERT INTO tests(student_id) VALUES(%s)", (session["id"],))
        db.commit()
        cursor.execute("SELECT LAST_INSERT_ID() as id")
        session["test_id"] = cursor.fetchone()["id"]

    if request.method == "POST":
        selected   = request.form.get("ans")
        time_taken = request.form.get("time_taken", 0)

        correct_ans = questions[session["q_index"]]["correct_option"]
        is_correct  = 1 if selected == correct_ans else 0

        cursor.execute("""
            INSERT INTO test_answers(test_id, question_id, selected_option, is_correct, time_taken)
            VALUES(%s, %s, %s, %s, %s)
        """, (session["test_id"], questions[session["q_index"]]["id"],
              selected, is_correct, time_taken))
        db.commit()
        session["q_index"] += 1

    if session["q_index"] >= len(questions):
        if section_id not in session["completed"]:
            session["completed"].append(section_id)
            session.modified = True

        session["q_index"] = 0

        if len(session["completed"]) == 5:
            cursor.close(); db.close()
            session.pop("completed", None)
            session.pop("test_id", None)
            return redirect("/dashboard")

        cursor.close(); db.close()
        return redirect("/sections")

    cursor.close(); db.close()
    return render_template("test (1).html",
                           mode="question",
                           q=questions[session["q_index"]],
                           index=session["q_index"] + 1,
                           total=len(questions))

# RESULT
@app.route("/result")
def result():
    if "id" not in session:
        return redirect("/login")

    student_id = session["id"]
    db, cursor = get_cursor()

    cursor.execute("SELECT MAX(id) as test_id FROM tests WHERE student_id=%s", (student_id,))
    row     = cursor.fetchone()
    test_id = row["test_id"] if row else None

    if not test_id:
        cursor.close(); db.close()
        return render_template("result (1).html", total=0, score=0, section_perf={})

    cursor.execute("""
        SELECT q.section_id, ta.is_correct
        FROM test_answers ta
        JOIN questions q ON ta.question_id = q.id
        WHERE ta.test_id = %s
    """, (test_id,))
    data = cursor.fetchall()
    cursor.close(); db.close()

    total   = len(data)
    correct = sum(1 for d in data if d["is_correct"])

    section_perf = {}
    for d in data:
        sec = d["section_id"]
        if sec not in section_perf:
            section_perf[sec] = {"correct": 0, "total": 0}
        section_perf[sec]["total"] += 1
        if d["is_correct"]:
            section_perf[sec]["correct"] += 1

    return render_template("result (1).html",
                           total=total,
                           score=correct,
                           section_perf=section_perf)

# ANALYSIS
@app.route("/analysis")
def analysis():
    if "id" not in session:
        return redirect("/login")

    student_id = session["id"]
    db, cursor = get_cursor()

    cursor.execute("SELECT MAX(id) as test_id FROM tests WHERE student_id=%s", (student_id,))
    res = cursor.fetchone()

    if not res or res["test_id"] is None:
        cursor.close(); db.close()
        return render_template("analysis (1).html",
                               fast_correct=0, fast_wrong=0,
                               slow_correct=0, slow_wrong=0)

    cursor.execute("""
        SELECT time_taken, is_correct
        FROM test_answers WHERE test_id=%s
    """, (res["test_id"],))
    data = cursor.fetchall()
    cursor.close(); db.close()

    if not data:
        return render_template("analysis (1).html",
                               fast_correct=0, fast_wrong=0,
                               slow_correct=0, slow_wrong=0)

    fast_correct = sum(1 for d in data if d["time_taken"] <= 30 and     d["is_correct"])
    fast_wrong   = sum(1 for d in data if d["time_taken"] <= 30 and not d["is_correct"])
    slow_correct = sum(1 for d in data if d["time_taken"] >  30 and     d["is_correct"])
    slow_wrong   = sum(1 for d in data if d["time_taken"] >  30 and not d["is_correct"])

    return render_template("analysis (1).html",
                           fast_correct=fast_correct,
                           fast_wrong=fast_wrong,
                           slow_correct=slow_correct,
                           slow_wrong=slow_wrong)


if __name__ == "__main__":
    app.run(debug=True)
