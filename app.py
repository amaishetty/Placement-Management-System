from flask import Flask, render_template, request, redirect
import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

# DATABASE CONNECTION
def get_db_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", ""),
        database=os.getenv("DB_NAME", "placement_db"),
        port=int(os.getenv("DB_PORT", 3306))
    )

try:
    db = get_db_connection()
except Exception:
    db = None

def get_db():
    global db
    if db is None:
        db = get_db_connection()
    elif hasattr(db, 'is_connected') and not db.is_connected():
        try:
            db.reconnect(attempts=3, delay=1)
        except Exception:
            db = get_db_connection()
    return db


# -------------------------------
# LOGIN PAGE
# -------------------------------
@app.route('/', methods=['GET','POST'])
def login():

    if request.method == 'POST':

        email = request.form['email']
        password = request.form['password']

        cursor = get_db().cursor()

        query = """
        SELECT * FROM ADMIN
        WHERE Adm_Email=%s AND Admin_Password=%s
        """

        cursor.execute(query,(email,password))
        result = cursor.fetchone()
        cursor.close()

        if result:
            return redirect('/home')
        else:
            return "Login Failed"

    return render_template("login.html")



   # instead of view_students
@app.route('/student_login', methods=['GET', 'POST'])
def student_login():
    if request.method == 'POST':
        email = request.form['email']
        student_id = request.form['student_id']

        cursor = get_db().cursor()

        query = """
        SELECT * FROM student_login
        WHERE student_email=%s AND student_id=%s
        """

        cursor.execute(query, (email, student_id))
        result = cursor.fetchone()
        cursor.close()

        if result:
            return redirect('/student_section')
        else:
            return render_template("student_login.html", error="User not found. Please sign up.")

    return render_template("student_login.html")

@app.route('/student_signup', methods=['GET', 'POST'])
def student_signup():
    if request.method == 'POST':
        email = request.form['email']
        student_id = request.form['student_id']

        cursor = get_db().cursor()

        query = """
        INSERT INTO student_login (student_email, student_id)
        VALUES (%s, %s)
        """

        cursor.execute(query, (email, student_id))
        get_db().commit()
        cursor.close()

        return redirect('/student_login')

    return render_template("student_signup.html")

# -------------------------------
# STUDENT SECTION PAGE
# -------------------------------
@app.route('/student_section')
def student_section():
    return render_template("student_section.html")

   # instead of view_students



# -------------------------------
# HOME PAGE
# -------------------------------
@app.route('/home')
def home():
    return render_template("home.html")

# -------------------------------
# ADD STUDENT
# -------------------------------
@app.route('/add_student', methods=['GET','POST'])
def add_student():

    if request.method == 'POST':

        sid = request.form['student_id']
        name = request.form['name']
        dept = request.form['department']
        email = request.form['email']
        phone = request.form['phone']
        cgpa = request.form['cgpa']
        year = request.form['year']
        resume = request.form['resume']
        admin = request.form['admin_id']

        cursor = get_db().cursor()

        query = """
        INSERT INTO student
        VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)
        """

        cursor.execute(query,(sid,name,dept,email,phone,cgpa,year,resume,admin))
        get_db().commit()
        cursor.close()

        return redirect('/add_application')

    return render_template("add_student.html")

# -------------------------------
# ADD COMPANY
# -------------------------------
@app.route('/add_company', methods=['GET','POST'])
def add_company():

    if request.method == 'POST':

        cid = request.form['company_id']
        cname = request.form['company_name']
        loc = request.form['location']
        industry = request.form['industry_type']
        hr = request.form['hr_name']
        contact = request.form['contact_no']
        admin = request.form['admin_id']

        cursor = get_db().cursor()

        query = """
        INSERT INTO company
        VALUES (%s,%s,%s,%s,%s,%s,%s)
        """

        cursor.execute(query,(cid,cname,loc,industry,hr,contact,admin))
        get_db().commit()
        cursor.close()

        return redirect('/view_company')

    return render_template("add_company.html")


# -------------------------------
# ADD APPLICATION
# -------------------------------
@app.route('/add_application', methods=['GET','POST'])
def add_application():

    if request.method == 'POST':

        app_id = request.form['application_id']
        date = request.form['application_date']
        status = request.form['status']
        student = request.form['student_id']
        job = request.form['job_id']

        cursor = get_db().cursor()

        query = """
        INSERT INTO application
        VALUES (%s,%s,%s,%s,%s)
        """

        cursor.execute(query,(app_id,date,status,student,job))
        get_db().commit()
        cursor.close()

        return redirect('/student_section')

    return render_template("add_application.html")

