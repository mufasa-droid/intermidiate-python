"""
Session 1 Mini-Project: Data Processing with Comprehensions
-------------------------------------------------------------
You're given raw sales records below. Some are messy/invalid.

Your tasks:
1. filter_valid_records() -> list of dicts
   Keep only records that have a non-null "price" AND a "quantity" > 0.

2. add_totals() -> list of dicts
   For each valid record, add a "total" key = price * quantity.
   Use a list comprehension.

3. revenue_by_category() -> dict
   Build a dict mapping category -> total revenue across all valid records.

4. unique_categories() -> set
   Return the set of unique categories present in the valid records.

Run this file directly to see your results printed out.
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
    return [x for x in records if x["price"] is not None and x["quantity"] > 0]

#  2. add_totals() -> list of dicts
#    For each valid record, add a "total" key = price * quantity.
#    Use a list comprehension.


def add_totals(records):
    """Return a new list of records, each with an added 'total' key."""
    # TODO: implement using a list comprehension
    # Hint: you can build a new dict per record like:
    # {**record, "total": record["price"] * record["quantity"]}
    return[{**r, "total": r["price"] * r["quantity"]} for r in records ]
    


def revenue_by_category(records):
    """Return a dict: {category: total_revenue}."""
    # TODO: implement (a regular loop with .get() accumulation is fine here)
    totals = {}
    for r in records:
         totals[r["category"]] = totals.get(r["category"], 0) + r["total"]
    return totals


def unique_categories(records):
    return {r["category"] for r in records}


if __name__ == "__main__":
    valid = filter_valid_records(raw_sales)
    print("Valid records:", valid)

    with_totals = add_totals(valid)
    print("\nWith totals:", with_totals)

    revenue = revenue_by_category(with_totals)
    print("\nRevenue by category:", revenue)

    categories = unique_categories(valid)
    print("\nUnique categories:", categories)
