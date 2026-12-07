def count_down(number):
    if number <= 0:
        raise ValueError("Number must be positive")

    if number > 0:
        print(number)
        count_down(number-1)
    else:
        print("Blastoff!")



def bad_fib(nth):
    if nth <= 1:
        return 1
    return bad_fib(nth-1) + bad_fib(nth-2)


def fib(nth):
    if nth <= 1:
        return 1
    previous = 1
    current = 1
    for n in range(nth):
        next = previous + current
        previous = current
        current = next
    return next

for number in range(50):
    print(f'{number:02d}: {fib(number):,d}')