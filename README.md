# 🚀 Team Task Manager

A full-stack web application that enables teams to efficiently manage projects and tasks with secure authentication and role-based access control.

---

## 📖 Overview

The **Team Task Manager** is designed to streamline collaboration within teams by allowing users to create projects, assign tasks, and track their progress. The system supports different user roles (Admin and Member), ensuring controlled access and better workflow management.

---

## ✨ Features

* 🔐 **Authentication System**

  * User Signup & Login
  * Session-based authentication

* 👥 **Role-Based Access Control**

  * Admin: Create projects, assign tasks
  * Member: View and update assigned tasks

* 📁 **Project Management**

  * Create and view projects

* ✅ **Task Management**

  * Create tasks
  * Assign tasks
  * Update task status (Pending → Completed)

* 📊 **Dashboard**

  * View all tasks and their current status

* 🚪 **Logout System**

  * Secure session termination

---

## 🛠️ Tech Stack

| Layer      | Technology           |
| ---------- | -------------------- |
| Backend    | Python (Flask)       |
| Frontend   | HTML, CSS, Bootstrap |
| Database   | SQLite               |
| Deployment | Railway              |

---

## 📂 Project Structure

```
Team-Task-Manager/
│
├── app.py                # Main Flask application
├── models.py             # Database models
├── requirements.txt      # Dependencies
├── Procfile              # Deployment config
├── database.db           # SQLite database
│
├── templates/            # HTML templates
│   ├── login.html
│   ├── signup.html
│   ├── dashboard.html
│   ├── projects.html
│   ├── tasks.html
│
└── README.md
```

---

## ⚙️ Installation & Setup (Local)

### 1. Clone the repository

```
git clone https://github.com/your-username/team-task-manager.git
cd team-task-manager
```

---

### 2. Install dependencies

```
pip install -r requirements.txt
```

---

### 3. Run the application

```
python app.py
```

---

### 4. Access the app

Open your browser and go to:

```
http://127.0.0.1:5000
```

---

## 🚀 Deployment (Railway)

1. Push your code to GitHub
2. Go to Railway
3. Click **New Project → Deploy from GitHub Repo**
4. Select your repository
5. Railway will automatically build and deploy the app
6. Click **Open App** to access your live application

---

## 👤 User Roles & Permissions

### 🔑 Admin

* Create projects
* Assign tasks
* Manage workflow

### 👨‍💻 Member

* View assigned tasks
* Update task status

---

## 🧪 How to Use the Application

1. Sign up as an Admin
2. Log in to the system
3. Create a new project
4. Add tasks to the project
5. Mark tasks as completed
6. Log out and log in as a Member
7. View and update assigned tasks

---

## 🌐 Live Demo

👉 *web-production-704d8.up.railway.app*

---

## 🔮 Future Enhancements

* Task deadlines and overdue tracking
* Assign tasks to specific users
* Improved UI/UX
* Notification system

---

## 📌 Key Highlights

* Built using Flask with REST-like architecture
* Implements role-based access control
* Uses relational database design (SQLite)
* Deployed on cloud platform (Railway)

---

## 👩‍💻 Author

**Preeti**
B.Tech Computer Science Engineering Student
Aspiring Software Engineer

---
