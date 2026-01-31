# =========================
# TEMPLATE CLASS HERO
# =========================
class Hero:
    def __init__(self, nama, role, tipe):
        self.nama = nama
        self.role = role      # Warrior, Mage, Healer, Monster
        self.tipe = tipe      # hero, normal, boss
        self.hidup = True
        self.rage = False

        # Aturan role
        if role == "Warrior":
            self.max_hp = 150
            self.damage = 35
            self.heal_power = 0
        elif role == "Mage":
            self.max_hp = 100
            self.damage = 50
            self.heal_power = 0
        elif role == "Healer":
            self.max_hp = 110
            self.damage = 15
            self.heal_power = 40
        else:  # Monster
            self.max_hp = 120
            self.damage = 25
            self.heal_power = 0

        self.hp = self.max_hp

    def cek_hidup(self):
        if self.hp <= 0:
            self.hp = 0
            self.hidup = False
            print(f"💀 {self.nama} mati!")

    def serang(self, target):
        if not self.hidup:
            print(f"{self.nama} sudah mati dan tidak bisa menyerang.")
            return

        if not target.hidup:
            print(f"{target.nama} sudah mati.")
            return

        dmg = self.damage
        critical = False

        # Rage Mode Boss
        if self.tipe == "boss" and self.hp <= self.max_hp * 0.5:
            if not self.rage:
                self.rage = True
                print("😈 Raja Iblis memasuki RAGE MODE!")
            dmg *= 2
            critical = True

        if dmg <= 0:
            return

        if critical:
            print("🔥 SERANGAN CRITICAL!")

        print(f"{self.nama} menyerang {target.nama} (-{dmg} HP)")
        target.hp -= dmg
        target.cek_hidup()
        print(f"HP {target.nama}: {target.hp}/{target.max_hp}\n")

    def heal(self, target):
        if self.role != "Healer":
            print(f"{self.nama} bukan Healer.")
            return

        if not self.hidup or not target.hidup:
            print("Heal gagal.")
            return

        target.hp += self.heal_power
        if target.hp > target.max_hp:
            target.hp = target.max_hp

        print(f"✨ {self.nama} heal {target.nama} (+{self.heal_power} HP)")
        print(f"HP {target.nama}: {target.hp}/{target.max_hp}\n")



# =========================
# MEMBUAT OBJECT KARAKTER
# =========================

# PARTY HERO
warrior = Hero("Noele", "Warrior", "hero")
mage = Hero("raiden", "Mage", "hero")
healer = Hero("Barbara", "Healer", "hero")

# MUSUH
goblin = Hero("Goblin", "Monster", "normal")
boss = Hero("Raja Iblis", "Monster", "boss")



# =========================
# SIMULASI CERITA RPG
# =========================

print("\n⚔️ PARTY MELAWAN GOBLIN\n")

warrior.serang(goblin)     # serangan biasa
mage.serang(goblin)
goblin.serang(warrior)
mage.serang(goblin)       # goblin mati

print("\n🔥 PARTY MELAWAN RAJA IBLIS\n")

boss.serang(warrior)
healer.heal(warrior)

mage.serang(boss)
warrior.serang(boss)      # boss masuk Rage Mode
boss.serang(mage)         # serangan critical
