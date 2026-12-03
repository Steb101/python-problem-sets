def class_method(func):
    class CustomClassMethod:
        def __init__(self, function):
            self.f = function

        def __get__(self, instance, cls):
            def new_f(*args, **kwargs):
                return self.f(cls, *args, **kwargs)
            return new_f
    return CustomClassMethod(func)


class Thing:
    @class_method
    def foo(cls, x, y):
        return (cls.__name__, x + y)

