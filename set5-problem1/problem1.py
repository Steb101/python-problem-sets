class MultipleSequence:
    def __init__(self, length, multiplier=1):
        if isinstance(multiplier, (int, float)):
            pass
        else:
            raise ValueError('Multiplier should be integer or float')
        if isinstance(length, int) and length >= 0:
            pass
        else:
            raise ValueError('Length needs to be a positive integer or float')

        self.length = length
        self.multiplier = multiplier

    def __len__(self):
        return self.length

    def __getitem__(self, index):
        if index < 0:
            index += self.length
        if 0 <= index < self.length:
            pass
        else:
            raise IndexError('MultipleSequence index out of range')
        return index * self.multiplier

    def __contains__(self, value):
        if value % self.multiplier != 0 or value < 0:
            return False
        output = value // self.multiplier
        return 0 <= output < self.length

    def __iter__(self):
        for i in range(self.length):
            yield self[i]

    def __repr__(self):
        return f"MultipleSequence({self.length}, {self.multiplier})"

    def __bool__(self):
        return self.length > 0