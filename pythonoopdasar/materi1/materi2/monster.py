class Monster:
    def __init__(self,name,hp):
        self.name = self.hp = hp
        print(f"Monster {self.name} telah di summon!")

    def take_damage(self, damage):
        self.hp -= damage
        print(f"💥{self.name} terkena {damage} damage\n")
        print(f"💚Sisa HP: {self.hp}")
        if self.hp == 0:
            print(f"🚫{self.name} tereliminasi dari arena!")

    def __str__(self):
        status = "🟢HIDUP"
        if self.hp == 0:
            status = "💀MATI"           

        return f"{self.name} | HP: {self.hp} | {status}"
    