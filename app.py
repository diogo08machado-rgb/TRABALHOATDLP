from flask import Flask
from database import init_db

app = Flask(__name__)

init_db()

@app.route('/')
def index():
    return '<h1>Welcome</h1><p>Your Flask app is running!</p>'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
