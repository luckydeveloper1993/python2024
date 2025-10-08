talaba_0 = {
    'ism':'alijon',
    'familiya':'shamshiyev',
    'yosh':22,
    'fakultet':'matematika',
    'kurs':4
}

#metodlar:
# .items()
# print(talaba_0.items())

# for kalit,qiymat in talaba_0.items():
#     print(f"Kalit:{kalit}")
#     print(f"Qiymat:{qiymat}")

telefonlar = {
    'ali' : 'iphone-7',
    'vali' : 'samsung',
    'olim' : 'redmi',
    'anvar':'iphone-14',
    'anvar1':'samsung',
    'rranvar':'redmi',
}

# for k,q in telefonlar.items():
#     print(f"{k.title()}da {q} modellik telefon bor!")

# .keys()
mahsulotlar = {
    'olma':20000,
    'nok':15000,
    'ananas':25000,
    'non':5000
}

# print('Do`kondagi mevalar:')
# for meva in mevalar.keys():
#     print(f"{meva.title()}")

# bozorlik = ['anor','non','baliq','olma']
# for mahsulot in mahsulotlar:
#     if mahsulot in bozorlik:
#         print(f"{mahsulot.title()} {mahsulotlar[mahsulot]} so`m")
# for buyum in bozorlik:
#     if buyum not in mahsulotlar:
#         print(f"Iltimos {buyum}larni olib keling")

#sorted()
print("Do`konimizdagi mahsulotlar:")
for mahsulot in sorted(mahsulotlar):
    print(mahsulot.title())


# value() keysdegi faqat valuelarni chiqazadi

print("Foydalanuvchilar quyidagi telefonlarni ishlatishadi:")
for tel in telefonlar.values():
    print(tel)

# set() takrorlanmas qiymatlarni qaytaradi
print("Foydalanuvchilar quyidagi telefonlarni ishlatishadi:")
for tel in set(telefonlar.values()):
    print(tel)

#Sets