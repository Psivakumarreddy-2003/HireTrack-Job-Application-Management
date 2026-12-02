## API Documentation Screenshot

![HireTrack Swagger API Overview](screenshots/hiretrack_api_overview.png)
# HireTrack – Job Application Management System

## Project Overview
HireTrack is a Django REST Framework-based Job Application Management System designed to simplify recruitment activities. It allows candidates to search and apply for jobs, while recruiters can post jobs, manage applications, shortlist candidates, and schedule interviews.

## Features

### Candidate Module
- Candidate registration and login
- View and search available jobs
- Apply for jobs with resume upload
- Track application status
- View interview schedules
- Candidate dashboard

### Recruiter Module
- Recruiter registration and login
- Create, update, view, and delete job postings
- View applications received for jobs
- Update candidate application status
- Shortlist candidates
- Schedule and manage interviews
- Recruiter dashboard and job statistics

### Additional Features
- JWT authentication
- Role-based permissions
- Resume upload
- Application status history
- Interview scheduling and cancellation
- REST API documentation using Swagger
- Dashboard and reporting APIs

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web framework |
| Django REST Framework | REST API development |
| SQLite | Database |
| JWT | Authentication |
| Swagger / OpenAPI | API documentation |
| Git & GitHub | Version control |

## Project Structure

```text
HireTrack_Complete_Project/
│
├── .gitignore
│
└── hiretrack_project/
    ├── accounts/
    ├── jobs/
    ├── applications/
    ├── interviews/
    ├── reports/
    ├── hiretrack/
    ├── manage.py
    ├── requirements.txt
    └── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Psivakumarreddy-2003/HireTrack-Job-Application-Management.git
```

### 2. Open the project folder

```bash
cd HireTrack-Job-Application-Management/hiretrack_project
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Apply database migrations

```bash
python manage.py migrate
```

### 7. Start the development server

```bash
python manage.py runserver
```

## API Documentation

After starting the server, access:

- **Swagger API Documentation:** http://127.0.0.1:8000/api/docs/
- **Django Admin:**
