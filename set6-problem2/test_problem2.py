import unittest
from problem2 import bank_account, clothes

class TestHashableByAttributes(unittest.TestCase):
    def test_person_hash(self):
        human1 = bank_account('Babesh', '151201.20')
        human2 = bank_account('Hanoona', '20120.73')
        self.assertNotEqual(hash(human1), hash(human2))

    def test_car_hash(self):
        shirt = clothes('Kirkland', 'x-Large')
        shirt2 = clothes('Kirkland', 'x-Large')
        self.assertEqual(hash(shirt), hash(shirt2))

    def test_different_objects_hash(self):
        human = bank_account('truman', '15.20')
        jeans = clothes("Levis's", '32')
        self.assertNotEqual(hash(human), hash(jeans))

if __name__ == '__main__':
    unittest.main()