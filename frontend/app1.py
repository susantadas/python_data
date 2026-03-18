from flask import Flask, request, render_template
from datetime import datetime
#DB_LINK='mongodb+srv://kumareshsasmalbluehorse:TBXen9no2ukt00E7@cluster0.5se6hnk.mongodb.net/susanta'
app = Flask(__name__)

@app.route('/')
def home():
    day_of_week = datetime.today().strftime('%A')
    return render_template('index.html',dayOfWeek=day_of_week)
@app.route('/second')
def second():
    return "Hello, Rolex!"
@app.route('/api/<name>')
def name(name):
    nameLength = len(name)
    if(nameLength > 5):
        return "It is very good name: "+name+"!"
    else:
        return "It is a common name: "+name+"!"
@app.route('/add/<a>/<b>')
def add(a,b):
    total = int(a) + int(b)
    result = {
        "result": total
    }
    return result
@app.route('/api')
def api():
    name = request.values.get('name')
    age = request.values.get('age')
    result = {
        "name": name,
        "age":age
    }
    return result
@app.route('/savedata', methods=['POST'])
def savedata():
    name = request.form.get('name')
    email = request.form.get('email')
    password = request.form.get('password')
    return name+" : "+email+" : "+password
if __name__ == "__main__":
    app.run(debug=True)