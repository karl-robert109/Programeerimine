# Karl-Robert 02.12.26

temp =  ["jaanuar",-16,-12,-15,-20,0,-1,-20,-2,-20,-14,-18,-8,2,-1,-14,-7,-15,-17,-6,-17,-17,-7,0,3,-20,-17,-15,-8,-12,3]
print("Mõõdetav kuu:", temp[0])
print("Tempid:", temp[1:])
temp.remove("jaanuar")
print("Max:",max(temp))
print("Min:",min(temp))
print("Keskmine:",sum(temp)/len(temp))

kokku = 0
for t in temp:
    if t==-20:
        kokku = kokku + 1
        
print("-20 esineb:",kokku,"korda")
temp.pop(5)
temp.insert(5,17)
temp.sort()
print(temp)




album = ["1. ALIKA – “Bridges”", "2. Anett x Fredi – “Read Between The Lines”", "3. villemdrillem – “leekiv armastus”", "4. Clicherik & Mäx – “PAKSUD”", "5. nublu – “ära ärata”", "6. NOËP – “Move Your Feet”", "7. Trad.Attack! – “Bring It On”", "8. Bedwetters – “It Is What It Is”", "9. Reket – “Panama paberid”", "10. Grete Paia – “Võluväel”"]
for lugu in album:
    print (lugu)

valik = int(input("Vali lugu: "))
print("Mängin:", album[valik-1])