# -------------------------------
# SEE STUDENT STATUS (INPUT PAGE)
# -------------------------------
@app.route('/student_status')
def student_status():
    return render_template("student_status.html")


# -------------------------------
# RESULT PAGE
# -------------------------------
@app.route('/student_status_result', methods=['POST'])
def student_status_result():

    name = request.form['name']
    sid = request.form['student_id']

    cursor = get_db().cursor()

    query = """
    SELECT 
        s.student_name,
        s.student_id,
        c.company_name,
        j.job_title,
        j.salary,
        a.status
    FROM student s
    JOIN application a ON s.student_id = a.student_id
    JOIN job_role j ON a.job_id = j.job_id
    JOIN company c ON j.company_id = c.company_id
    WHERE s.student_name = %s AND s.student_id = %s
    """

    cursor.execute(query, (name, sid))
    data = cursor.fetchall()

    cursor.close()

    return render_template("student_status_result.html", data=data)



# -------------------------------
# PLACEMENT MANAGEMENT TABLE
# -------------------------------
@app.route('/placement_table')
def placement_table():
    return render_template("placement_table.html")


# =====================================================
# STUDENT MANAGEMENT SECTION
# =====================================================

# -------------------------------
# MANAGE STUDENT PAGE
# -------------------------------
@app.route('/manage_student')
def manage_student():
    return render_template("manage_student.html")




# -------------------------------
# VIEW STUDENT TABLE
# -------------------------------
@app.route('/view_students')
def view_students():

    cursor = get_db().cursor()
    cursor.execute("SELECT * FROM student")

    students = cursor.fetchall()
    cursor.close()

    return render_template("view_students.html", students=students)


# -------------------------------
# UPDATE STUDENT
# -------------------------------
@app.route('/update_student', methods=['GET','POST'])
def update_student():

    if request.method == 'POST':

        sid = request.form['student_id']

        cursor = get_db().cursor()
        cursor.execute("SELECT * FROM student WHERE student_id=%s",(sid,))

        student = cursor.fetchone()
        cursor.close()

        if student:
            return render_template("edit_student.html", student=student)
        else:
            return "Student Not Found"

    return render_template("update_student.html")


# -------------------------------
# SAVE UPDATED DATA
# -------------------------------
@app.route('/save_update', methods=['POST'])
def save_update():

    sid = request.form['student_id']
    email = request.form['email']
    phone = request.form['phone']
    cgpa = request.form['cgpa']

    cursor = get_db().cursor()

    query = """
    UPDATE student
    SET Email=%s, Phone_no=%s, CGPA=%s
    WHERE student_id=%s
    """

    cursor.execute(query,(email,phone,cgpa,sid))
    get_db().commit()
    cursor.close()

    return redirect('/view_students')


# =====================================================
# COMPANY MANAGEMENT SECTION
# =====================================================

# -------------------------------
# MANAGE COMPANY PAGE
# -------------------------------
@app.route('/manage_company')
def manage_company():
    return render_template("manage_company.html")





# -------------------------------
# VIEW COMPANY TABLE
# -------------------------------
@app.route('/view_company')
def view_company():

    cursor = get_db().cursor()
    cursor.execute("SELECT * FROM company")

    companies = cursor.fetchall()
    cursor.close()

    return render_template("view_company.html", companies=companies)


# =====================================================
# JOB MANAGEMENT SECTION
# =====================================================

# -------------------------------
# MANAGE JOB PAGE
# -------------------------------
@app.route('/manage_jobs')
def manage_jobs():
    return render_template("manage_jobs.html")


# -------------------------------
# ADD JOB
# -------------------------------
@app.route('/add_job', methods=['GET','POST'])
def add_job():

    if request.method == 'POST':

        job_id = request.form['job_id']
        title = request.form['job_title']
        salary = request.form['salary']
        cgpa = request.form['req_cgpa']
        location = request.form['job_location']
        description = request.form['job_description']
        company_id = request.form['company_id']

        cursor = get_db().cursor()

        query = """
        INSERT INTO job_role
        VALUES (%s,%s,%s,%s,%s,%s,%s)
        """

        cursor.execute(query,(job_id,title,salary,cgpa,location,description,company_id))
        get_db().commit()
        cursor.close()

        return redirect('/view_jobs')

    return render_template("add_job.html")


# -------------------------------
# VIEW JOB TABLE
# -------------------------------
@app.route('/view_jobs')
def view_jobs():

    cursor = get_db().cursor()
    cursor.execute("SELECT * FROM job_role")

    jobs = cursor.fetchall()
    cursor.close()

    return render_template("view_jobs.html", jobs=jobs)


