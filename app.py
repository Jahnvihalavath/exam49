from flask import Flask,request,render_template
app=Flask(__name__)
@app.route('/')
def index():
    return render_template('form.html')
@app.route('/submit',methods=['POST'])
def submit():
    username=request.form['username']
    password=request.form['password']
    return render_template('greeting.html',username=username,password=password)
