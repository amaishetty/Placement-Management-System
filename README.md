# Placement Management System Using Flask and MySQL

## Project Description

Placement Management System Using Flask and MySQL is a full-stack web application designed to streamline campus recruitment drives, student application tracking, company registration, and placement analytics for academic institutions.

The platform provides a centralized portal for administrators to manage student records, company profiles, job openings, and application workflows, while offering students a dedicated portal to view eligible positions, track application statuses, and manage their recruitment process.

---

## Short Description (For GitHub About Section)

A full-stack web application built with Python Flask and MySQL for managing campus recruitment, student applications, company postings, and placement analytics.

---

## Key Features

- **Administrator Portal**:
  - Secure login and administrator account management.
  - Complete Student Management (add, edit, update, and search profiles, CGPA, branch, and contact information).
  - Company Management (register recruiting companies, manage HR details, locations, and industry domains).
  - Job Posting System (create job roles, specify required CGPA eligibility, salaries, and descriptions).
  - Application Management (track and update student application statuses: Applied, Shortlisted, Selected, Rejected).

- **Student Portal**:
  - Student registration and secure authentication.
  - Student dashboard for viewing placement opportunities.

- **Placement Analytics & Reporting**:
  - Filter and view eligible students based on CGPA criteria.
  - Report placed vs unplaced students.
  - Analytics by branch, passing year, industry type, and job role.
  - Maximum job eligibility analysis per student.

---

## Tech Stack

- **Backend**: Python 3, Flask, `mysql-connector-python`, `python-dotenv`
- **Frontend**: HTML5, CSS3, JavaScript, Google Fonts (Poppins), FontAwesome
- **Database**: MySQL 8.0+

---

## Repository Structure

```
.
├── app.py              # Main Flask application with routes and database handlers
├── schema.sql          # Production SQL script for database and table setup
├── my.sql              # SQL database script and sample data insertion
├── requirements.txt    # Python dependency packages
├── .env.example        # Environment variable configuration template
├── .gitignore          # Git exclusion rules
├── templates/          # Jinja2 HTML view templates for admin and student UI
└── README.md           # Project documentation and setup guide
```

---

## Prerequisites

- Python 3.8 or higher
- MySQL Server 8.0 or higher

---

## Setup & Installation

1. **Clone the Repository**
   ```bash
   git clone https://github.com/YOUR_USERNAME/placement-management-system.git
   cd placement-management-system
   ```

2. **Set Up Virtual Environment**
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Initialize Database**
   - Import `schema.sql` into MySQL:
     ```bash
     mysql -u root -p < schema.sql
     ```

5. **Configure Environment Variables**
   - Copy `.env.example` to `.env`:
     ```bash
     cp .env.example .env
     ```
   - Update `.env` with your MySQL connection credentials:
     ```env
     DB_HOST=localhost
     DB_USER=root
     DB_PASSWORD=your_mysql_password
     DB_NAME=placement_db
     DB_PORT=3306
     ```

6. **Run the Application**
   ```bash
   python app.py
   ```
   Open `http://127.0.0.1:5000` in your web browser.

---

## License

Distributed under the MIT License. See `LICENSE` for more information.