# -------------------------------
# UPDATE JOB ROLE
# -------------------------------
@app.route('/update_job', methods=['GET','POST'])
def update_job():

    if request.method == 'POST':

        job_id = request.form['job_id']

        cursor = get_db().cursor()
        cursor.execute("SELECT * FROM job_role WHERE job_id=%s",(job_id,))

        job = cursor.fetchone()
        cursor.close()

        if job:
            return render_template("edit_job.html", job=job)
        else:
            return "Job Not Found"

    return render_template("update_job.html")


# -------------------------------
# SAVE UPDATED JOB
# -------------------------------
@app.route('/save_job_update', methods=['POST'])
def save_job_update():

    job_id = request.form['job_id']
    salary = request.form['salary']
    cgpa = request.form['req_cgpa']
    location = request.form['job_location']

    cursor = get_db().cursor()

    query = """
    UPDATE job_role
    SET Salary=%s, Req_cgpa=%s, Job_location=%s
    WHERE job_id=%s
    """

    cursor.execute(query,(salary,cgpa,location,job_id))
    get_db().commit()
    cursor.close()

    return redirect('/view_jobs')

# -------------------------------
# MANAGE APPLICATION PAGE
# -------------------------------
@app.route('/manage_application')
def manage_application():
    return render_template("manage_application.html")




# -------------------------------
# VIEW APPLICATION TABLE
# -------------------------------
@app.route('/view_application')
def view_application():

    cursor = get_db().cursor()
    cursor.execute("SELECT * FROM application")

    applications = cursor.fetchall()
    cursor.close()

    return render_template("view_application.html", applications=applications)


# -------------------------------
# UPDATE APPLICATION
# -------------------------------
@app.route('/update_application', methods=['GET','POST'])
def update_application():

    if request.method == 'POST':

        app_id = request.form['application_id']

        cursor = get_db().cursor()
        cursor.execute("SELECT * FROM application WHERE application_id=%s",(app_id,))

        application = cursor.fetchone()
        cursor.close()

        if application:
            return render_template("edit_application.html", application=application)
        else:
            return "Application Not Found"

    return render_template("update_application.html")


# -------------------------------
# SAVE UPDATED APPLICATION
# -------------------------------
@app.route('/save_application_update', methods=['POST'])
def save_application_update():

    app_id = request.form['application_id']
    status = request.form['status']

    cursor = get_db().cursor()

    query = """
    UPDATE application
    SET Status=%s
    WHERE application_id=%s
    """

    cursor.execute(query,(status,app_id))
    get_db().commit()
    cursor.close()

    return redirect('/view_application')

# -------------------------------
# MANAGE ADMIN PAGE
# -------------------------------
@app.route('/manage_admin')
def manage_admin():
    return render_template("manage_admin.html")


# -------------------------------
# ADD ADMIN
# -------------------------------
@app.route('/add_admin', methods=['GET','POST'])
def add_admin():

    if request.method == 'POST':

        admin_id = request.form['admin_id']
        name = request.form['name']
        email = request.form['email']
        password = request.form['password']
        super_admin = request.form['super_admin']

        cursor = get_db().cursor()

        query = """
        INSERT INTO admin
        VALUES (%s,%s,%s,%s,%s)
        """

        cursor.execute(query,(admin_id,name,email,password,super_admin))
        get_db().commit()
        cursor.close()

        return redirect('/view_admin')

    return render_template("add_admin.html")


# -------------------------------
# VIEW ADMIN TABLE
# -------------------------------
@app.route('/view_admin')
def view_admin():

    cursor = get_db().cursor()
    cursor.execute("SELECT * FROM admin")

    admins = cursor.fetchall()
    cursor.close()

    return render_template("view_admin.html", admins=admins)


# -------------------------------
# UPDATE ADMIN
# -------------------------------
@app.route('/update_admin', methods=['GET','POST'])
def update_admin():

    if request.method == 'POST':

        admin_id = request.form['admin_id']

        cursor = get_db().cursor()
        cursor.execute("SELECT * FROM admin WHERE admin_id=%s",(admin_id,))

        admin = cursor.fetchone()
        cursor.close()

        if admin:
            return render_template("edit_admin.html", admin=admin)
        else:
            return "Admin Not Found"

    return render_template("update_admin.html")


