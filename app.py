from flask import *

app = Flask(__name__)

messages = []


@app.route("/", methods=["GET", "POST"])
def index():
    return render_template("index.html", messages=messages)


if __name__ == "main":
    app.run(debug=True)