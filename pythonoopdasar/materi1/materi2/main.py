from monster import Monster
from hero import Hero
from warrior import Warrior
from mage import Mage

print("== SUMMON SEMUA HERO ==")
Neuvillette = Warrior("Neuvillette", 700)
HuTao = Mage ("Hu Tao", 700)
print("\n== SUMMON BOSS")
Signora = Monster("Fatui", 1000)

print("\n== RAID DIMULAI!")
HuTao.ultimate(Signora)
Neuvillette.ultimate(Signora)
HuTao.heal()
HuTao.combo(Signora)
Neuvillette.set_hp(1000)

print("\n== CEK STATUS ==")
print(Neuvillette)
print(HuTao)
print(Signora)