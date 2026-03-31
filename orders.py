from client import send_request

# 📌 Place Order Function
def place_order(symbol, side, order_type, qty, price=None):
    params = {
        "symbol": symbol,
        "side": side,
        "type": order_type,
        "quantity": qty
    }

    # If LIMIT order, add price
    if order_type == "LIMIT":
        params["price"] = price
        params["timeInForce"] = "GTC"

    return send_request("POST", "/fapi/v1/order", params)


# 💰 Get Balance Function
def get_balance():
    return send_request("GET", "/fapi/v1/time")