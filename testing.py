numbers = [1, 2, 3, 4]

evens = [x for x in numbers if x % 2 == 0]

print(evens)

def shout(text):
    return text.upper() + "!"   # .upper() converts letters to CAPITALS

my_func = shout   # no parentheses here — we're not running shout, just pointing at it
print(my_func("hello"))  # HELLO!

def make_multiplier(factor):
    def multiplier(x):
        return x * factor   # "factor" comes from the OUTER function, make_multiplier
    return multiplier        # we hand back the inner function itself (not its result)

double = make_multiplier(2)
triple = make_multiplier(3)

print(double(5))  # 10
print(triple(5))  # 15