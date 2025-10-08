# car0 = {
#     'model':'lacetti',
#     'rang':'oq',
#     'yil':2018,
#     'narh':13000,
#     'km':50000,
#     'karobka':'avtomat'
# }

# car1 = {
#     'model':'nexia 3',
#     'rang':'qora',
#     'yil':2018,
#     'narh':11000,
#     'km':50000,
#     'karobka':'avtomat'
# }

# car2 = {
#     'model':'matiz',
#     'rang':'oq',
#     'yil':2018,
#     'narh':6000,
#     'km':200000,
#     'karobka':'mexanika'
# }

# cars = [car0,car1,car2]
# for car in cars:
#     print(f"{car['model'].title()}, "
#           f"{car['rang'].title()} rang,"
#           f"{car['yil']}-yil, {car['narh']}$"
#           )
    

# malibus = []
# for n in range(10):
#     new_car = {
#         'model':'malibu',
#         'rang':None,
#         'yil':2020,
#         'narh':None,
#         'km':0,
#         'karobka':'avtomat'
#     }
#     malibus.append(new_car)
# for malibu in malibus[:3]:
#     malibu['rang']='qizil'
# for malibu in malibus[3:6]:
#     malibu['rang']='qora'
# for malibu in malibus[6:]:
#     malibu['rang'] ='qora'
#     malibu['karobka'] ='mexanika'
# for malibu in malibus:
#     if malibu['karobka'] == 'avtomat':
#         malibu['narh'] = 40000
#     else:
#         malibu['narh'] = 35000
# for malibu in malibus:
#     print(malibu)


# dasturchilar = {
#     'ali':['python','c'],
#     'vali':['js','c++'],
#     'lali':['php','c']
# }
# for ism, tillar in dasturchilar.items():
#     print(f"\n{ism.title()} quyidagi dasturlash tillarini biladi:")
#     for til in tillar:
#         print(til.upper())

# for ism, tillar in dasturchilar.items():
#     print(f"\n{ism.title()} quyidagi dasturlash tillarini biladi:")
#     for til in tillar:
#         print(f"{til.upper()}", end='')

hamkasblar = {
    'ali':{
        'familiya':'valiyev',
        'tyil':1995,
        'malumot':'oliy',
        'tillar':['python','c++']
    },
    'vali':{
        'familiya':'aliyev',
        'tyil':1985,
        'malumot':'oliy',
        'tillar':['go','c++']
    },
    'kali':{
        'familiya':'taliyev',
        'tyil':1998,
        'malumot':'oliy',
        'tillar':['python','php']
    },
}

for ism,info in hamkasblar.items():
    print(f"\n{ism.title()} {info['familiya'].title()}, "
          f"{info['tyil']} yilda tug`ilgan. "
          f"Ma`lumoti: {info['malumot']}. \n"
          "Quyidagi dasturlash tillarini biladi:"
          )
    for til in info['tillar']:
        print(til.upper())