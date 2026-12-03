def generate_range(*params):
    argc = len(params)
    if argc == 3:
        first, last, step = params
        if step == 0:
            raise ValueError("step cannot be 0")
    elif argc == 2:
        first, last, step = params[0], params[1], 1
    elif argc == 1:
        first, last, step = 0, params[0], 1
    else:
        print("Too many numbers")
        return

    if step > 0:
        while first < last:
            yield first
            first += step
    else:
        while first > last:
            yield first
            first += step


def no_fizz_without_buzz(n):
    while True:
        if n % 5 == 0 and n % 3 == 0:
            yield n
            n += 1
        elif n % 5 != 0 and n % 3 != 0:
            yield n
            n += 1
        else:
            n += 1


def cartesian_product(*iterables):
    if len(iterables) == 1:
        for ele in iterables[0]:
            yield (ele,)
    if not iterables:
        return
    if len(iterables) != 1:
        for ele in iterables[0]:
            for product in cartesian_product(*iterables[1:]):
                yield (ele,) + product
