from typing import Callable


# Task №1
def caching_fibonacci():
    cache = {}
    def fibonacci(n):
        if n <= 0:
            return 0
        elif n == 1:
            return 1
        elif n in cache:
            cache[n]

        cache[n] = fibonacci(n - 1) + fibonacci(n - 2)
        return cache[n]

    return fibonacci

# checking:
fib = caching_fibonacci()
print(fib(10))
print(fib(15))



# Task №2
def generator_numbers(text: str):
    for word in text.split():
        try:
            yield float(word)
        except ValueError:
            continue

def sum_profit(text: str, func: Callable):
    total_amount = 0.0
    for number in func(text):
        total_amount += number
    return total_amount

# checking:
text = "Загальний дохід працівника складається з декількох частин: 1000.01 як основний дохід, доповнений додатковими надходженнями 27.45 і 324.00 доларів."
total_income = sum_profit(text, generator_numbers)
print(f"Загальний дохід: {total_income}")
