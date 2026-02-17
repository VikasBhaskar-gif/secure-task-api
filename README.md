# Secure Task Management API

A secure RESTful backend API built using FastAPI that supports user authentication, JWT-based authorization, role-based access control, and task management with ownership protection.

This project demonstrates secure backend development concepts including password hashing, stateless authentication, dependency injection, and database relationships using SQLAlchemy.

---

## Tech Stack

- FastAPI
- SQLAlchemy (ORM)
- SQLite
- JWT Authentication (python-jose)
- Password Hashing (bcrypt via passlib)
- OAuth2 Password Flow
- Uvicorn

---

## Features

- User Registration
- Secure Login with JWT token issuance
- Password hashing using bcrypt
- Protected routes using OAuth2
- Role-based access control (Admin / User)
- Task CRUD operations
- Ownership enforcement (users can only modify their own tasks)
- Admin route to view all tasks

---

## Project Structure

secure-task-api/
│
├── app/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── auth.py
│   └── routes/
│       ├── users.py
│       └── tasks.py
│
├── requirements.txt
└── README.md

---

## Installation & Setup

1. Clone the repository

git clone <your-repo-link>
cd secure-task-api

2. Create virtual environment

Windows:
python -m venv venv
venv\Scripts\activate

Mac/Linux:
python3 -m venv venv
source venv/bin/activate

3. Install dependencies

pip install -r requirements.txt

If installing manually:

pip install fastapi uvicorn sqlalchemy passlib[bcrypt] python-jose python-multipart email-validator bcrypt==4.0.1

---

## Run the Server

python -m uvicorn app.main:app --reload

Server runs at:
http://127.0.0.1:8000

Swagger UI:
http://127.0.0.1:8000/docs

---

## API Usage Flow

1. Register User

POST /register

Example:
{
  "username": "user1",
  "email": "user1@gmail.com",
  "password": "1234"
}

2. Login

Click "Authorize" in Swagger and enter username and password.
A JWT token will be issued automatically.

3. Create Task (Authenticated)

POST /tasks

Example:
{
  "title": "Learn FastAPI",
  "description": "Understand JWT authentication"
}

4. View Your Tasks

GET /tasks

Returns only tasks owned by the logged-in user.

5. Update or Delete Task

PUT /tasks/{task_id}
DELETE /tasks/{task_id}

Ownership is enforced — users cannot modify others' tasks.

6. Admin Access

GET /admin/tasks

Accessible only if is_admin = True.

---

## Authentication Architecture

- Passwords are hashed using bcrypt.
- JWT tokens are generated on login.
- Tokens are verified on each protected request.
- Authentication is stateless.
- Role-based access control ensures admin-only routes.

---

## Concepts Demonstrated

- REST API design
- OAuth2 password flow
- JWT-based stateless authentication
- Dependency injection in FastAPI
- SQLAlchemy ORM relationships
- Role-based authorization
- Proper HTTP error handling
- Secure password storage

---

## Why This Project Matters

This project demonstrates backend engineering fundamentals required for real-world applications:

- Secure authentication systems
- Database modeling with relationships
- Access control logic
- API architecture design
- Clean modular project structure

It reflects production-level backend design patterns suitable for scalable systems.
