class Collection:
    def __init__(self, values):
        self._values = list(values)

    def __eq__(self, other):
        if not isinstance(other, Collection):
            return NotImplemented

        return self._values == other._values

    def __lt__(self, other):
        if not isinstance(other, Collection):
            return NotImplemented

        return self._values < other._values