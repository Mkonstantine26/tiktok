from flask import Flask, render_template, request

app = Flask(__name__)
answers = []

@app.route("/", methods=["GET", "POST"])
def index():
    message = ""
    if request.method == "POST":
        name = request.form.get("name")
        answer = request.form.get("answer")
        answers.append({"name": name, "answer": answer})
        message = "პასუხი მიღებულია!"
    return render_template("index.html", message=message)

@app.route("/answers")
def show_answers():
    return {"answers": answers}

if __name__ == "__main__":
    app.run(debug=True)
