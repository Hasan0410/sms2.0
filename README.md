# School Management System
**Django + PostgreSQL + HTML/CSS/JavaScript**  
By Muhammad Danish — Python AI Engineer

---

## Quick Setup (Step-by-Step)

### 1. Create & Activate Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Create PostgreSQL Database
Open PostgreSQL terminal (`psql`) and run:
```sql
CREATE DATABASE school_db;
CREATE USER school_user WITH PASSWORD '123456';
GRANT ALL PRIVILEGES ON DATABASE school_db TO school_user;
```

### 4. Configure Environment
Edit `.env` file with your actual settings:
```
SECRET_KEY=your-secret-key-here-change-this-in-production
DEBUG=True
DB_ENGINE=postgresql
DB_NAME=school_db
DB_USER=school_user
DB_PASSWORD=123456
DB_HOST=localhost
DB_PORT=5432
```

If you want to run locally with SQLite instead of PostgreSQL, set `DB_ENGINE=sqlite` and optionally update `DB_NAME=db.sqlite3`.

### 5. Run Migrations
```bash
python manage.py makemigrations school
python manage.py migrate
```

### 6. Create Superuser (for Admin panel)
```bash
python manage.py createsuperuser
```

### 7. Run the Server
```bash
python manage.py runserver
```

### 8. Open in Browser
- **Main Site:** http://127.0.0.1:8000/
- **Admin Panel:** http://127.0.0.1:8000/admin/

---

## Project Structure
```
school_project/
├── manage.py
├── requirements.txt
├── .env                    ← Your DB & secret config
├── school_project/         ← Django settings
│   ├── settings.py
│   └── urls.py
├── school/                 ← Main app
│   ├── models.py           ← Student, Teacher, Course, Enrollment, Grade
│   ├── views.py            ← All views (CBV + FBV)
│   ├── forms.py            ← ModelForms with validation
│   ├── urls.py             ← App URL routes
│   └── admin.py            ← Admin customization
├── templates/              ← All HTML pages
│   ├── base.html
│   ├── dashboard.html
│   ├── students/
│   ├── teachers/
│   ├── courses/
│   ├── enrollments/
│   └── grades/
└── static/
    ├── css/style.css
    └── js/main.js
```

## Features
- ✅ Student CRUD (Add/Edit/Delete/View)
- ✅ Teacher CRUD
- ✅ Course management with teacher assignment
- ✅ Student enrollment (ManyToMany with through table)
- ✅ Grade recording (auto A/B/C/D/F from marks)
- ✅ Dashboard with stats and Chart.js charts
- ✅ Grade report with doughnut chart
- ✅ Search + pagination
- ✅ Django Admin panel (customized)
- ✅ Responsive design
- ✅ Flash messages

## Key Django Concepts Used
| Concept | Where |
|---|---|
| Models + ORM | `school/models.py` |
| Migrations | `python manage.py makemigrations` |
| ForeignKey | `Course → Teacher` |
| ManyToMany (through) | `Course ↔ Student via Enrollment` |
| OneToOneField | `Grade → Enrollment` |
| Class-Based Views | `StudentListView`, `StudentDetailView` etc. |
| Function-Based Views | `dashboard()`, `grade_report()` |
| ModelForms | `school/forms.py` |
| Template Inheritance | `base.html` → all pages |
| URL Namespaces | `app_name = 'school'` |
| Aggregation | `Avg`, `Count`, `Max`, `Min` |
| select_related | `Grade.objects.select_related(...)` |
| Transactions | Available via `transaction.atomic()` |
| Admin Customization | `school/admin.py` |
