# def toliq_ism_yasa(ism,familiya):
#     """Toliq ism qaytarish funksiyasi"""
#     toliq_ism = f"{ism} {familiya}"
#     return toliq_ism
# talaba = toliq_ism_yasa("olim","olimov")
# print(talaba)

#ixtiyoriy argument

# def toliq_ism_yasa(ism,familiya,ota_ism=''):
#     """Ism qaytaruvchi funksiya"""
#     if ota_ism:
#         toliq_ism = f"{ism} {ota_ism} {familiya}"
#     else:
#         toliq_ism = f"{ism} {familiya}"
#     return toliq_ism.title()
# talaba1 = toliq_ism_yasa('oilm','olimov')
# talaba2 = toliq_ism_yasa('anvar','mamatov','abduraimovich')
# print(f"Darsga kelmagan talabalar: {talaba1} va {talaba2}")

#funkiyada uzunroq royhatlar lug'atlar qaytarishimiz mumkin!

# def avto_info(kompaniya, model, rangi, korobka, yili, narhi=None):
#     avto = {'kompaniya':kompaniya,
#             'model':model,
#             'rang':rangi,
#             'korobka':korobka,
#             'yil':yili,
#             'narh':narhi
#     }
#     return avto
# avto1 = avto_info('GM','Nexia','oq','avtomat','2019')
# avto2 = avto_info('GM','Malibu','qora','avtomat','2015',10000)
# avtolar = [avto1,avto2]
# print('Onlayn bozordagi avtomobillar:')
# print(avtolar)
# for avto in avtolar:
#     if avto['narh']:
#         narh = avto['narh']
#     else:
#         narh = 'Nomalum'
#         print(f"{avto['rang']} {avto['model']}. Narhi: {narh}")

def oraliq(min,max):
    sonlar = []
    while min<max:
        sonlar.append(min)
        min += 1
    return sonlar
print(oraliq(0,10))
print(oraliq(10,20))

def avto_info(kompaniya, model, rangi, korobka, yili, narhi=None):
    avto = {'kompaniya':kompaniya,
            'model':model,
            'rang':rangi,
            'korobka':korobka,
            'yil':yili,
            'narh':narhi
    }
    return avto
print('Avtomobillar royhatini shakillantiramiz:')
avtolar = []
while True:
    print("\nQuyidagi malumotlarni kiriting", end = '')
    kompaniya = input('Ishlab chiqaruvchi: ')
    model = input('Modeli: ')
    rangi = input('Rangi: ')
    korobka = input('Korobka: ')
    yili = input('Ishlab chiqarilgan yili: ')
    narhi = input('Narhi: ')
    avtolar.append(avto_info(kompaniya,model,rangi,korobka,yili,narhi))
    javob = input("Yana avtomobil qo`shasizmi? (ha/yoq)")
    if javob =='yoq':
        break
print("\nSalonimizdagi avtolar:")
for avto in avtolar:
    if avto['narh']:
        narh = avto['narh']
    else:
        narh ='Nomalum'
    print(f"{avto['rang'].title()} {avto['model'].title()} {narh}")