# -------------------------------
# SAVE UPDATED ADMIN
# -------------------------------
@app.route('/save_admin_update', methods=['POST'])
def save_admin_update():

    admin_id = request.form['admin_id']
    email = request.form['email']
    password = request.form['password']

    cursor = get_db().cursor()

    query = """
    UPDATE admin
    SET Adm_Email=%s, Admin_Password=%s
    WHERE Admin_ID=%s
    """

    cursor.execute(query,(email,password,admin_id))
    get_db().commit()
    cursor.close()

    return redirect('/view_admin')

# -------------------------------
# PLACEMENT MANAGEMENT OPERATIONS PAGE
# -------------------------------
@app.route('/placement_operations')
def placement_operations():
    return render_template("placement_operations.html")

# ----------------------------------
# VIEW PLACED STUDENTS
# ----------------------------------

# ----------------------------------
# VIEW STUDENT APPLICATION STATUS
# ----------------------------------

@app.route('/placed_students')
def placed_students():

    cursor = get_db().cursor()

    query = """
    SELECT 
        s.student_id,
        s.student_name,
        c.company_name,
        j.job_title,
        j.salary,
        a.status
    FROM student s
    JOIN application a ON s.student_id = a.student_id
    JOIN job_role j ON a.job_id = j.job_id
    JOIN company c ON j.company_id = c.company_id
    """

    cursor.execute(query)

    students = cursor.fetchall()

    cursor.close()

    return render_template("placed_students.html", students=students)
# -------------------------------------
# STUDENTS BY STATE (INPUT PAGE)
# -------------------------------------

@app.route('/students_by_status')
def students_by_status():
    return render_template("students_by_status.html")


# -------------------------------------
# RESULT PAGE
# -------------------------------------

@app.route('/students_by_status_result', methods=['POST'])
def students_by_status_result():

    status = request.form['status']

    cursor = get_db().cursor()

    query = """
    SELECT s.student_name,
           c.company_name,
           j.job_title,
           a.status
    FROM student s
    JOIN application a ON s.student_id = a.student_id
    JOIN job_role j ON a.job_id = j.job_id
    JOIN company c ON j.company_id = c.company_id
    WHERE a.status = %s
    """

    cursor.execute(query,(status,))

    data = cursor.fetchall()

    cursor.close()

    return render_template("students_by_status_result.html", students=data, status=status)

# -----------------------------------------
# STUDENTS BY COMPANY & JOB ROLE (INPUT)
# -----------------------------------------

@app.route('/students_company_job')
def students_company_job():
    return render_template("students_company_job.html")


# -----------------------------------------
# RESULT PAGE
# -----------------------------------------

@app.route('/students_company_job_result', methods=['POST'])
def students_company_job_result():

    company = request.form['company']
    job = request.form['job']

    cursor = get_db().cursor()

    query = """
    SELECT s.student_name,
           s.department,
           j.salary
    FROM student s
    JOIN application a ON s.student_id = a.student_id
    JOIN job_role j ON a.job_id = j.job_id
    JOIN company c ON j.company_id = c.company_id
    WHERE c.company_name=%s AND j.job_title=%s
    """

    cursor.execute(query,(company,job))

    data = cursor.fetchall()

    cursor.close()

    return render_template("students_company_job_result.html", students=data)

# -----------------------------------------
# STUDENTS BY PASSING YEAR (INPUT PAGE)
# -----------------------------------------

@app.route('/students_passing_year')
def students_passing_year():
    return render_template("students_passing_year.html")


# -----------------------------------------
# RESULT PAGE
# -----------------------------------------

@app.route('/students_passing_year_result', methods=['POST'])
def students_passing_year_result():

    year = request.form['year']

    cursor = get_db().cursor()

    query = """
    SELECT COUNT(DISTINCT s.student_id) AS total_students,
           MAX(j.salary) AS max_salary
    FROM student s
    JOIN application a ON s.student_id = a.student_id
    JOIN job_role j ON a.job_id = j.job_id
    WHERE s.Passing_year = %s AND a.status = 'Selected'
    """

    cursor.execute(query, (year,))
    result = cursor.fetchone()

    cursor.close()

    return render_template(
        "students_passing_year_result.html",
        year=year,
        total_students=result[0],
        max_salary=result[1]
    )
# ------------------------------
# STUDENTS BY BRANCH (INPUT)
# ------------------------------

@app.route('/students_branch')
def students_branch():
    return render_template("students_branch.html")


# ------------------------------
# RESULT
# ------------------------------

