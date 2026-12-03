def multiplies(count, multiplier):
    return [multiplier * i for i in range(1, count + 1)]



def with_non_zero_lengths(*args):
    return {arg: len(arg) for arg in args if len(arg) > 0}


def make_diagonal(n):
    return [[('B' if row == col else None) for col in range(n)] for row in range(n)]
