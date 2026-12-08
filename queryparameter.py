from flask import Flask, request

app = Flask(__name__)

@app.route('/')
def home():
		return f"Welcome to my home page"


if __name__ == '__main__':
		app.run(debug=True)