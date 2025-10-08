mevalar = ['olma','nok','mandarin']
print(mevalar[0].upper())

narxlar = [200,300,500,700]
print(narxlar[1]+narxlar[3])

car_models = ['Toyota','BMW','KIA','Mersedes']
print(car_models[-1])

narxlar[0]=14000
narxlar[1]=30000
print(narxlar)

mevalar.append('banan')
print(mevalar)

cars = []
cars.append('nexia')
cars.append('tracker')
print(cars)

cars.insert(2,'Damas')
cars.insert(0,'cobalt')
print(cars)

del cars[1]
print(cars)

mevalar.remove('olma')
print(mevalar)

bozorlik = ['meva','makaron','sabzi']
mahsulot = bozorlik.pop()
print("Men " + mahsulot + " sotib oldim")
print('Olinmagan mahsulotlar: ', bozorlik)