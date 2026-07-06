"""
Session 1 Mini-Project: SOLUTION
-------------------------------------------------------------
See starter_data_processing.py for the problem description.
"""

raw_sales = [
    {"product": "Notebook", "category": "Stationery", "price": 3.50, "quantity": 10},
    {"product": "Pen", "category": "Stationery", "price": None, "quantity": 5},
    {"product": "Laptop", "category": "Electronics", "price": 850.00, "quantity": 2},
    {"product": "Mouse", "category": "Electronics", "price": 20.00, "quantity": -1},
    {"product": "Desk Lamp", "category": "Home", "price": 15.00, "quantity": 4},
    {"product": "Chair", "category": "Home", "price": 60.00, "quantity": 3},
    {"product": "Monitor", "category": "Electronics", "price": 200.00, "quantity": 1},
    {"product": "Sticky Notes", "category": "Stationery", "price": 2.00, "quantity": 0},
]


def filter_valid_records(records):
    """Return only records with a non-null price and quantity > 0."""
    return [r for r in records if r["price"] is not None and r["quantity"] > 0]


def add_totals(records):
    """Return a new list of records, each with an added 'total' key."""
    return [{**r, "total": r["price"] * r["quantity"]} for r in records]


def revenue_by_category(records):
    """Return a dict: {category: total_revenue}."""
    totals = {}
    for r in records:
        totals[r["category"]] = totals.get(r["category"], 0) + r["total"]
    return totals

    # Comprehension-based alternative (harder to read, shown for contrast):
    # categories = {r["category"] for r in records}
    # return {
    #     cat: sum(r["total"] for r in records if r["category"] == cat)
    #     for cat in categories
    # }


def unique_categories(records):
    """Return a set of unique categories."""
    return {r["category"] for r in records}


def top_categories(revenue_dict, n=3):
    """Bonus (homework): return top n categories by revenue as (category, total) tuples."""
    return sorted(revenue_dict.items(), key=lambda item: item[1], reverse=True)[:n]


if __name__ == "__main__":
    valid = filter_valid_records(raw_sales)
    print("Valid records:", valid)

    with_totals = add_totals(valid)
    print("\nWith totals:", with_totals)

    revenue = revenue_by_category(with_totals)
    print("\nRevenue by category:", revenue)

    categories = unique_categories(valid)
    print("\nUnique categories:", categories)

    print("\nTop categories:", top_categories(revenue))
