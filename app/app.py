app.py

from flask import Flask

app = Flask(_name_)

@app.route("/")
def home():
    return "Hello! Your CI/CD pipeline works perfectly 🎉"

if _name_ == "_main_":
    app.run()