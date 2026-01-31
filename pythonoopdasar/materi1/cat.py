# diawalai class NamaClass
class Cat:
    #self = internal class    
    #__init__= constructor =
    #fungsi yang pertama kali di panggil
    def __init__(self, color, weight):
        self.color = color
        self.weight = weight


    #def method = fungsi di dala class
    def sleep(self, duration):
        print(f"turu {duration} menit") 

#buat objek dari class Cat
belang = Cat("mix", 5)
oyen = Cat("orange", 3)
#print("obj belang", belang)
#print("obj oyen", oyen)
belang.sleep(10)
oyen.sleep(5)
print(f"warna si oyen: {oyen.color}")
print(f"berat si oyen: {oyen.weight} kg")
print(f"warna si belang: {belang.color}")
print(f"berat si belang: {belang.weight} kg")