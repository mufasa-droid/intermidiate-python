"""
Session 2 Mini-Project: Build @timer and @logger Decorators
-------------------------------------------------------------
Your tasks:

1. timer(func) -> decorator
   Prints how long the wrapped function took to run, in seconds.
   Example output: "took() ran in 0.5023 seconds"

2. logger(func) -> decorator
   Prints the function name and the arguments it was called with,
   BEFORE running it.
   Example output: "Calling greet with args=('Ada',), kwargs={'greeting': 'Hi'}"

3. Apply both decorators (stacked) to slow_add() below and observe
   the order the print statements appear in.

Run this file directly to test your decorators.
"""

import time
import functools


def timer(func):
    """Decorator that prints how long func took to run."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        # TODO:
        # 1. record start time
        # 2. call func(*args, **kwargs) and store the result
        # 3. record end time
        # 4. print how long it took
        # 5. return the result
        pass
    return wrapper


def logger(func):
    """Decorator that prints the function name and arguments before calling it."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        # TODO:
        # 1. print the function name, args, and kwargs
        # 2. call func(*args, **kwargs) and return the result
        pass
    return wrapper


# --- Sample functions to test your decorators on ---

@timer
def slow_add(a, b):
    time.sleep(0.5)
    return a + b


@logger
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"


# TODO: stack both decorators on this function (apply @timer and @logger together)
def slow_greet(name):
    time.sleep(0.3)
    return f"Hey {name}, that took a while!"


if __name__ == "__main__":
    print(slow_add(2, 3))
    print(greet("Ada", greeting="Hi"))
    print(slow_greet("Mustafi"))
