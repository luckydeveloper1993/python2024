#dictionary

car_0 = {'model':'nexia','rang':'oq'}
#print(car_0['model'])
#print(car_0['rang'])

en_uz = {'apple':'olma','apricot':'o`rik'}

mevalar = {'olma':20000,'nok':15000,'ananas':25000}
#print(f"Nok narhi {mevalar['nok']} so`m")

del mevalar['nok'] # o'chirish lug'at elementini

#print(mevalar)

telefonlar = {
    'ali' : 'iphone',
    'vale' : 'samsung',
    'olim' : 'redmi'
}


#print(telefonlar)

phone = telefonlar.get('ergash','Bunday ism mavjud emas')
print(phone)