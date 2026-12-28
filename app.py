from flask import flask
app=flask(___name___)
@app.route('/')
def home():
return "Welcome to Cloud Computing"
if___name___=='___main___':
app.run(host='0.0.0.0',port=5000)
