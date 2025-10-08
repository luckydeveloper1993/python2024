#hohlagancha argument berish mumkinligi argument usuli
def summa(*sonlar):
    yigindi = 0
    for son in sonlar:
        yigindi+=son
    return yigindi

print(summa(2,3))
print(summa(2,3,5,7,19))
print(summa(2,30,40,60))


def summa1(x,y,*sonlar1):
    return x+y+sum(sonlar1)
print(summa1(1,2))
print(summa1(2,3,4,5))
print(summa1(1,2,0))

# **kwargs  keywords arguments... kalitsoz = qiymat korinishida boladi, qo'shimcha qiymatlar uzatilganda, mana shu nomli lug'at yaratib oladi
def avto_info(kompaniya,model,**malumotlar):
    malumotlar['kompaniya'] = kompaniya
    malumotlar['model'] = model
    return malumotlar
avto1 = avto_info("GM",'malibu2',rang='qora', yil=2025)
avto2 = avto_info("Mersedez",'GLS',rang='oq', yil=2023, narx = 30000)

print(avto1)