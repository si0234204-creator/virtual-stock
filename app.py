from flask import Flask, jsonify, render_template
import threading, time, random

app = Flask(__name__)

prices = {'hyundai': 2, 'nvidia': 4, 'samsung': 6}
price_changes = {'hyundai': 0, 'nvidia': 0, 'samsung': 0}
lock = threading.Lock()

def change_prices():
    with lock:
        for stock in prices:
            delta = random.choice([-1,1])
            new_price = prices[stock] + delta
            new_price = max(1, min(8, new_price))
            price_changes[stock] = new_price - prices[stock]
            prices[stock] = new_price

def update_prices():
    while True:
        time.sleep(90)
        change_prices()

threading.Thread(target=update_prices, daemon=True).start()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/prices')
def get_prices():
    with lock:
        data = {k:{'price':v,'change':price_changes[k]} for k,v in prices.items()}
    return jsonify(data)

if __name__ == '__main__':
    app.run(debug=True)
