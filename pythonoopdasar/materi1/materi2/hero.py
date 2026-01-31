class Hero:
    def __init__(self, name, hp, job=None):
        self.name = name
        self.job = job
        #_namaAtrhibute = prip athribut
        self.__hp = hp
        print(f" Hero {self.name} telah di summon!")

    def get_hp(self):
        return self.__hp
    
    def set_hp(self, number):
        self.__hp += number
    
    def take_damage(self, damage):
        self.hp -= damage
        print(f"💥{self.name} terkena {damage} damage\n")
        print(f"💚Sisa HP: {self.hp}")
        if self.hp == 0:
            print(f"🚫{self.name} tereliminasi dari arena!")
            
    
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
    

    def ultimate(self, enemy, damage):
        print(f"{self.name} bengong")