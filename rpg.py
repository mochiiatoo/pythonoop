# ```python
# =========================
# CLASS HERO
# =========================

class Hero:
    def __init__(self, nama, role, tipe):
        self.nama = nama
        self.role = role
        self.tipe = tipe

        # =========================
        # SET STATUS BERDASARKAN ROLE
        # =========================

        if role == "Warrior":
            self.max_hp = 150
            self.hp = 150
            self.damage = 25
            self.heal_power = 10

        elif role == "Mage":
            self.max_hp = 80
            self.hp = 80
            self.damage = 40
            self.heal_power = 10

        elif role == "Healer":
            self.max_hp = 100
            self.hp = 100
            self.damage = 15
            self.heal_power = 35

        # Musuh biasa
        elif role == "Goblin":
            self.max_hp = 60
            self.hp = 60
            self.damage = 15
            self.heal_power = 0

        # Boss
        elif role == "Raja Iblis":
            self.max_hp = 300
            self.hp = 300
            self.damage = 35
            self.heal_power = 0

        self.alive = True
        self.rage_mode = False

    # =========================
    # CEK STATUS HIDUP
    # =========================

    def cek_hidup(self):
        if self.hp <= 0:
            self.hp = 0
            self.alive = False

    # =========================
    # MENYERANG
    # =========================

    def attack(self, target):

        if not self.alive:
            print(f"{self.nama} sudah mati dan tidak bisa menyerang!")
            return

        if not target.alive:
            print(f"{target.nama} sudah mati!")
            return

        damage = self.damage

        # Rage Mode Boss
        if self.tipe == "boss":
            if self.hp <= self.max_hp / 2 and not self.rage_mode:
                self.rage_mode = True
                print(f"\n😈 {self.nama} memasuki RAGE MODE!")

            if self.rage_mode:
                damage = self.damage * 2
                print(f"🔥 CRITICAL HIT dari {self.nama}!")

        # Damage tidak boleh 0 atau negatif
        if damage <= 0:
            damage = 1

        target.hp -= damage
        target.cek_hidup()

        print(f"{self.nama} menyerang {target.nama} sebesar {damage} damage!")

        if target.alive:
            print(f"HP {target.nama} sekarang: {target.hp}")
        else:
            print(f"💀 {target.nama} telah mati!")

    # =========================
    # HEAL
    # =========================

    def heal(self, target):

        if not self.alive:
            print(f"{self.nama} sudah mati dan tidak bisa heal!")
            return

        if not target.alive:
            print(f"{target.nama} sudah mati dan tidak bisa di-heal!")
            return

        heal_amount = self.heal_power

        if heal_amount <= 0:
            print(f"{self.nama} tidak memiliki kemampuan heal!")
            return

        target.hp += heal_amount

        # HP tidak boleh lebih dari max HP
        if target.hp > target.max_hp:
            target.hp = target.max_hp

        print(f"{self.nama} menyembuhkan {target.nama} sebesar {heal_amount} HP!")
        print(f"HP {target.nama} sekarang: {target.hp}")


# =========================
# MEMBUAT PARTY HERO
# =========================

warrior = Hero("Arthur", "Warrior", "hero")
mage = Hero("Luna", "Mage", "hero")
healer = Hero("Serena", "Healer", "hero")

# =========================
# MEMBUAT MUSUH
# =========================

goblin = Hero("Goblin", "Goblin", "normal")
boss = Hero("Raja Iblis", "Raja Iblis", "boss")


# =========================
# CERITA RPG
# =========================

print("\n=== PARTY HERO MUNCUL ===")
print("Arthur sang Warrior")
print("Luna sang Mage")
print("Serena sang Healer")

print("\n=== SEEKOR GOBLIN MUNCUL ===")

# Serangan biasa
warrior.attack(goblin)

# Mage menyerang Goblin
mage.attack(goblin)

# Goblin menyerang Mage
goblin.attack(mage)

# Healer menyembuhkan Mage
healer.heal(mage)

# Goblin mati
mage.attack(goblin)

# Goblin mencoba menyerang saat mati
goblin.attack(warrior)

print("\n=== RAJA IBLIS DATANG ===")

# Party menyerang boss
warrior.attack(boss)
mage.attack(boss)
warrior.attack(boss)
mage.attack(boss)

# Boss masuk Rage Mode
boss.attack(warrior)

# Boss menyerang lagi dengan critical
boss.attack(mage)

# Mage mati
boss.attack(mage)

# Mage mencoba menyerang setelah mati
mage.attack(boss)

print("\n=== PERTARUNGAN SELESAI ===")
# ```
