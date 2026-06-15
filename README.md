📝 Todo API on Django REST Framework

https://img.shields.io/badge/Django-6.0-green
https://img.shields.io/badge/DRF-3.17-blue
https://img.shields.io/badge/SQLite-3-brightgreen
https://img.shields.io/badge/Python-3.13-yellow
📌 About the Project

This is a learning REST API for task management (Todo list), created while studying Django REST Framework. The project demonstrates the core features of DRF: CRUD operations, filtering, search, pagination, and sorting.

What I learned while working on this project:

    ✅ Creating Django models and migrations

    ✅ Configuring serializers to convert data to JSON

    ✅ Using ViewSet for automatic CRUD endpoint generation

    ✅ Adding filtering, search, and sorting capabilities

    ✅ Configuring pagination for large data lists

    ✅ Working with the DRF web interface for API testing

🚀 Quick Start
1. Clone the repository
bash

git clone https://github.com/your_username/todo-drf-api.git
cd todo-drf-api

2. Create and activate a virtual environment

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

4. Apply migrations and run the server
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
GET	/tasks/	Get list of all tasks
POST	/tasks/	Create a new task
GET	/tasks/{id}/	Get task by ID
PUT	/tasks/{id}/	Fully update a task
PATCH	/tasks/{id}/	Partially update a task
DELETE	/tasks/{id}/	Delete a task
GET	/tasks/stats/	Get task statistics
🔍 Filtering, Search & Sorting

All parameters can be combined together!
📌 Filtering by status
URL	Returns
/tasks/?complete=true	Only completed tasks
/tasks/?complete=false	Only incomplete tasks
🔎 Text search
URL	Returns
/tasks/?Search=buy	Tasks containing "buy" in title or description
📊 Sorting
URL	Returns
/tasks/?ordering=title	Sort by title (A → Z)
/tasks/?ordering=-create_at	Sort by date (newest first)
/tasks/?ordering=-complete	Completed tasks first
📄 Pagination (configurable via URL parameters)
URL	Returns
/tasks/	First page, 5 tasks
/tasks/?page=2	Second page
/tasks/?page_size=10	10 tasks per page
/tasks/?page=2&page_size=20	Second page, 20 tasks
🎯 Example combined queries
bash

# Incomplete tasks with the word "lesson", sorted by date
GET /tasks/?complete=false&Search=lesson&ordering=-create_at

# Second page, 10 tasks, only completed
GET /tasks/?complete=true&page=2&page_size=10

# Search + sorting + pagination
GET /tasks/?Search=important&ordering=title&page=1&page_size=5

📊 Statistics

The /tasks/stats/ endpoint returns task statistics:
json

{
    "total": 10,
    "complete": 4,
    "not_completed": 6
}

🛠️ Technologies

    Django 6.0 — Web framework

    Django REST Framework 3.17 — API creation

    SQLite — Database (can be replaced with PostgreSQL)

    Python 3.13 — Programming language

📁 Project Structure
text

todo-drf-api/
├── MyRestApp/                 # Main application
│   ├── migrations/            # Database migrations
│   ├── __init__.py
│   ├── admin.py               # Admin configuration
│   ├── models.py              # Task model
│   ├── serializers.py         # Task serializer
│   ├── views.py               # TaskViewSet with API logic
│   ├── pagination.py          # Pagination settings
│   └── urls.py                # App URLs
├── RestFrameworkProject/      # Project settings
│   ├── settings.py            # Django configuration
│   ├── urls.py                # Main URLs
│   └── wsgi.py
├── manage.py                  # Management script
├── requirements.txt           # Project dependencies
└── db.sqlite3                 # Database (auto-generated)

🧪 Example Requests
Create a task (POST /tasks/)

Request body:
json

{
    "title": "Learn Django REST Framework",
    "description": "Understand serializers and ViewSet",
    "complete": false
}

Response:
json

{
    "id": 1,
    "title": "Learn Django REST Framework",
    "description": "Understand serializers and ViewSet",
    "complete": false,
    "create_at": "2026-06-15T14:30:00Z"
}

Update a task (PUT /tasks/1/)
json

{
    "title": "Master DRF completely",
    "description": "Including filtering and pagination",
    "complete": true
}

Delete a task (DELETE /tasks/1/)
bash

DELETE /tasks/1/
# Response: 204 No Content

📦 requirements.txt
text

Django==6.0.6
djangorestframework==3.17.1

🎓 What I learned in this project
Topic	What I understood
Models	How to describe data structure, field types, relationships
Migrations	How Django tracks database changes
Serializers	How to convert Python objects to JSON and back
ViewSet	How to create 5 CRUD endpoints with one line of code
Filtering	How to add URL parameters for data filtering
Search	How to search text using icontains and Q objects
Sorting	How to change the order using order_by
Pagination	How to split large lists into pages
@action	How to add custom endpoints (like /stats/)
🔮 Future Improvements

    Add authentication (JWT or Session)

    Allow users to create their own tasks

    Add a "deadline" field with date filtering

    Write tests for the API

    Switch from SQLite to PostgreSQL

    Add documentation with drf-spectacular (Swagger)

📝 License

This project was created for educational purposes. Free to use for learning Django REST Framework.
🙏 Acknowledgments

Thanks to the Django REST Framework community for excellent documentation and to everyone helping beginners understand web development!
📞 Contact

GitHub • Telegram • Email
⭐ If this project was helpful

Give it a star ⭐ on GitHub — it will help others find this repository!
🔧 How to add this README to your repository

    Create a README.md file in your project root

    Copy the text above

    Replace your_username with your actual GitHub username

    Replace the contact information with yours (if you want)

    Save the file

    Run the following commands:

bash

git add README.md
git commit -m "Added project description"
git push origin main

Do you want to add anything else to the description? For example:

    Screenshots of the DRF interface

    Video demonstration of the API

    Star badge

    Link to a deployed project (on PythonAnywhere or Render)

Let me know, and I'll help you expand it! 🚀
