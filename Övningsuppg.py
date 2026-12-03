#första saken
"""
def hej(Namn):
    print(f"Hej {Namn}, Välkommen!")

namn = input("Vad heter du? ")
hej(namn)
"""
#Andra grejen
"""
def kolla_temp(temperatur):
    if temperatur < 18:
        print("För kallt")
    elif temperatur <= 25:
        print("Normal temp")
    else:
        print("För varmt")
temperaturen = float(input("Hur varmt är det? "))
kolla_temp(temperaturen)
"""
#Tredje
"""
def räkna_volt(resistans, ström):
    return resistans * ström

def räkna_ström(volt, resistans):
    if resistans == 0:
        return "Fel: division med 0"
    return volt / resistans

def räkna_resistans(volt, ström):
    if ström == 0:
        return "Fel: division med 0"
    return volt / ström

while True:
    välj = input("1=U, 2=1, 3=R, 4=Avsluta: ")
    if välj == "4":
        break
    elif välj == "1":
        print(räkna_volt(float(input("R: ")), float(input("I: "))))
    elif välj == "2":
        print(räkna_ström(float(input("U: ")), float(input("R: "))))
    elif välj == "3":
        print(räkna_resistans(float(input("U: ")), float(input("I: "))))
"""
"""
#4 (fel)
def calculate_total(price, amount):
total = price * amount
print(total)
result = calculate_total(100, 5)
print(result + 50)
"""
#4 (fixad och förklarad)
def calculate_total(price, amount):
    return price * amount
result = calculate_total(100, 5)
print(result + 50)
#förklaring: "Print" Printar bara utan att returnera. så result blir inget, och none + 50 blir type error