from flask import Flask, render_template_string, request

app = Flask(__name__)

# HTML templates inline
SIGNUP_HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Signup Form</title>
</head>
<body>
    <h2>Signup Form</h2>
    <form action="/display" method="POST">
        <label>Name:</label><br>
        <input type="text" name="name" required><br><br>
        
        <label>Email:</label><br>
        <input type="email" name="email" required><br><br>
        
        <label>Password:</label><br>
        <input type="password" name="password" required><br><br>
        
        <input type="submit" value="Submit">
    </form>
</body>
</html>
"""

DISPLAY_HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Submitted Data</title>
</head>
<body>
    <h2>Signup Data Received</h2>
    <p><strong>Name:</strong> {{ name }}</p>
    <p><strong>Email:</strong> {{ email }}</p>
    <p><strong>Password:</strong> {{ password }}</p>

    <a href="/">Go Back</a>
</body>
</html>
"""

@app.route('/')
def signup():
    return render_template_string(SIGNUP_HTML)

@app.route('/display', methods=['POST'])
def display():
    # Get form data
    name = request.form.get('name')
    email = request.form.get('email')
    password = request.form.get('password')
    
    return render_template_string(DISPLAY_HTML, name=name, email=email, password=password)

if __name__ == '__main__':
    app.run(debug=True)

from flask import Flask, request, render_template_string

app = Flask(__name__)

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if username and password:
            return f"<h3>Welcome, {username}!</h3>"
        else:
            return "<h3 style='color:red;'>Error: Please fill in all fields.</h3>"
    
    return '''
    <form method="post">
        Username: <input type="text" name="username"><br><br>
        Password: <input type="password" name="password"><br><br>
        <input type="submit" value="Login">
    </form>
    '''

if __name__ == "__main__":
    app.run(debug=True)
@app.route("/feedback", methods=["GET", "POST"])
def feedback():
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        message = request.form.get("message")

        return f"""
        <h3>Feedback Received:</h3>
        <p><b>Name:</b> {name}</p>
        <p><b>Email:</b> {email}</p>
        <p><b>Message:</b> {message}</p>
        """

    return '''
    <form method="post">
        Name: <input type="text" name="name"><br><br>
        Email: <input type="email" name="email"><br><br>
        Message: <textarea name="message"></textarea><br><br>
        <input type="submit" value="Submit Feedback">
    </form>
    '''
@app.route("/feedback", methods=["GET", "POST"])
def feedback():
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        message = request.form.get("message")

        return f"""
        <h3>Feedback Received:</h3>
        <p><b>Name:</b> {name}</p>
        <p><b>Email:</b> {email}</p>
        <p><b>Message:</b> {message}</p>
        """

    return '''
    <form method="post">
        Name: <input type="text" name="name"><br><br>
        Email: <input type="email" name="email"><br><br>
        Message: <textarea name="message"></textarea><br><br>
        <input type="submit" value="Submit Feedback">
    </form>
    '''
