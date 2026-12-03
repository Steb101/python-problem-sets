def make_repeater(function, count):
    def repeater(x):
        for i in range(count):
            x = function(x)
        return x
    return repeater



