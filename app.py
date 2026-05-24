from flask import Flask, render_template, request
from analysis import analyse_thought

app = Flask(__name__)

@app.route('/', methods=["GET","POST"])
def index():
    thought = ""
    result = None

    if request.method == "POST":
        thought = request.form.get("thought")
        result = analyse_thought(thought)

    return render_template("index.html", thought=thought, result=result)


if __name__ == "__main__":
    app.run(debug=True)
