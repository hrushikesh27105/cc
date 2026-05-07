from flask import Flask, render_template, request

app = Flask(__name__)

questions = [
    {
        "question": "Which language is used for Web Applications?",
        "options": ["Python", "HTML", "C++", "Java"],
        "answer": "HTML"
    },
    {
        "question": "What does CPU stand for?",
        "options": [
            "Central Processing Unit",
            "Computer Personal Unit",
            "Central Program Utility",
            "Control Program Unit"
        ],
        "answer": "Central Processing Unit"
    },
    {
        "question": "Which platform is a PaaS cloud service?",
        "options": ["Render", "RAM", "CPU", "Keyboard"],
        "answer": "Render"
    },
    {
        "question": "Which company developed Python?",
        "options": [
            "Microsoft",
            "Google",
            "Guido van Rossum",
            "Apple"
        ],
        "answer": "Guido van Rossum"
    },
    {
        "question": "Which HTML tag is used for hyperlinks?",
        "options": ["<a>", "<p>", "<h1>", "<img>"],
        "answer": "<a>"
    }
]

@app.route('/', methods=['GET', 'POST'])
def quiz():

    if request.method == 'POST':

        score = 0

        for q in questions:

            selected_answer = request.form.get(q['question'])

            if selected_answer == q['answer']:
                score += 1

        return render_template(
            'result.html',
            score=score,
            total=len(questions)
        )

    return render_template(
        'index.html',
        questions=questions
    )


if __name__ == '__main__':
    app.run(debug=True)