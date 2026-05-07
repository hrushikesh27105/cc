from flask import Flask, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])

def calculator():

    result = ""

    if request.method == 'POST':

        num1 = float(request.form['num1'])

        num2 = float(request.form['num2'])

        operation = request.form['operation']

        if operation == '+':
            result = num1 + num2

        elif operation == '-':
            result = num1 - num2

        elif operation == '*':
            result = num1 * num2

        elif operation == '/':
            result = num1 / num2

    return f'''

    <!DOCTYPE html>

    <html>

    <head>

        <title>Calculator</title>

        <style>

            body{{
                font-family:Arial;
                background:#f2f2f2;
                text-align:center;
                margin-top:100px;
            }}

            .box{{
                background:white;
                width:300px;
                margin:auto;
                padding:30px;
                border-radius:10px;
                box-shadow:0px 0px 10px gray;
            }}

            input,select,button{{
                margin:10px;
                padding:10px;
                width:80%;
            }}

        </style>

    </head>

    <body>

        <div class="box">

            <h2>Simple Calculator</h2>

            <form method="POST">

                <input type="number"
                       step="any"
                       name="num1"
                       placeholder="Enter Number 1"
                       required>

                <input type="number"
                       step="any"
                       name="num2"
                       placeholder="Enter Number 2"
                       required>

                <select name="operation">

                    <option value="+">Addition</option>

                    <option value="-">Subtraction</option>

                    <option value="*">Multiplication</option>

                    <option value="/">Division</option>

                </select>

                <button type="submit">
                    Calculate
                </button>

            </form>

            <h3>Result : {result}</h3>

        </div>

    </body>

    </html>
    '''

if __name__ == '__main__':

    app.run(debug=True)