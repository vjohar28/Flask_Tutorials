from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello():
		return "Hello, World!"

@app.route('/about')
def about():
		return "This is a simple Flask application."

@app.route('/contact')
def contact():
		return "Contact us at	074388978777."

@app.route('/users')
def users():
		return "Welcome to the users page."

@app.route('/users/<username>')
def user_profile(username):
		return f"Profile for user: {username}"

@app.route('/student/<name>/<course>')
def student_info(name, course):
		return f"Student Name: {name}, Course: {course}"


@app.route('/user/<int:id>')
def user_id(id):
		return f"Hello User ID: {id}"

if __name__ == '__main__':
		app.run(debug=True)