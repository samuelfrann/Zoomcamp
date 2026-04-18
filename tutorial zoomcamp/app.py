from flask import Flask

app = Flask(__name__)

@app.route('/')
def welcome():
    return 'Welcome to the Flask app. It will definetely be amazing'

@app.route('/i')
def index():
    return 'Welcome to the index page'

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=8000)