"""One worked answer. Review the change before you read it."""


def summary(lines):
    total = largest = 0
    for line in lines:  # one pass, and nothing kept in memory
        price = line["price"] * line["quantity"]
        total += price
        largest = max(largest, price)
    return {"total": total, "largest": largest}
