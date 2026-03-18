from flask import Flask, request, render_template, flash, redirect, url_for
from datetime import datetime
from dotenv import load_dotenv
import os
import requests
load_dotenv()
BACKEND_URL = os.getenv('BACKEND_URL')
app = Flask(__name__)
app.secret_key = "secret123"
@app.route('/')
def home():
    return render_template('index.html')
@app.route('/submit', methods=['POST'])
def submit():
    try:
        data = dict(request.form)
        # 🔍 Basic validation
        if not data.get('name') or not data.get('email') or not data.get('password'):
            flash("Name and Email are required ❌")
            return redirect(url_for('home'))
        if '@' not in data.get('email'):
            flash("Invalid email format ❌")
            return redirect(url_for('home'))
        response = requests.post(BACKEND_URL + '/save', json=data, timeout=5 )
        # ❗ Check API response
        if response.status_code != 200:
            flash("Failed to save data ❌")
            return redirect(url_for('home'))

        # ✅ Success
        flash("Data submitted successfully ✅")
        return redirect(url_for('success'))
    except requests.exceptions.RequestException as e:
        print(e)
        flash("Server error. Please try again later ⚠️")
        return redirect(url_for('home'))

    except Exception as e:
        print(e)
        flash("Something went wrong ❌")
        return redirect(url_for('home'))
@app.route('/view')
def view():
    result = requests.get(BACKEND_URL + '/view')
    # ✅ Success
    flash("Data fetch successfully ✅")
    return render_template('view.html', list=result.json())
@app.route('/success')
def success():
    return render_template('success.html')
if __name__ == "__main__":
    app.run(debug=True)