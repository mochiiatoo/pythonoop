class Hero:
    def __init__(self, name, job, hp):
        self.name = name
        self.job = job
        self.hp = hp
        print(f" Hero {self.name} telah di summon!")
    
    def take_damage(self, damage):
        self.hp -= damage
        print(f"💥{self.name} terkena {damage} damage\n")
        print(f"💚Sisa HP: {self.hp}")
        if self.hp == 0:
            print(f"🚫{self.name} tereliminasi dari teyvat!")
            
    
    def attack(self, enemy, damage):
        print(f" ⚔️{self.name} menyerang {enemy.name}!") 
        enemy.take_damage(damage)

    def heal(self):
        print(f"{self.name} memakan soup chiken....")
        heal_amount = 20
        self.hp += heal_amount
        print(f" HP {self.name} bertambah +{heal_amount}")

    #fungsi cek status terkini
    def __str__(self):
        status = "🟢HIDUP"
        if self.hp == 0:
            status = "💀MATI"           

        return f"[{self.job}] {self.name} | HP: {self.hp} | {status}"
      


Diluc = Hero("Diluc", "pyro", 100)
fatui = Hero("fatui", "hydro", 100)
Diluc.attack(fatui,40)
fatui.attack(Diluc,4)
fatui.attack(Diluc,4)
fatui.attack(Diluc,4)
fatui.heal()
print(Diluc)
print("ULTI,kudass")
Diluc.attack(fatui,60)
print(fatui)
print(Diluc)


