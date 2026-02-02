import math

class Cal:
    # calculator class
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def liitmine(self):
        return self.a + self.b

    def lahutamine(self):
        return self.a - self.b

    def korrutamine(self):
        return self.a * self.b

    def jagamine(self):
        # avoid division by zero
        if self.b == 0:
            return "jagamine nulliga pole lubatud"
        return self.a / self.b

    def jaak(self):
        return self.a % self.b

    def ruutjuur(self):
        # this like the square root of first number 
        if self.a < 0:
            return "negatiivse arvu ruutjuurt ei saa"
        return math.sqrt(self.a)

    def aste(self):
        # raises a to the power of b basically
        return self.a ** self.b

    def absoluut(self):
        # returns absolute value of a
        return abs(self.a)

    def keskmine(self):
        # returns average of a and b
        return (self.a + self.b) / 2


def menu():
    print(
        "1. liitmine\n"
        "2. lahutamine\n"
        "3. korrutamine\n"
        "4. jagamine\n"
        "5. jääk\n"
        "6. ruutjuur\n"
        "7. aste\n"
        "8. absoluut\n"
        "9. keskmine\n"
    )


a = int(input("sisesta esimene number: "))
b = int(input("sisesta teine number: "))

kalk = Cal(a, b)

menu()
valik = int(input("sisesta üks valikutest: "))

if valik == 1:
    print("vastus:", kalk.liitmine())
elif valik == 2:
    print("vastus:", kalk.lahutamine())
elif valik == 3:
    print("vastus:", kalk.korrutamine())
elif valik == 4:
    print("vastus:", kalk.jagamine())
elif valik == 5:
    print("vastus:", kalk.jaak())
elif valik == 6:
    print("vastus:", kalk.ruutjuur())
elif valik == 7:
    print("vastus:", kalk.aste())
elif valik == 8:
    print("vastus:", kalk.absoluut())
elif valik == 9:
    print("vastus:", kalk.keskmine())
else:
    print("vale valik")

