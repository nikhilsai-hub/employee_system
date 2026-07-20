# Employee Leave Management System

## Project Overview

Employee Leave Management System is a FastAPI-based REST API application that helps organizations manage employee leave requests efficiently. It provides secure authentication, employee management, leave request management, approval workflow, leave balance tracking, and reporting.

---

## Features

- JWT Authentication
- User Registration
- User Login
- Employee Management
- Leave Type Management
- Leave Request Management
- Leave Approval
- Leave Balance Management
- Employee Leave Reports
- Approved Leave Reports
- Pending Leave Reports
- Rejected Leave Reports
- Leave Balance Reports

---

## Technologies Used

- Python 3.14
- FastAPI
- SQLAlchemy
- MySQL
- Pydantic
- Uvicorn
- Passlib (bcrypt)
- JWT Authentication

---

## Project Structure

```
employee_system_api/

│── routers/
│   ├── auth.py
│   ├── employees.py
│   ├── leave_types.py
│   ├── leave_requests.py
│   ├── leave_balance.py
│   ├── approvals.py
│   └── reports.py

│── database.py
│── models.py
│── schemas.py
│── crud.py
│── oauth2.py
│── utils.py
│── main.py
│── requirements.txt
│── README.md
```

---

## Database

Database Name

```
employee_system_db
```

Tables

```
users
employees
leave_types
leave_requests
leave_balance
leave_approvals
```

---

## Installation

Clone the project

```bash
git clone <repository_url>
```

Go to project folder

```bash
cd employee_system_api
```

Create Virtual Environment

```bash
python -m venv venv
```

Activate Virtual Environment

Windows

```bash
venv\Scripts\activate
```

Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run Project

```bash
uvicorn main:app --reload
```

Application URL

```
http://127.0.0.1:8000
```

Swagger UI

```
http://127.0.0.1:8000/docs
```

ReDoc

```
http://127.0.0.1:8000/redoc
```

---

## Authentication

### Register

```
POST /auth/register
```

### Login

```
POST /auth/login
```

Returns JWT Access Token.

---

## API Endpoints

### Users

- Register User
- Login User

### Employees

- Create Employee
- Get All Employees
- Get Employee By ID
- Update Employee
- Delete Employee

### Leave Types

- Create Leave Type
- Get All Leave Types
- Get Leave Type
- Update Leave Type
- Delete Leave Type

### Leave Requests

- Apply Leave
- View Leave Requests
- Update Leave Request
- Cancel Leave
- Delete Leave Request

### Leave Balance

- Add Leave Balance
- View Leave Balance
- Update Leave Balance
- Delete Leave Balance

### Leave Approval

- Approve Leave
- View Approvals

### Reports

- Employee Leave Report
- Employee Leave Balance Report
- Approved Leaves Report
- Pending Leaves Report
- Rejected Leaves Report

---

## Authentication

All protected APIs require

```
Authorization

Bearer <JWT Token>
```

---

## Testing

The project has been tested using

- Postman
- Swagger UI

---

## Author

**Name:** Nikhil

**Project:** Employee Leave Management System

**Backend:** FastAPI + MySQL