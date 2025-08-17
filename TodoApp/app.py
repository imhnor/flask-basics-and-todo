from flask import Flask, render_template, request,redirect
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime 

app = Flask(__name__)  
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///todo.db'  # Configure SQLite database
db = SQLAlchemy(app)


# ---------------- MODEL ----------------
class Todo(db.Model):  
    sno = db.Column(db.Integer, primary_key=True)  
    title = db.Column(db.String(100), nullable=False)  
    description = db.Column(db.String(200), nullable=True)  
    date_created = db.Column(db.DateTime, default=db.func.current_timestamp())  

    def __repr__(self):
        return f"{self.sno} - {self.title}"
    

# ---------------- INDEX ROUTE ----------------
@app.route("/", methods=["GET", "POST"])
def index():      
    if request.method == "POST":
        # Get form data
        title = request.form["title"]
        description = request.form["description"]

        # Create and add new todo
        todo = Todo(title=title, description=description)  
        db.session.add(todo)
        db.session.commit()

    # Always fetch todos (for both GET and POST)
    todos = Todo.query.all()
    return render_template("index.html", todos=todos)

# ---------------- UPDATE ROUTE ----------------
@app.route('/update/<int:sno>', methods=['GET', 'POST'])
def update(sno):
    if request.method=='POST':
        title = request.form["title"]
        description = request.form["description"]
        # Find the todo by sno
        todo = Todo.query.filter_by(sno=sno).first()
        todo.title = title
        todo.description = description
        # Update the todo and commit changes

        db.session.add(todo)
        db.session.commit()
        return redirect("/")
        
    todo = Todo.query.filter_by(sno=sno).first()
    return render_template('update.html', todo=todo)


# ---------------- DELETE ROUTE ----------------
@app.route("/delete/<int:sno>")
def delete(sno):
    # Find the todo by sno and delete it
    todo = Todo.query.filter_by(sno=sno).first()
    db.session.delete(todo)
    db.session.commit()
    return redirect("/") 


# ---------------- RUN FLASK APP ----------------
if __name__ == "__main__":     
    app.run(debug=True)
