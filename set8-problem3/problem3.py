class LimitedString:
    def __init__(self, len, can_delete=True):
        if len < 0 or not isinstance(len, int):
            raise ValueError("length should be positive")
        self.stored = {}
        self.delete = can_delete
        self.len = len


    def __get__(self, i, user):
        if i not in self.stored:
            raise AttributeError("don't exist")
        return self.stored[i]

    def __set__(self, i, value):
        if not isinstance(value, str):
            raise ValueError("Value must be a string")
        if len(value) > self.len:
            raise ValueError("length too large")
        self.stored[i] = value

    def __delete__(self, i):
        if not self.delete:
            raise AttributeError("can't be deleted")
        if i in self.stored:
            del self.stored[i]
