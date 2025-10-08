#Oddiy kalkulyator dasturi
print('Oddiy Kalkulyator')
print("Amallar")

#Foydalanuvchidan ma'lumot olish
son1 = float(input("1-sonni kiriting"))
amal = input("Amalni kiriting (+, -, *, /)")
son2 = float(input("2-sonni kiriting: "))

#Amalni tekshirish
if amal == '+':
    natija = son1 + son2
elif amal == '-':
    natija = son1 - son2
elif amal == '*':
    natija = son1 * son2
elif amal == '/':
    if son2 != 0:
        natija = son1/son2
    else:
        natija = "Nolga bo`lish mumkin emas!"
else:
    natija = "Noto`g`ri amal kiritildi!"

print(f"Natija: {natija}")