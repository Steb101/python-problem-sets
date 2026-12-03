

class HashableByAttributes:
    def __hash__(self):
        attributes = dir(self)
        for attr in attributes:
            if not callable(getattr(self, attr)) and not attr.startswith("__"):
                final_hash = getattr(self, attr)
                return hash(tuple(final_hash))

class bank_account(HashableByAttributes):
    def __init__(self, name, amount):
        self.name = name
        self.amount = amount

class clothes(HashableByAttributes):
    def __init__(self, brand, size):
        self.brand = brand
        self.model = size


