"""
Session 2 Mini-Project: SOLUTION
-------------------------------------------------------------
See starter_decorators.py for the problem description.
"""

import time
import functools


def timer(func):
    """Decorator that prints how long func took to run."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()
        print(f"{func.__name__}() ran in {end - start:.4f} seconds")
        return result
    return wrapper


def logger(func):
    """Decorator that prints the function name and arguments before calling it."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__} with args={args}, kwargs={kwargs}")
        return func(*args, **kwargs)
    return wrapper


# --- Sample functions ---

@timer
def slow_add(a, b):
    time.sleep(0.5)
    return a + b


@logger
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"


# Stacked decorators: logger runs first (outer), then timer (inner), then slow_greet itself.
# Order of execution: logger's "before" print -> timer starts -> slow_greet runs ->
# timer's "after" print -> logger returns result.
@logger
@timer
def slow_greet(name):
    time.sleep(0.3)
    return f"Hey {name}, that took a while!"


if __name__ == "__main__":
    print(slow_add(2, 3))
    print()
    print(greet("Ada", greeting="Hi"))
    print()
    print(slow_greet("Mustafi"))
