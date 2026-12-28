# 🎓 Student Management System

A web-based Student Management System built using **Python, Django, HTML, CSS, and Bootstrap**. This application helps manage student records efficiently with a simple and user-friendly interface.

## 📌 About The Project

The Student Management System is a Django-based web application designed to simplify student record management.

It allows users to add, view, update, delete, search, and manage student information easily.

This project demonstrates practical knowledge of Django web development, database operations, CRUD functionality, and frontend design.

## ✨ Features

- ➕ Add New Students
- 📋 View All Students
- ✏️ Update Student Details
- 🗑️ Delete Student Records
- 🔍 Search Student Information
- 📦 Bulk Add Students
- 🔐 Django Admin Panel
- 📱 Responsive User Interface
- 💾 Database Management

## 🛠️ Technologies Used

| Technology | Description |
|---|---|
| Python | Backend Programming |
| Django | Web Framework |
| HTML5 | Page Structure |
| CSS3 | Styling |
| Bootstrap 5 | Responsive UI |
| SQLite | Database |
| Git & GitHub | Version Control |

## 📸 Project Screenshots

### 1. Home Page
![Home page of the Student Management System showing the main dashboard and navigation options](screenshots/home.png)

### 2. Student List
![Student list page displaying student records in a table within the management interface](screenshots/studentlist.png)

### 3. Add Student
![Add student page showing a form for entering a new student's details](screenshots/addstudent.png)

![Add student page displaying a second view of the student registration form](screenshots/addstudent1.png)

### 4. Update Student
![Update student page showing an existing student record in an editable form](screenshots/updatestudent.png)

### 5. Bulk Add Students
![Bulk add student page showing controls for adding multiple student records at once](screenshots/bulkaddstudent.png)

![Bulk add student page showing a second view of the batch import or entry form](screenshots/bulkaddstudent1.png)



## ⚙️ Installation and Setup

Follow these steps to run this project locally.

### 1. Clone Repository

```bash
git clone https://github.com/ankita-kumari2003/student_Management_System.git
```

### 2. Open Project Directory

```bash
cd student_Management_System
```

### 3. Create Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### 5. Install Django

```bash
pip install django
```

### 6. Apply Database Migrations

```bash
python manage.py migrate
```

### 7. Run Development Server

```bash
python manage.py runserver
```

Open your browser:

http://127.0.0.1:8000/

## 📂 Project Structure

```text
student_Management_System/
│
├── students/
│   ├── migrations/
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   └── admin.py
│
├── studentproject/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── templates/
├── static/
├── screenshots/
│
├── manage.py
└── README.md
```

## 🎯 Learning Outcomes

- Understanding Django MVT Architecture.
- Implementing CRUD Operations.
- Creating and managing Django Models.
- Working with ModelForms.
- Handling Database Operations.
- Designing responsive web pages.
- Using Git and GitHub for project management.

## 🚀 Future Improvements

- Student Login and Registration.
- Attendance Management.
- Student Performance Reports.
- Export Student Records to Excel or PDF.

## 👩‍💻 Developer

**Ankita Kumari**

Python & Django Developer

GitHub: https://github.com/ankita-kumari2003