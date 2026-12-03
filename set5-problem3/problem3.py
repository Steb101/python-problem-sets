class Vehicle:
    def __init__(self, year, make, model):
        self._year = year
        self._make = make
        self._model = model

    def get_year(self):
        return self._year

    def get_make(self):
        return self._make

    def get_model(self):
        return self._model

    def __eq__(self, other):
        if not isinstance(other, Vehicle):
            return False
        return (self._year, self._make, self._model) == (other.get_year(), other.get_make(), other.get_model())


class SportsCar(Vehicle):
    def __init__(self, year, make, model, top_speed, engine):
        super().__init__(year, make, model)
        self._top_speed = top_speed
        self._engine = engine

    def get_top_speed(self):
        return self._top_speed

    def get_engine(self):
        return self._engine

    def __eq__(self, other):
        if not isinstance(other, SportsCar):
            return False
        return (self._year, self._make, self._model, self._top_speed, self._engine) == \
               (other.get_year(), other.get_make(), other.get_model(), other.get_top_speed(), other.get_engine())