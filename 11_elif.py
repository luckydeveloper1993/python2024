# yosh = int(input("Yoshingiz nechida?"))
# if yosh<=6:
#     print('Sizga kirish bepul!')
# elif yosh<=12:
#     print("Sizga kirish 5000 so`m")
# elif yosh<=18:
#     print("Sizga kirish 7500 so`m")
# else:
#     print("Sizga kirish 10000 so`m")

# yosh = int(input("Yoshingiz nechida?"))
# if yosh<=6:
#     narh = 0
# elif yosh<=12:
#     narh = 5000
# elif yosh <= 19:
#     narh = 7500
# else:
#     narh = 10000
# print(f"Sizga kirish {narh} so`m")

# kun = input("Bugun nima kun?:")
# harorat = float(input("Havo harorati qanday?:"))
# if kun.lower() == 'yakshanba' and harorat>=30:
#     print('Cho`milgani GO!')
# elif kun.lower() == 'yakshanba' and harorat<30:
#     print("Uyda dam olamiz!")
# else:
#     print("Ko`ting`di qisss!")

# narh = 15000
# choy = True
# salat = True
# if choy and salat:
#     narh = narh + 10000
# elif choy or salat:
#     narh = narh + 5000
# print(f"Jami {narh} so`m bo`ldi!")

# narh = 15000
# choy = 1
# salat = 1
# non = 1
# kompot = 1
# achuchu = 1

# if choy:
#     print("Mijoz choy oldi")
#     narh = narh + 3000

# if salat:
#     print("Mijoz salat oldi")
#     narh = narh + 5000

# if non:
#     print("Mijoz non oldi")
#     narh = narh + 2000

# if kompot:
#     print("Mijoz kompot oldi")
#     narh = narh + 2000

# if achuchu:
#     print("Mijoz achuchu oldi")
#     narh = narh + 5000

# print(f"Jami {narh} so`m bo`ldi")


# in not in operatorlari bunda ro'yhatni ichida malumot bormi yoqmi shuni tekshiradi

# menu = ['osh','qozonkabob','kabob','norin','somsa']
# ovqat = input('Assalomu alaykum Nima buyurtma qilasiz?>>>')
# if ovqat.lower() in menu:
#     print('Buyurtma qabul qilindi.')
# else:
#     print('Afsuski bizda bunday ovqat yo`q')

menu = ['osh','qozonkabob','kabob','norin','somsa']
buyurtmalar = ['osh','somsa','kabob','manti']
if buyurtmalar:
    for taom in buyurtmalar:
        if taom in menu:
            print(f"Menuda {taom} bor")
        else:
            print(f"Kechirasiz, menuda {taom} yo`q")
else:
    print("Savatchangiz bo`sh")