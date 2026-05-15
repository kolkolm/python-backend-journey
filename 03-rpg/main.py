class Hero:
    def __init__(self, name: str):
        self.name = name
        self.hp = 100
        self.damage = 10

    def attack(self, obj: object):
        obj.hp -= self.damage
        if obj.hp < 0:
            obj.hp = 0

    def take_weapon(self, obj: object):
        self.damage += obj.damage


class Warrior(Hero):
    def __init__(self, name: str):
        super().__init__(name)
        self.hp = 150
        self.damage = 8


class Mage(Hero):
    def __init__(self, name: str):
        super().__init__(name)
        self.hp = 50
        self.damage = 20


class Weapon:
    def __init__(self, name: str, damage: int):
        self.name = name
        self.damage = damage


class Enemy:
    def __init__(self):
        self.hp = 40
        self.damage = 2

    def attack(self, obj: object):
        obj.hp -= self.damage
        if obj.hp < 0:
            obj.hp = 0


def main():
    weapon1 = Weapon("staff of souls", 1)

    hero1 = Mage("kolkol")
    hero1.take_weapon(weapon1)

    enemy1 = Enemy()

    while hero1.hp > 0 and enemy1.hp > 0:
        hero1.attack(enemy1)
        if enemy1.hp == 0:
            print(f"{hero1.name} hp: {hero1.hp} | Enemy hp: {enemy1.hp}")
            break
        enemy1.attack(hero1)
        print(f"{hero1.name} hp: {hero1.hp} | Enemy hp: {enemy1.hp}")

    if hero1.hp > 0:
        print("Hero wins")
    else:
        print("Enemy wins")


if __name__ == "__main__":
    main()