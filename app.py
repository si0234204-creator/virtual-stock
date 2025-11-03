from flask import Flask, jsonify
import random

app = Flask(__name__)

# 전역 변수로 이전 가격 저장
prices = {
    "현대": 2,
    "엔비디아": 4,
    "삼성": 6
}

# 가격 범위와 변동 규칙
MIN_PRICE = 1
MAX_PRICE = 8
MAX_CHANGE = 4

@app.route("/prices")
def get_prices():
    global prices
    new_prices = prices.copy()

    # 최소 한 종목은 오르고, 최소 한 종목은 내려가야 함
    change_dirs = [-1, 1]  # -1: 내림, 1: 오름

    # 한 종목씩 랜덤 변동
    keys = list(prices.keys())
    up_key = random.choice(keys)
    down_key = random.choice([k for k in keys if k != up_key])

    # 오르는 종목
    change = random.randint(1, MAX_CHANGE)
    new_prices[up_key] = min(prices[up_key] + change, MAX_PRICE)

    # 내리는 종목
    change = random.randint(1, MAX_CHANGE)
    new_prices[down_key] = max(prices[down_key] - change, MIN_PRICE)

    # 남은 한 종목은 유지 또는 랜덤
    for k in keys:
        if k != up_key and k != down_key:
            if prices[k] <= MIN_PRICE:
                new_prices[k] = prices[k] + random.randint(0, MAX_CHANGE)
            elif prices[k] >= MAX_PRICE:
                new_prices[k] = prices[k] - random.randint(0, MAX_CHANGE)
            else:
                new_prices[k] = prices[k] + random.choice([-1, 0, 1]) * random.randint(0, MAX_CHANGE)

    # 이전 가격 비교용 정보 추가
    response = {
        "현대": {"price": new_prices["현대"], "prev": prices["현대"]},
        "엔비디아": {"price": new_prices["엔비디아"], "prev": prices["엔비디아"]},
        "삼성": {"price": new_prices["삼성"], "prev": prices["삼성"]},
    }

    prices = new_prices
    return jsonify(response)

if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
