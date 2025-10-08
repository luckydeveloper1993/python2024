import math

# uzunlik = lambda pi, r : 2*pi*r
# print(uzunlik(math.pi,20))

# kvadrat  = lambda x,y : x**y
# print(kvadrat(4,2))

def daraja(n):
    return lambda x:x**n

kvadrat = daraja(2)
kub = daraja(3)
print(f"4ning kvadrati {kvadrat(4)} ga, "
        f"kubi {kub(4)} ga teng"
)


#lamda funksiya qayerlarda ishlatilinadi? boshqa funksiyalarni ichida ishlatishimiz mumkin

from math import sqrt

sonlar = list(range(17))
ildizlar = list(map(sqrt,sonlar))
for son,ildiz in zip(sonlar, ildizlar):
    print(f"{son} ning ildizi: {ildiz:.2f}ga teng")
# for ildiz in ildizlar:
#     print(f"{ildiz} ga teng")

def daraja2(x):
    return x*x

print(list(map(daraja2,sonlar)))


#lambda orqali yuqoridagini bajarish:

kvadratlar = list(map(lambda x:x*x,sonlar))
print(kvadratlar)

a = [14,15,16]
b=[27,28,29]
a_plus_b = list(map(lambda x,y:x+y,a,b))
print(a_plus_b)

import random as r
sonlar = r.sample(range(100),10)
print(sonlar)
def juftmi(x):
    return x%2==0

juft_sonlar = list(filter(juftmi,sonlar))
print(juft_sonlar)

#lambda orqali bajarsak ham bo'ladi

juft_sonlar1 = list(filter(lambda x:x%2==0,  sonlar))
print(juft_sonlar1)

mevalar = ['olma','anor','anjir','olxori','banan']
harf = 'i'
mevalar_b = list(filter(lambda meva:meva.startswith(harf),mevalar))
print(mevalar_b)

mevalar2 = list(filter(lambda meva:len(meva)<=5, mevalar))
print(mevalar2)

def freestyel():
    print('qorin och noilij')

freestyel()