# print = output data ke terminal
print("Hello World")
print("=" * 20)

# tipe data
name = "Made Suryana" # string (text)
age = 20 # integer (number)
married = False #boolean (true/false)
print(f"{name}, umur {age} tahun")
namaBali = ["wayan", "made" ,]
print(namaBali)
#fungsi di awali kata def
#def namaFungsi(parameter2)
def halo(name, city):
    print(f"halo bli {name}, asal {city}")
    print("-" * 20)
# panggil nama fungsi di luar def
halo("wayan koster", "singaraja")
halo("nyoman sureca", "denpasar")