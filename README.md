# TodoFastAPI 🚀

A full-stack **Todo Management Application** built with **FastAPI**, **SQLAlchemy**, **MySQL**, and **Jinja2 Templates**.  
The application allows users to create accounts, securely authenticate, and manage their daily tasks with complete CRUD functionality.

## 🌐 Live Demo

🔗 **Application URL:**  
https://todofastapi-pina.onrender.com

---

## 📌 Features

- User Registration and Login
- Cookie-based Authentication
- Password Hashing
- Create, Read, Update, Delete (CRUD) Todo Operations
- User-specific Todo Management
- Todo Priority Management
- Due Date Tracking
- Database Integration with MySQL
- SQLAlchemy ORM
- Alembic Database Migrations
- Server-side Rendering using Jinja2
- Responsive Web Interface

---

## 🛠️ Tech Stack

### Backend
- Python
- FastAPI
- SQLAlchemy
- Alembic
- Uvicorn

### Frontend
- HTML
- CSS
- JavaScript
- Jinja2 Templates

### Database
- MySQL

### Authentication
- JWT Authentication
- Passlib
- Bcrypt

### Tools & Deployment
- PyCharm
- Git & GitHub
- Postman
- Render

---

## 📂 Project Structure

```
TodoFastAPI/
│
├── TodoApp/
│   │
│   ├── routers/
│   │   ├── auth.py
│   │   ├── todos.py
│   │   ├── users.py
│   │   └── admin.py
│   │
│   ├── templates/
│   │   ├── login.html
│   │   ├── register.html
│   │   └── todos.html
│   │
│   ├── static/
│   │   ├── css/
│   │   └── js/
│   │
│   ├── alembic/
│   │
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   └── requirements.txt
│
└── README.md
```

---

## ⚙️ Installation and Setup

### 1. Clone Repository

```bash
git clone <repository-url>
```

Navigate into the project:

```bash
cd TodoFastAPI
```

---

### 2. Create Virtual Environment

```bash
python -m venv env
```

Activate virtual environment:

### Windows

```bash
env\Scripts\activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Configure Database

Update your database configuration in:

```
database.py
```

Example:

```python
DATABASE_URL = "mysql+pymysql://username:password@localhost/database_name"
```

---

### 5. Run Database Migration

```bash
alembic upgrade head
```

---

### 6. Run Application

```bash
python -m uvicorn TodoApp.main:app --reload
```

Application will start at:

```
http://127.0.0.1:8000
```

---

## 📖 API Documentation

FastAPI provides automatic API documentation.

Swagger UI:

```
http://127.0.0.1:8000/docs
```

ReDoc:

```
http://127.0.0.1:8000/redoc
```

---

## 🔐 Authentication Flow

1. User registers an account
2. Password is securely hashed
3. User logs in using credentials
4. JWT token is generated
5. Authenticated users can manage their personal todos

---

## 🚀 Deployment

The application is deployed using **Render**.

Deployment command:

```bash
uvicorn TodoApp.main:app --host 0.0.0.0 --port $PORT
```

---

## 🔮 Future Enhancements

- Add React frontend
- Add email notifications
- Add task categories
- Add search and filtering
- Add Docker support
- Add cloud database deployment

---

## 👨‍💻 Author

**Annadi Vighnatha**

B.Tech Computer Science Engineering (AI & ML)
