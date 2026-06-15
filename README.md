# 📝 Todo API on Django REST Framework

![Django](https://img.shields.io/badge/Django-6.0-green)
![DRF](https://img.shields.io/badge/DRF-3.17-blue)
![Python](https://img.shields.io/badge/Python-3.13-yellow)

## 📌 About the Project

A learning REST API for task management (Todo list) built to study **Django REST Framework**.

### Features:
- ✅ Full CRUD operations
- ✅ Filter by completion status
- ✅ Search by title and description
- ✅ Sort by any field
- ✅ Pagination (page-by-page splitting)
- ✅ Statistics endpoint

---

## 🚀 Quick Start

### 1. Clone the repository
```bash
git clone https://github.com/nate456643634/Rest-Framework-Project.git
cd Rest-Framework-Project

2. Create a virtual environment

Windows:
bash

python -m venv venv
venv\Scripts\activate

Mac/Linux:
bash

python3 -m venv venv
source venv/bin/activate

3. Install dependencies
bash

pip install -r requirements.txt

4. Run migrations and start the server
bash

python manage.py migrate
python manage.py runserver

5. Open in your browser
text

http://127.0.0.1:8000/tasks/

📋 Data Model
python

class Task(models.Model):
    title = models.CharField(max_length=235)      # task title
    description = models.TextField(blank=True)    # task description
    complete = models.BooleanField(default=False) # completion status
    create_at = models.DateTimeField(auto_now_add=True) # creation date

🔗 API Endpoints
Method	URL	Description
GET	/tasks/	List all tasks
POST	/tasks/	Create a new task
GET	/tasks/{id}/	Get task by ID
PUT	/tasks/{id}/	Fully update a task
PATCH	/tasks/{id}/	Partially update a task
DELETE	/tasks/{id}/	Delete a task
GET	/tasks/stats/	Get statistics
🔍 Filtering, Search & Sorting
Filter by status
URL	Result
/tasks/?complete=true	Only completed tasks
/tasks/?complete=false	Only incomplete tasks
Search
URL	Result
/tasks/?Search=buy	Tasks containing "buy" in title or description
Sorting
URL	Result
/tasks/?ordering=title	Sort by title (A → Z)
/tasks/?ordering=-create_at	Newest first
/tasks/?ordering=-complete	Completed tasks first
Pagination
URL	Result
/tasks/	Page 1, 5 tasks per page
/tasks/?page=2	Page 2
/tasks/?page_size=10	10 tasks per page
/tasks/?page=2&page_size=20	Page 2, 20 tasks per page
Combined queries
bash

# Incomplete tasks containing "lesson", sorted newest first
GET /tasks/?complete=false&Search=lesson&ordering=-create_at

# Second page, 10 tasks, only completed
GET /tasks/?complete=true&page=2&page_size=10

📊 Statistics

Request: GET /tasks/stats/

Response:
json

{
    "total": 10,
    "complete": 4,
    "not_completed": 6
}

🛠️ Technologies

    Django 6.0 — Web framework

    Django REST Framework 3.17 — API development

    SQLite — Database

    Python 3.13 — Programming language

📁 Project Structure
text

Rest-Framework-Project/
├── MyRestApp/                 # Main application
│   ├── migrations/            # Database migrations
│   ├── models.py              # Task model
│   ├── serializers.py         # Serializer
│   ├── views.py               # API logic
│   └── pagination.py          # Pagination settings
├── RestFrameworkProject/      # Django settings
│   ├── settings.py
│   └── urls.py
├── manage.py
├── requirements.txt
└── README.md

🎓 What I Learned
Topic	What I understood
Models	How to describe data structure
Migrations	How Django tracks database changes
Serializers	How to convert Python objects to JSON
ViewSet	5 CRUD endpoints with one line of code
Filtering	URL parameters like ?complete=true
Search	icontains and Q objects
Sorting	order_by with - for descending
Pagination	Splitting large lists into pages
@action	Creating custom endpoints like /stats/
📄 License

Educational project. Free to use for learning Django REST Framework.
👨‍💻 Author

Learning project for studying Django REST Framework

GitHub: nate456643634
⭐ If this project helped you

Give it a star ⭐ on GitHub!
