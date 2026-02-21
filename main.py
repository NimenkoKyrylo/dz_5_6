class Car1:
    _age = 54

class Car2(Car1):
    _age = 49

class Car3(Car2):
    _age = 24

class Car4(Car3):
    _age = 8


    def __init__(self):
        print(self._age)

BMW_5_Series = Car1()
BMW_7_Series = Car2()
BMW_Z4 = Car3()
BMW_X7 = Car4()

print("BMW_5_Series")

print(BMW_5_Series._age)

print("BMW_7_Series")
print(BMW_7_Series._age)

print("BMW_Z4")
print(BMW_Z4._age)

print("BMW_X7")
print(BMW_X7._age)