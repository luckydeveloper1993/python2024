# dasturni birnecha faylga bo'lish eng yahshi usul hisoblanadi!
# bu bizni main faylimiz funclarni chaqirib olish uchun

from avto_info_mod import avto_info,info_print #as aim #modulni import qildik. as yozish orqali modul nomini ozgartirishimiz mumkin. 
#from qilib kereli funksiyalarni chaqirishimiz mumkin, bunda modul nomini kiritish hsartmas
avto1 = avto_info("GM ","nexia3 "," oq","avtomat",2019,10000)
info_print(avto1)

import math  #math modulini yukladik
x = 81 
print(math.sqrt(x)) #xning ildizi

import random as rand

son = rand.randint(90,100)
print(son)