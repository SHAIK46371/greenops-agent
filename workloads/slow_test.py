def find_totals(orders, customers):
    results = []
    for order in orders:
        for customer in customers:
            if customer["id"] == order["customer_id"]:
                results.append((customer["name"], order["amount"]))
    return results


def count_words(text):
    counts = {}
    for word in text.split():
        counts[word] = text.split().count(word)
    return counts
