def summary(lines):
    prices = (line["price"] * line["quantity"] for line in lines)
    return {"total": sum(prices), "largest": max(prices, default=0)}
