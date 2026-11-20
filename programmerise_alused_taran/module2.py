print("Kolmnurga kontroll")
a=float(input("Sisesta 1. külje pikkus => "))#ma panen seal float
b=float(input("Sisesta 2. külje pikkus => "))
c=float(input("Sisesta 3. külje pikkus => "))
if a+b>c or a+c>b or b+c>a:#ma panen seal :
    print("Kolmnurk on olemas")
    if a==b==c:
        print("Kolmnurk on võrdkülgne")
    elif a==b or b==c:
        print("Kolmnurk on võrdhaarne")
    else:
        print("Kolmnurk on erikülgne")
else:
    print("Sellist kolmnurka ei ole olemas")
print()
print("Hinde arvutamine")
punktid=int(input("Sisesta punktide arv (0-100) => "))
if punktid<0 and punktid>100:
    print("Vigane punktide arv")
elif punktid>=50:
    print("Hinne: 3")
elif punktid>=75:
    print("Hinne: 4")
elif punktid>=90:
    print("Hinne: 5")
else:
    print("Hinne: 2")
print()
print("Pileti hind")
vanus=int(input("Sisesta oma vanus => "))
if vanus<7:
    print("Pilet on tasuta")
elif 7<=vanus<=18 or vanus<=65:
    print("Pileti hind on 3 €")
else:
    print("Pileti hind on 6 €")


