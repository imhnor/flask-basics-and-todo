from flask import Flask, render_template   # Import Flask for web app, render_template for HTML pages

# Create a Flask application object
app = Flask(__name__)   


# ---------------- HOME ROUTE ----------------
@app.route("/")          # This route handles the homepage URL "/"
def home():              # Function that runs when the homepage is visited
    return "<h1>Hello, Flask!</h1>"   # Returns simple HTML text to the browser


# ---------------- DYNAMIC ROUTE EXAMPLE ----------------
@app.route("/welcome/<name>")        # Dynamic route with a variable <name>
def welcome(name):                   # The value from the URL will be passed into this function
    return "Welcome dear " + name    # Example: /welcome/John => "Welcome dear John"


# ---------------- RENDER HTML TEMPLATE (firstwebsite) ----------------
@app.route("/template/firstwebsite")      # Route for "/template/firstwebsite"
def firstwebsite():                       
    return render_template("firstwebsite.html")   # Renders the HTML file from the "templates" folder


# ---------------- RENDER HTML TEMPLATE (index) ----------------
@app.route("/template/index")        # Route for "/template/index"
def index():                         
    return render_template("index.html")   # Renders "index.html" from the "templates" folder


# ---------------- RUN FLASK APP ----------------
if __name__ == "__main__":     # Ensures this file runs only when executed directly
    app.run(debug=True)        # Starts the Flask development server with debug mode (auto reload + detailed errors)
