# print("Yaqin do\'stlaringiz ro\'yahtini tuzamiz")
# ismlar = []
# n = 1
# while True:
#     savol = f"{n}-do`stingiz ismini kiriting:"
#     ism = input(savol)
#     ismlar.append(ism)
#     takrorlash = input('Yana ism qo\'shasizmi? (ha/yo\'q)')
#     n+=1
#     if takrorlash != 'ha':
#         break
# print("Do\'stlaringiz ro\'yhati:")
# for ism in ismlar:
#     print(ism.title())   

# print("Do`stlaringiz yaoshini saqlaymiz!")
# dostlar = {}
# ishora = True
# while ishora:
#     ism = input("Do`stingiz ismini kiriting:")
#     yosh = input(f"{ism.title()}ning yoshini kiriting:")
#     dostlar[ism] = int(yosh)

#     javob = input("Yana ma`lumot qo`shasizmi? (ha/yo`q)")
#     if javob == 'yo`q':
#         ishora= False

# for ism, yosh in dostlar.items():
#     print(f"{ism.title()} {yosh} yoshda")

# cars = ['lacetti','nexia','toyota','nexia','mers','bmw','nexia']
# car  = input('Moshina nomini kiriting:')
# while car in cars:
#     cars.remove(car)
# print(cars)

talabalar = ['hasan','husan','olim']
baholangan_talabalar = {}
while talabalar:
    talaba = talabalar.pop()
    baho = input(f"{talaba.title()}ning bahosini kiriting:")
    print(f"{talaba.title()} baholandi!")
    baholangan_talabalar[talaba] = int(baho)
print(baholangan_talabalar)