@app.route('/students_branch_result', methods=['POST'])
def students_branch_result():

    branch = request.form['branch']

    cursor = get_db().cursor()

    query = """
    SELECT s.student_name,
           s.student_id,
           c.company_name,
           j.job_title,
           a.status
    FROM student s
    JOIN application a ON s.student_id = a.student_id
    JOIN job_role j ON a.job_id = j.job_id
    JOIN company c ON j.company_id = c.company_id
    WHERE s.department=%s
    """

    cursor.execute(query,(branch,))
    data = cursor.fetchall()
    cursor.close()

    return render_template("students_branch_result.html", students=data, branch=branch)

# -----------------------------------------
# STUDENTS ELIGIBLE FOR JOBS (INPUT PAGE)
# -----------------------------------------

@app.route('/eligible_students')
def eligible_students():
    return render_template("eligible_students.html")


# -----------------------------------------
# RESULT PAGE
# -----------------------------------------

@app.route('/eligible_students_result', methods=['POST'])
def eligible_students_result():

    cgpa = request.form['cgpa']

    cursor = get_db().cursor()

    query = """
    SELECT s.student_name,
           s.cgpa,
           j.job_title,
           j.req_cgpa
    FROM student s
    JOIN job_role j
    ON s.cgpa >= j.req_cgpa
    WHERE s.cgpa >= %s
    """

    cursor.execute(query,(cgpa,))
    students = cursor.fetchall()

    cursor.close()

    return render_template("eligible_students_result.html", students=students, cgpa=cgpa)

# ---------------------------------
# NUMBER OF STUDENTS APPLIED PER JOB
# ---------------------------------

@app.route('/students_per_job')
def students_per_job():
    return render_template("students_per_job.html")


@app.route('/students_per_job_result', methods=['POST'])
def students_per_job_result():

    job_role = request.form['job_role']

    cursor = get_db().cursor()

    query = """
    SELECT j.job_title,
           COUNT(a.student_id) AS total_students
    FROM job_role j
    LEFT JOIN application a
    ON j.job_id = a.job_id
    WHERE j.job_title = %s
    GROUP BY j.job_title
    """

    cursor.execute(query,(job_role,))
    result = cursor.fetchall()

    cursor.close()

    return render_template("students_per_job_result.html", result=result, job_role=job_role)

# -----------------------------------------
# STUDENTS NOT APPLIED TO ANY JOB
# -----------------------------------------

@app.route('/students_not_applied')
def students_not_applied():

    cursor = get_db().cursor()

    query = """
    SELECT s.student_id,
           s.student_name,
           s.department,
           s.cgpa
    FROM student s
    LEFT JOIN application a
    ON s.student_id = a.student_id
    WHERE a.student_id IS NULL
    """

    cursor.execute(query)

    students = cursor.fetchall()

    cursor.close()

    return render_template("students_not_applied.html", students=students)

# -------------------------------
# STUDENTS BY INDUSTRY TYPE
# -------------------------------

@app.route('/students_industry')
def students_industry():
    return render_template("students_industry.html")


@app.route('/students_industry_result', methods=['POST'])
def students_industry_result():

    industry = request.form['industry']

    cursor = get_db().cursor()

    query = """
    SELECT s.student_name,
           s.department,
           c.company_name,
           j.job_title,
           c.industry_type
    FROM student s
    JOIN application a ON s.student_id = a.student_id
    JOIN job_role j ON a.job_id = j.job_id
    JOIN company c ON j.company_id = c.company_id
    WHERE c.industry_type = %s
    """

    cursor.execute(query,(industry,))
    result = cursor.fetchall()

    cursor.close()

    return render_template("students_industry_result.html", result=result, industry=industry)
# -----------------------------------
# STUDENTS ELIGIBLE FOR MAX JOBS
# -----------------------------------

@app.route('/max_jobs')
def max_jobs():
    return render_template("max_jobs.html")


@app.route('/max_jobs_result', methods=['POST'])
def max_jobs_result():

    cgpa = request.form['cgpa']

    cursor = get_db().cursor()

    query = """
    SELECT s.student_name,
           s.cgpa,
           COUNT(j.job_id) AS eligible_jobs
    FROM student s
    JOIN job_role j
    ON s.cgpa >= j.Req_cgpa
    WHERE s.cgpa >= %s
    GROUP BY s.student_name, s.cgpa
    ORDER BY eligible_jobs DESC
    """

    cursor.execute(query,(cgpa,))
    result = cursor.fetchall()

    cursor.close()

    return render_template("max_jobs_result.html", result=result, cgpa=cgpa)

# -------------------------------
# LOGOUT
# -------------------------------
@app.route('/logout')
def logout():
    return redirect('/')




# -------------------------------
# RUN APP
# -------------------------------
if __name__ == "__main__":
    app.run(debug=True)