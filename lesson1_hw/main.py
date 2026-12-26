class Hero:
    def __init__(self, name: str, level: int, health: int, strength: int):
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
    
    def show_all(self):
        return (
            f"{self.greet()}\n"
            f"{self.attack()}\n"
            f"{self.rest()}\n"
            f"Сила: {self.strength}, здоровье: {self.health}"
        )
    
link = Hero('link', 56, 3, 10)
zelda = Hero('zelda', 99, 5, 10)

print(link.show_all())
print(zelda.show_all())
