
#  Flask Basics and Todo App

This is a beginner-friendly **Flask Todo App** that demonstrates the basics of Flask:  
✅ Routing  
✅ Templates (Jinja2)  
✅ Database (SQLite with SQLAlchemy)  
✅ CRUD operations (Create, Read, Update, Delete)  

It’s a perfect starting point for learning **Flask development**.

## Features
- Add new todo tasks  
- Update existing todos  
- Delete todos  
- Display all todos in a table format  
- Clean UI using Bootstrap  

## Tech Stack
- **Python 3**  
- **Flask** (backend framework)  
- **Flask-SQLAlchemy** (database ORM)  
- **SQLite** (lightweight database)  
- **Bootstrap 5** (frontend styling)  


## Project Structure
```

Flask-Todo/
│── static/              # CSS, JS, images
│── templates/           # HTML templates
│   │── base.html
│   │── index.html
│── app.py               # Main Flask app
│── README.md            # Documentation
│── instance/            # SQLite database (auto-created)

````


##  Setup Instructions

###  Clone the repository
```bash
git clone https://github.com/imhnor/flask-basics-and-todo.git
cd flask-basics-and-todo
````

###  Create a Virtual Environment (venv)

Virtual environments keep project dependencies isolated.

```bash
# Create venv
python -m venv venv

# Activate venv
venv\Scripts\activate       # Windows
source venv/bin/activate    # Linux / Mac
```

👉 After activation, you will see `(venv)` at the beginning of your terminal.

### Create the Database

Run Python shell inside your project directory:

```bash
python
```

Then type:
```bash
>>> from app import db, app
>>> app.app_context().push()
>>> db.create_all()
```

This will create todo.db file (SQLite database).

###  Run the Flask App

```bash
python app.py
```

App will start on:

```
http://127.0.0.1:5000/
```


## Database (SQLite)

This project uses **SQLite** by default.
Flask-SQLAlchemy automatically creates `todo.db` inside the project folder.

###  Viewing the SQLite Database

You can view/edit the database using:

* **DB Browser for SQLite** (Windows/Mac/Linux GUI tool)
  👉 [Download here](https://sqlitebrowser.org/dl/)



##  Learn Flask Basics from this Project

This project covers:

* Setting up Flask project
* Creating routes (`@app.route`)
* Using templates (`render_template`)
* Using Bootstrap for UI
* Database models with SQLAlchemy
* CRUD operations (Add, Update, Delete)

