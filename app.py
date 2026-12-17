from flask import Flask

app = Flask(__name__)

@app.route("/")
def index():
    return "<h1>Xin chao Python Flask - De 02</h1>"