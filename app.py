
from flask import Flask, render_template

app = Flask(__name__)


@app.route('/')
def home():
    return render_template('home.html')


@app.route('/doctors')
def doctors():
    return render_template('doctors.html')


@app.route('/specialties')
def specialties():
    return render_template('specialties.html')


@app.route('/contact')
def contact():
    return render_template('contact.html')


if __name__ == '__main__':
    app.run(debug=True)
