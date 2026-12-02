# HireTrack – Job Application Management API

A Django REST Framework backend implementing the six modules in the supplied assignment: user management, job management, applications, recruitment workflow, interview scheduling, and dashboards/reports.

## 1. Requirements
- Python 3.10+
- pip

## 2. Setup (Windows PowerShell)
```powershell
cd hiretrack_project
py -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
py manage.py makemigrations accounts jobs applications interviews
py manage.py migrate
py manage.py createsuperuser
py manage.py runserver
```
For macOS/Linux use `python3 -m venv venv`, `source venv/bin/activate`, and `python manage.py ...`.

Open:
- API root endpoints: `http://127.0.0.1:8000/api/`
- Swagger API documentation: `http://127.0.0.1:8000/api/docs/`
- Django admin: `http://127.0.0.1:8000/admin/`

**Important:** Run `makemigrations` only after installing requirements and before starting the server. The custom user model is configured from the beginning; do not switch user models after creating migrations.

## 3. Main API endpoints

### Authentication
| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/api/accounts/register/candidate/` | Candidate registration |
| POST | `/api/accounts/register/recruiter/` | Recruiter registration |
| POST | `/api/accounts/token/` | Obtain JWT access and refresh tokens |
| POST | `/api/accounts/token/refresh/` | Refresh access token |
| GET/PATCH | `/api/accounts/profile/` | View/update own profile |

Login body: `{"username":"candidate1","password":"StrongPass123"}`

### Jobs
| Method | Endpoint | Purpose |
|---|---|---|
| GET/POST | `/api/jobs/` | List active jobs / recruiter creates job |
| GET/PUT/PATCH/DELETE | `/api/jobs/{id}/` | Job details and owner management |
| GET | `/api/jobs/?search=python` | Search |
| GET | `/api/jobs/?location=Hyderabad` | Filter by location |
| GET | `/api/jobs/?job_type=Full-time` | Filter by job type |

Job creation JSON:
```json
{
  "title": "Python Developer",
  "description": "Build backend APIs",
  "requirements": "Python, Django, REST",
  "location": "Hyderabad",
  "salary": "450000.00",
  "job_type": "Full-time",
  "deadline": "2027-01-31",
  "is_active": true
}
```

### Applications and recruitment
| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/api/applications/` | Candidate applies (multipart/form-data) |
| GET | `/api/applications/my-applications/` | Candidate's applications |
| GET | `/api/applications/{id}/` | Own application / recruiter's job application |
| POST | `/api/applications/{id}/withdraw/` | Withdraw eligible application |
| GET | `/api/jobs/{id}/applications/` | Recruiter's applications for own job |
| PATCH | `/api/applications/{id}/status/` | Recruiter updates workflow status |
| GET | `/api/applications/{id}/history/` | Application status history |

Application upload: send `job` (job ID), `resume` (PDF file), and optional `cover_letter` as `multipart/form-data`. PDF files up to 5 MB are accepted.

Status update JSON:
```json
{"status":"Shortlisted","note":"Strong Python fundamentals"}
```
Allowed transitions are validated: Applied → Under Review/Rejected; Under Review → Shortlisted/Rejected; Shortlisted → Interview Scheduled/Rejected; Interview Scheduled → Selected/Rejected. Withdraw is available to the candidate from Applied or Under Review.

### Interviews
| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/api/interviews/` | Recruiter schedules interview |
| GET | `/api/interviews/{id}/` | Authorized interview details |
| GET | `/api/interviews/my-interviews/` | Current user's interviews |
| PATCH | `/api/interviews/{id}/reschedule/` | Reschedule |
| POST | `/api/interviews/{id}/cancel/` | Cancel |
| PATCH | `/api/interviews/{id}/feedback/` | Recruiter feedback |

Interview JSON example:
```json
{
  "application": 1,
  "scheduled_at": "2027-01-15T10:30:00+05:30",
  "interview_type": "Online",
  "meeting_link": "https://meet.example.com/room"
}
```
For Offline interviews, provide `location` instead of `meeting_link`.

### Reports
| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/reports/recruiter-dashboard/` | Recruiter counts |
| GET | `/api/reports/candidate-dashboard/` | Candidate counts and upcoming interviews |
| GET | `/api/reports/job-statistics/` | Job-wise application counts |

## 4. Authentication in Postman
1. Register a candidate or recruiter.
2. POST username/password to `/api/accounts/token/`.
3. Copy `access` from the response.
4. For protected APIs set Authorization type to **Bearer Token** and paste the access token.
5. Use `multipart/form-data` for resume uploads.

## 5. Important implementation notes
- SQLite is configured for easy local setup. You can change `DATABASES` for PostgreSQL/MySQL later.
- Passwords are hashed by Django's `create_user()`.
- Candidate/recruiter access is role checked.
- Duplicate applications are prevented in serializer validation and with a database `UniqueConstraint`.
- A job with existing applications is deactivated instead of physically deleted.
- This is a learning project starter. Before production, configure environment-based secrets, HTTPS, strict allowed hosts, file-content validation, rate limiting, email verification, and automated tests.

## 6. Suggested end-to-end demo
1. Register recruiter and obtain JWT.
2. Create a job.
3. Register candidate and obtain JWT.
4. List jobs and apply with a PDF resume.
5. Recruiter views applications and updates status to `Under Review`, then `Shortlisted`.
6. Recruiter schedules interview.
7. Candidate views interview.
8. Recruiter submits feedback and updates application to `Selected` or `Rejected`.
9. Check recruiter/candidate dashboards.
