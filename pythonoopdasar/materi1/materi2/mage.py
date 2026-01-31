from hero import Hero

class Mage(Hero):
    def __init__(self, name, hp):
        # super()= mengakses paent class
        super().__init__(name, hp, job="Mage")

    def ultimate(self, enemy):
       dmg = 100
       print(f"{self.name} menggunakan skill : Spirit Soother")
       print(f"dengan damage {dmg} DMG")
       enemy.take_damage(dmg)

    def combo(self, enemy):
       dmg = 20
       print(f"{self.name} menggunakan skill : burning")
       print(f"dengan damage {dmg} DMG")
       enemy.take_damage(dmg)
       enemy.take_damage(dmg)
       enemy.take_damage(dmg)