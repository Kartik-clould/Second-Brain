# 🧠 Second Brain

### Your personal knowledge management system.

**Capture. Organize. Remember.**

Second Brain is a knowledge management application designed to help users store, organize, and manage their important information in one centralized place.

The goal is to build a personal digital workspace where users can securely manage their notes and eventually use AI-powered capabilities to retrieve information, discover connections, and make better use of their knowledge.

\<p align="center">   \<img src="[https://img.shields.io/badge/Status-In%20Development-orange?style=for-the-badge](https://img.shields.io/badge/Status-In%20Development-orange?style=for-the-badge)" alt="Project Status"/>   \<img src="[https://img.shields.io/badge/Python-3.13-blue?style=for-the-badge&logo=python&logoColor=white](https://img.shields.io/badge/Python-3.13-blue?style=for-the-badge\&logo=python\&logoColor=white)" alt="Python"/>   \<img src="[https://img.shields.io/badge/FastAPI-Backend-009688?style=for-the-badge&logo=fastapi&logoColor=white](https://img.shields.io/badge/FastAPI-Backend-009688?style=for-the-badge\&logo=fastapi\&logoColor=white)" alt="FastAPI"/>   \<img src="[https://img.shields.io/badge/PostgreSQL-Database-4169E1?style=for-the-badge&logo=postgresql&logoColor=white](https://img.shields.io/badge/PostgreSQL-Database-4169E1?style=for-the-badge\&logo=postgresql\&logoColor=white)" alt="PostgreSQL"/> \</p>

---

## 📌 About The Project

In our everyday lives, we come across a huge amount of information through articles, videos, documents, lectures, and personal experiences.

However, storing this information is easy; organizing it, managing it, and finding it when needed is the real challenge.

**Second Brain aims to solve this problem.**

It provides a centralized platform where users can store their knowledge and access it whenever required, instead of having important information scattered across multiple applications and documents.

The long-term vision is to transform this platform into an intelligent knowledge management system using AI and Retrieval-Augmented Generation (RAG).

## 🎯 Project Objectives

- Provide a centralized platform for managing personal knowledge.
- Allow users to create and manage their notes.
- Implement secure user authentication and authorization.
- Maintain structured and reliable data storage.
- Build a scalable backend architecture.
- Explore AI integration for intelligent information retrieval.

## ✨ Features

### Implemented

- 🔐 **User Authentication:** User registration and login functionality.
- 🔑 **JWT Authentication:** Token-based authentication for securing API endpoints.
- 🔒 **Password Security:** Secure password hashing instead of storing plain-text passwords.
- 📝 **Note Management:** Create and manage personal notes.
- 🛡️ **Protected Routes:** Restrict access to authenticated users.
- 🗄️ **Database Integration:** PostgreSQL integration using SQLAlchemy.
- 🔄 **Database Migrations:** Database schema management using Alembic.

### Planned Features

- 🤖 AI-powered knowledge assistant.
- 🔍 Semantic search across stored notes.
- 🧠 Retrieval-Augmented Generation (RAG).
- 🔗 Intelligent connections between related notes.
- 👥 Multi-user support with data isolation.
- 💻 React-based frontend.
- 📎 Support for storing and managing different types of resources.

## 🛠️ Tech Stack

| Technology                 | Purpose                               |
| -------------------------- | ------------------------------------- |
| Python 3.13                | Backend programming language          |
| FastAPI                    | REST API development                  |
| PostgreSQL                 | Relational database                   |
| SQLAlchemy                 | Database ORM                          |
| Alembic                    | Database migrations                   |
| Pydantic                   | Data validation and schemas           |
| JWT                        | Authentication                        |
| Passlib / Password Hashing | Password security                     |
| Psycopg 3                  | PostgreSQL database driver            |
| uv                         | Python package and project management |

## 🏗️ Architecture Overview

The application follows a modular backend architecture.

```text
              CLIENT
                |
                v
          FASTAPI APPLICATION
                |
       +--------+--------+
       |        |        |
       v        v        v
     Users    Auth     Notes
     Router   Router   Router
       |        |        |
       +--------+--------+
                |
                v
          CORE / SERVICES
                |
       +--------+--------+
       |                 |
       v                 v
  Authentication    Database
     Security        Session
                         |
                         v
                    SQLAlchemy
                         |
                         v
                     PostgreSQL
```

*The architecture will evolve as additional modules and AI capabilities are introduced.*

## 📂 Project Structure

The project uses a modular structure to separate application logic, database operations, authentication, and API endpoints.

```text
Second-Brain/
│
├── alembic/
│   ├── versions/
│   └── env.py
│
├── app/
│   ├── core/
│   │   ├── dependencies.py
│   │   └── security.py
│   │
│   ├── routers/
│   │   ├── auth.py
│   │   └── user.py
│   │
│   ├── schemas/
│   │   └── user.py
│   │
│   ├── utils/
│   │   └── security.py
│   │
│   └── main.py
│
├── pyproject.toml
├── uv.lock
└── README.md
```

*This is a simplified representation of the main application modules; additional files and modules are maintained in the repository.*

## ⚙️ Getting Started

Follow these instructions to set up the project locally.

### Prerequisites

Make sure you have installed:

- Python 3.13
- PostgreSQL
- Git
- uv

### 1. Clone the repository

```bash
git clone https://github.com/Kartik-clould/Second-Brain.git
```

### 2. Navigate to the project directory

```bash
cd Second-Brain
```

### 3. Create and activate a virtual environment

```bash
uv venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
uv sync
```

### 5. Configure environment variables

Create the required `.env` file at the location expected by the application configuration.

Configure your PostgreSQL database connection and authentication secrets according to the settings defined in `app/core/config.py`.

**Important:** Never upload actual database credentials or secret keys to GitHub.

### 6. Run database migrations

After configuring the database:

```bash
uv run alembic upgrade head
```

### 7. Start the development server

```bash
uv run uvicorn app.main:app --reload
```

The API should now be available at:

```text
http://127.0.0.1:8000
```

### 8. Explore API documentation

FastAPI provides interactive API documentation through Swagger UI.

Open:

```text
http://127.0.0.1:8000/docs
```

You can explore available endpoints, test requests, and authorize protected endpoints using your JWT access token.

## 🔐 Authentication Flow

Second Brain uses JWT-based authentication to secure its API endpoints.

The general authentication flow:

1. A user registers an account.
2. The application securely hashes the password.
3. The user logs in using their credentials.
4. The server validates the credentials.
5. A JWT access token is generated.
6. The client includes the token when accessing protected endpoints.
7. The server validates the token before allowing access.


## 🎓 Project Information

**Project Name:** Second Brain

**Project Type:** Full-Stack Software Development Project (Backend Development in Progress)

**Degree:** Bachelor of Computer Applications (BCA)

**Developer:** Kartik Pillaram

**Repository:** [Second Brain on GitHub](https://github.com/Kartik-clould/Second-Brain)

## 🤝 Contributing

This project is currently under active development.

Suggestions, feedback, and ideas for improving the application are welcome.

## 📜 License

A license has not been added yet. Licensing details will be updated in the future.

---

\<p align="center">
&#x20; \<b>Built with curiosity, consistency, and a passion for learning. 💙\</b>
&#x20; \<br/>
&#x20; \<i>Making knowledge easier to manage, one feature at a time.\</i>
\</p>
