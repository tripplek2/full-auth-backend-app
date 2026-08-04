# Productivity Task Management API

A secure, RESTful backend API for managing personal tasks. The application allows users to register, authenticate using JSON Web Tokens (JWT), and perform full CRUD operations on their own tasks. It is built with Flask and follows a modular architecture that emphasizes reusability, clean code, and maintainability.

---

# Features

## Authentication

* User registration
* Secure password hashing with Bcrypt
* User login with JWT authentication
* Protected routes using JWT
* Authenticated user profile endpoint
* Configurable JWT expiration

## Task Management

* Create tasks
* Retrieve all authenticated user's tasks
* Retrieve a single task
* Update existing tasks
* Delete tasks
* User ownership protection (users can only access their own tasks)

## Additional Features

* Pagination
* Filtering by task status
* Filtering by task priority
* Input validation
* Standardized API responses
* Database migrations using Flask-Migrate
* Seed script for sample data
* Modular project structure

---

# Tech Stack

* Python 3
* Flask
* Flask-SQLAlchemy
* Flask-Migrate
* Flask-JWT-Extended
* Flask-Bcrypt
* Flask-CORS
* Marshmallow
* SQLite

---

# Project Structure

```text
full-auth-backend-app/
│
├── migrations/
├── instance/
├── server/
│   ├── controllers/
│   │   ├── auth_controller.py
│   │   └── task_controller.py
│   │
│   ├── models/
│   │   ├── base_model.py
│   │   ├── user.py
│   │   ├── task.py
│   │   └── __init__.py
│   │
│   ├── schemas/
│   ├── utils/
│   │   ├── responses.py
│   │   ├── validators.py
│   │   ├── pagination.py
│   │   ├── helpers.py
│   │   └── database.py
│   │
│   ├── app.py
│   ├── config.py
│   ├── extensions.py
│   ├── routes.py
│   └── seed.py
│
├── .env
├── requirements.txt
├── run.py
└── README.md
```

---

# Installation

Clone the repository

```bash
git clone <repository-url>
```

Navigate into the project

```bash
cd full-auth-backend-app
```

Create a virtual environment

```bash
python -m venv venv
```

Activate the virtual environment

Windows

```bash
venv\Scripts\activate
```

Linux/macOS

```bash
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create a `.env` file in the project root.

```env
FLASK_APP=run.py
FLASK_ENV=development

SECRET_KEY=your_secret_key
JWT_SECRET_KEY=your_jwt_secret_key

DATABASE_URL=sqlite:///app.db
```

---

# Database Setup

Initialize migrations

```bash
flask db init
```

Create a migration

```bash
flask db migrate -m "Initial migration"
```

Apply migrations

```bash
flask db upgrade
```

---

# Seed the Database

Populate the database with sample users and tasks.

```bash
python -m server.seed
```

---

# Running the Application

Start the development server

```bash
python run.py
```

The API will be available at:

```text
http://127.0.0.1:5000
```

---

# Authentication

Most endpoints require a JWT access token.

Include the token in the request header.

```text
Authorization: Bearer <access_token>
```

---

# API Endpoints

## Authentication

| Method | Endpoint      | Description            |
| ------ | ------------- | ---------------------- |
| POST   | `/api/signup` | Register a new user    |
| POST   | `/api/login`  | Authenticate a user    |
| GET    | `/api/me`     | Get authenticated user |

---

## Tasks

| Method | Endpoint          | Description        |
| ------ | ----------------- | ------------------ |
| POST   | `/api/tasks`      | Create a task      |
| GET    | `/api/tasks`      | Retrieve all tasks |
| GET    | `/api/tasks/<id>` | Retrieve one task  |
| PATCH  | `/api/tasks/<id>` | Update a task      |
| DELETE | `/api/tasks/<id>` | Delete a task      |

---

# Pagination

Retrieve paginated tasks.

Example

```
GET /api/tasks?page=1&per_page=5
```

Response includes

* current page
* items per page
* total records
* total pages
* next page availability
* previous page availability

---

# Filtering

Filter by status

```
GET /api/tasks?status=Pending
```

Filter by priority

```
GET /api/tasks?priority=High
```

Combine filters

```
GET /api/tasks?status=Completed&priority=Low
```

Combine filters with pagination

```
GET /api/tasks?status=Pending&page=1&per_page=5
```

---

# Example Requests

## Register

```bash
curl -X POST http://127.0.0.1:5000/api/signup \
-H "Content-Type: application/json" \
-d '{
  "username":"john",
  "email":"john@example.com",
  "password":"password123"
}'
```

---

## Login

```bash
curl -X POST http://127.0.0.1:5000/api/login \
-H "Content-Type: application/json" \
-d '{
  "email":"john@example.com",
  "password":"password123"
}'
```

---

## Create Task

```bash
curl -X POST http://127.0.0.1:5000/api/tasks \
-H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
-H "Content-Type: application/json" \
-d '{
  "title":"Finish Flask Project",
  "description":"Complete backend API",
  "status":"Pending",
  "priority":"High",
  "due_date":"2026-08-15"
}'
```

---

## Get Tasks

```bash
curl http://127.0.0.1:5000/api/tasks \
-H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

---

## Update Task

```bash
curl -X PATCH http://127.0.0.1:5000/api/tasks/1 \
-H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
-H "Content-Type: application/json" \
-d '{
  "status":"Completed"
}'
```

---

## Delete Task

```bash
curl -X DELETE http://127.0.0.1:5000/api/tasks/1 \
-H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

---

# Validation

The API validates:

* Required fields
* Task status
* Task priority
* Due date format
* Duplicate usernames
* Duplicate email addresses

---

# Standard API Responses

Successful requests

```json
{
    "success": true,
    "message": "Operation completed successfully.",
    "data": {}
}
```

Failed requests

```json
{
    "success": false,
    "message": "Error message."
}
```

---

# Security

* Passwords are hashed using Flask-Bcrypt.
* JWT protects authenticated endpoints.
* Users can only access and manage their own tasks.
* JWT expiration is configurable.
* Sensitive configuration values are stored in environment variables.

---

# Future Improvements

* Refresh token authentication
* Search by task title
* Sorting by due date or priority
* Unit and integration tests
* Docker support
* CI/CD pipeline
* PostgreSQL deployment
* API documentation with Swagger/OpenAPI

---

# Author

**Kelvin Korir**

Backend Developer

---

# License

This project is intended for educational purposes.
