class Hero:
    def __init__(self, name, health, attPower, armor):
        self.__name = name
        self.__healthStandar = health
        self.__attPowerStandar = attPower
        self.__armorStandar = armor
        self.__level = 1
        self.__exp = 0

        self.__healthMax = self.__healthStandar * self.__level
        self.__attPower = self.__attPowerStandar * self.__level
        self.__armor = self.__armorStandar * self.__level
        self.__health = self.__healthMax

    @property
    def gainXP(self):
        return self.__exp

    @gainXP.setter
    def gainXP(self, addXP):
        self.__exp += addXP

        while self.__exp >= 100:
            self.__exp -= 100
            self.__level += 1

            print(f"{self.__name} level up")

            self.__healthMax = self.__healthStandar * self.__level
            self.__attPower = self.__attPowerStandar * self.__level
            self.__armor = self.__armorStandar * self.__level
            self.__health = self.__healthMax

    def attack(self, musuh):
        self.gainXP = 50

    @property
    def info(self):
        return (
            f"{self.__name} level {self.__level}:\n"
            f"Health = {self.__health}/{self.__healthMax}\n"
            f"Attack = {self.__attPower}\n"
            f"Armor = {self.__armor}"
        )


slardar = Hero('slardar', 100, 5, 10)
axe = Hero('axe', 100, 5, 10)

print(slardar.info)

slardar.attack(axe)
slardar.attack(axe)

print(slardar.info)
