import random


class Hero:
    def __init__(self, name, level, health, strength):
        self.name = name
        self.level = level
        self.health = health
        self.strength = strength
        
    def greet(self):
        return f"Привет, я {self.name}, мой уровень {self.level}"
    
    def attack(self):
        self.strength -= 1
        return f"{self.name} наносит удар!"
    
    def rest(self):
        self.health += 1
        return f"{self.name} отдыхает…"
    
    
class Warrior(Hero):
    def __init__(self, name, level, health, strength, stamina):
        super().__init__(name, level, health, strength)
        self.stamina = stamina
    
    def attack(self):
        super().attack()
        return "Воин атакует мечом!"
        
        
class Mage(Hero):
    def __init__(self, name, level, health, strength, mana):
        super().__init__(name, level, health, strength)
        self.mana = mana
        
    def attack(self):
        super().attack()
        return "Маг кастует заклинание!"
        
                
class Assassin(Hero):
    def __init__(self, name, level, health, strength, stealth):
        super().__init__(name, level, health, strength)
        self.stealth = stealth
        
    def attack(self):
        super().attack()
        return "Ассасин атакует исподтишка!"
    
    
warrior = Warrior('Warrior', 100, 10, 50, 30)
mage = Mage('Mage', 100, 10, 50, 80)
assassin = Assassin('Assassin', 100, 10, 50, 40)


def play():
    heroes = {"warrior": warrior, "mage": mage, "assassin": assassin}
    beats = {warrior: assassin, assassin: mage, mage: warrior}

    while True:
        choice = input("Выберите героя (Warrior / Mage / Assassin): ").strip().lower()
        if choice in heroes:
            break
        print("Такого героя нет. Попробуйте ещё раз.")

    player = heroes[choice]
    opponent = random.choice(list(heroes.values()))
    print(f"Вы выбрали: {player.name}")
    print(f"Противник: {opponent.name}")

    if player is opponent:
        print("Ничья!")
    elif beats[player] is opponent:
        print(f"{player.name} победил!")
    else:
        print(f"{opponent.name} победил!")


while True:
    play()
        
