from flask import Flask, request, render_template_string

app = Flask(__name__)

users = {}

# Home page
@app.route('/')
def home():
    return """
    <h2>Welcome</h2>
    <a href='/signup'>Signup</a><br>
    <a href='/login'>Login</a>
    """

# Signup
@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        if username in users:
            return "User already exists!"
        
        users[username] = password
        return "Signup successful! <a href='/login'>Login</a>"

    return """
    <h2>Signup</h2>
    <form method='post'>
        Username: <input name='username'><br>
        Password: <input name='password' type='password'><br>
        <input type='submit'>
    </form>
    """

# Login
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        if username in users and users[username] == password:
            return f"Welcome {username}!"
        else:
            return "Invalid credentials!"

    return """
    <h2>Login</h2>
    <form method='post'>
        Username: <input name='username'><br>
        Password: <input name='password' type='password'><br>
        <input type='submit'>
    </form>
    """

if __name__ == '__main__':
    app.run(debug=True)