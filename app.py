from flask import Flask, render_template, request, session, redirect, url_for

app = Flask(__name__)
app.secret_key = "S@p2007"

questions = questions = [
    {"question": "What does HTML stand for?", "options": ["Hyper Text Markup Language", "High Text Machine Language", "Hyper Transfer Machine Language", "Hyper Tool Markup Language"], "answer": 0},
    {"question": "Which HTML tag is used to create a hyperlink?", "options": ["<link>", "<a>", "<href>", "<url>"], "answer": 1},
    {"question": "Which CSS property is used to change text color?", "options": ["background-color", "text-color", "color", "font-color"], "answer": 2},
    {"question": "Which JavaScript keyword is used to declare a variable?", "options": ["var", "int", "string", "define"], "answer": 0},
    {"question": "Which HTML tag is used to insert an image?", "options": ["<image>", "<src>", "<pics>", "<img>"], "answer": 3},
    {"question": "Which CSS property is used to make text bold?", "options": ["font-style", "text-weight", "font-weight", "bold"], "answer": 2},
    {"question": "Which symbol is used for comments in JavaScript?", "options": ["<!-- -->", "//", "**", "##"], "answer": 1},
    {"question": "Which HTML tag is used for the largest heading?", "options": ["<h6>", "<heading>", "<h1>", "<head>"], "answer": 2},
    {"question": "Which JavaScript function displays a popup message?", "options": ["message()", "popup()", "alert()", "display()"], "answer": 2},
    {"question": "Which HTML element is used to create a table row?", "options": ["<td>", "<table>", "<th>", "<tr>"], "answer": 3},
]
   
@app.route("/")
def home():
    session["score"] = 0
    session["current"] = 0
    return render_template("index.html")

@app.route("/quiz", methods=["GET", "POST"])
def quiz():
    current = session.get("current", 0)

    if request.method == "POST":
        selected = int(request.form.get("answer"))
        if selected == questions[current]["answer"]:
            session["score"] += 1
        session["current"] += 1
        current += 1

    if current >= len(questions):
        return redirect(url_for("result"))

    return render_template("quiz.html",
        question=questions[current],
        num=current + 1,
        total=len(questions)
    )

@app.route("/result")
def result():
    return render_template("result.html",
        score=session.get("score", 0),
        total=len(questions)
    )

if __name__ == "__main__":
    app.run(debug=True)