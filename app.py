from flask import Flask, render_template, jsonify
import json
import datetime

app = Flask(__name__)

def load_content():
    with open('content.json', 'r') as file:
        return json.load(file)

@app.route('/')
def index():
    content = load_content()  
    current_year = datetime.datetime.now().year
    return render_template('index.html', content=content['home'], current_year=current_year)

@app.route('/about')
def about():
    content = load_content()
    current_year = datetime.datetime.now().year
    return render_template('about.html', content=content['about'], current_year=current_year)

@app.route('/contact')
def contact():
    content = load_content()
    current_year = datetime.datetime.now().year
    return render_template('contact.html', content=content['contact'], current_year=current_year)

if __name__ == '__main__':
    app.run(debug=True)
