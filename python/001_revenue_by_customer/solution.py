def revenue_by_customer(orders):
    """Return total revenue per customer
    takes orders: a list of dicts with keys: order_id, customer, amount, and status and their values;
    returns revenues: a dict with customer names as keys and total revenue as values;
    if a customer has no completed orders, their revenue is 0.0;
    if the input is an empty list returns an empty dict.
    """
    revenues = {}
    for order in orders:
        customer = order["customer"]
        revenues.setdefault(customer, 0.0)
        if order["status"] == "completed":
            amount = order["amount"]
            revenues[customer] += amount
    return revenues
