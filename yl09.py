# Karl-Robert 10.12.26

import random

for u in range(200,321):
    if u % 7 == 0 and u % 5 ! = 0:
        print(u)






for arv in range(1, 43):
    if arv % 3 == 0 and arv % 5 == 0:
        print(f"{arv} TIKTAK")
    elif arv % 3 == 0:
        print(f"{arv} TIK")
    elif arv % 5 == 0:
        print(f"{arv} TAK")
    else:
        print(arv)



#kasuta loendit
numbrid = [60, 5, 4, 42, 99, 67, 47, 22, 34, 8, 85, 50, 94, 39, 54, 83, 27, 40, 17, 75]
paaris = []
paaritud = []
paaris_summa = 0
paaritud_summa = 0

for i in range(len(numbrid)):
    print(numbrid[i])
    if numbrid[i] % 2 == 0:
        paaris.append(numbrid[i])
        paaris_summa+=numbrid[i]
    else:
        paaritud.append(numbrid[i])
        paaritud_summa+=numbrid[i]
        
print(paaris)
print(paaris_summa)
print(paaritud)
print(paaritud_summa)


#gen arvud 1-20
for u in range(1,21):
    print(u)

#Genereeri ja kuva 20 suvalist arvu vahemikus 1-99
for i in range(1,21):
    print(random.randint(1,99), end=" ")