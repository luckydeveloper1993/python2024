# son = 1
# while son<=15:
#     print(son, end=' ')
#     son = son+1
# print('Dastur yakunlandi!')

# print('Kiritilgan sonni kvadratini hisoblaydigan dastur!')
# savol = 'Istalgan sonni kiriting! '
# savol += "(dasturni to'xtatish uchun 'exit' deb yozing):"
# qiymat = ''
# while qiymat != 'exit':
#     qiymat = input(savol)
#     if qiymat != 'exit':
#         print(int(qiymat)**2)
# #    else:
# #        print('Dastur yakunlandi, uni ishlatish uchun, qayta ishga tushuring!')
# print('Dastur yakunlandi!')

# print('Kiritilgan sonni kvadratini hisoblaydigan dastur!')
# savol = 'Istalgan sonni kiriting! '
# savol += "(dasturni to'xtatish uchun 'exit' deb yozing):"
# ishora = True
# while ishora:
#     qiymat = input(savol)
#     if qiymat == 'exit':
#         ishora = False
#     else:
#         print(float(qiymat)**2)
# print('Dastur to\'xtadi')

son = 0 
while son < 10:
    son+=1
    if son%2 != 0 :
        continue
    else:
        print(son)