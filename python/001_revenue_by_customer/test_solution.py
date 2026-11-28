from solution import revenue_by_customer


def test_empty_list_returns_empty_dict():
    assert revenue_by_customer([]) == {}


def test_single_completed_order():
    orders = [
        {"order_id": 1, "customer": "Alice", "amount": 100.0, "status": "completed"}
    ]
    assert revenue_by_customer(orders) == {"Alice": 100.0}


def test_single_pending_order():
    orders = [
        {"order_id": 1, "customer": "Alice", "amount": 100.0, "status": "pending"}
    ]
    assert revenue_by_customer(orders) == {"Alice": 0.0}


def test_multiple_orders_same_customer():
    orders = [
        {"order_id": 1, "customer": "Alice", "amount": 100.0, "status": "completed"},
        {"order_id": 2, "customer": "Alice", "amount": 50.0, "status": "completed"},
        {"order_id": 3, "customer": "Alice", "amount": 25.0, "status": "pending"},
    ]
    assert revenue_by_customer(orders) == {"Alice": 150.0}


def test_multiple_customers():
    orders = [
        {"order_id": 1, "customer": "Alice", "amount": 100.0, "status": "completed"},
        {"order_id": 2, "customer": "Bob", "amount": 200.0, "status": "completed"},
        {"order_id": 3, "customer": "Alice", "amount": 50.0, "status": "pending"},
        {"order_id": 4, "customer": "Bob", "amount": 75.0, "status": "completed"},
        {"order_id": 5, "customer": "Charlie", "amount": 150.0, "status": "pending"},
    ]
    assert revenue_by_customer(orders) == {"Alice": 100.0, "Bob": 275.0, "Charlie": 0.0}


def test_no_completed_orders():
    orders = [
        {"order_id": 1, "customer": "Alice", "amount": 100.0, "status": "pending"},
        {"order_id": 2, "customer": "Bob", "amount": 200.0, "status": "pending"},
        {"order_id": 3, "customer": "Charlie", "amount": 150.0, "status": "pending"},
    ]
    assert revenue_by_customer(orders) == {"Alice": 0.0, "Bob": 0.0, "Charlie": 0.0}
