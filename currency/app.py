from flask import Flask, render_template, request
import requests

app = Flask(__name__)

API_KEY = "79c12bfab8cf521cae84d5c2"

currencies = [
    "USD",
    "INR",
    "EUR",
    "GBP",
    "JPY",
    "AUD",
    "CAD",
    "CNY"
]

@app.route('/', methods=['GET', 'POST'])
def home():

    result = None

    if request.method == 'POST':

        amount = float(request.form['amount'])

        from_currency = request.form['from_currency']

        to_currency = request.form['to_currency']

        url = f"https://v6.exchangerate-api.com/v6/{API_KEY}/latest/{from_currency}"

        response = requests.get(url)

        data = response.json()

        rate = data['conversion_rates'][to_currency]

        result = round(amount * rate, 2)

        return render_template(
            'index.html',
            result=result,
            amount=amount,
            from_currency=from_currency,
            to_currency=to_currency,
            currencies=currencies
        )

    return render_template(
        'index.html',
        currencies=currencies
    )


if __name__ == '__main__':
    app.run(debug=True)