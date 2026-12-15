import math
#Ülesanne1
arv1=int(input("Sisesta arv1: "))
arv2=int(input("Sisesta arv2: "))
arvutus=input("Vali arvutus: ")
def arithmetic(arv1, arv2, arvutus):
    """
    Annab tulemuse kahe arvu +,-,*,/ või räägib "Ma ei oska seda operatsioon".
    """
    #Ma vaatan mis märk on, ja teen vastava töö
    if arvutus=="+":
        return arv1+arv2
    elif arvutus=="-":  
        return arv1-arv2
    elif arvutus=="*": 
        return arv1*arv2
    elif arvutus=="/":
        if arv2==0:#me kontrollime ja vaatame et arv ei ole 0
            return "Jagamine nulliga ei ole lubatud"
        return arv1/arv2
    else:
        return "Operatsioon ei ole lubatud"

print(arithmetic(arv1, arv2, arvutus))

# Ülesanne3. Aastaajad

kuu=int(input("Sisesta kuu (1-12): "))


def season(kuu):
    if kuu==12 or kuu==1 or kuu==2:
        return "talv"
    elif kuu==3 or kuu==4 or kuu==5:
        return "kevad"
    elif kuu==6 or kuu==7 or kuu==8:
        return "suvi"
    elif kuu==9 or kuu==10 or kuu==11:
        return "sügis"
    else:
        return "Tundmatu kuu!"


print(season(kuu))
# 4. Keskmine arv

def average(numbers):
    if len(numbers) == 0:
        return None
    return sum(numbers) / len(numbers)


print(average([2, 4, 9]))
print(average([]))

#Ülesanne4
def average(number):
    if len(number)==0:#Kontrollime kas veel on mingi elementid
        return None
    return sum(number)/len(number)#summa/elemendi

#Ülesanne5
def min_max(number):
    if len(number)==0:  #Kui ülesanne on tühi siis ei ole min ja max
        return None
    return min(number), max(number)