import math
from fractions import Fraction
berakning = []
while True:
    tal_1 = float(input("\nAnge det första talet\n--> "))
    tal_2 = float(input("\nAnge det andra talet\n--> "))
    operation = input("\nVilken operation vill du utföra? \n(+), Addition\n(-), Subtraktion\n(*), Multiplikation\n(/), Division\n(**), Upphöjt med...\n(%), Heltalsdivision\n--> ")
    svarsformat = input("\nVill du ha resultatet i decimalform (d) eller bråkform (b)? (d/b)\n--> ").lower()
    def beräkningar():
        berakning.append(f"{tal_1} {operation} {tal_2} = {resultat}")
        print(f"Historik av beräkningar: \n")
        for element in berakning:
            print(element, end="\n")

    def fortsatta():
        fortsatt = input("\nVill du utföra en till beräkning? (Ja, Nej)\n--> ").lower().strip()
        if fortsatt == "ja":
            print("\nProgrammet fortsätter...\n")
            return True
        elif fortsatt == "nej":
            print("\nProgrammet avslutas...\n")
            return False
        else:
            print("\nOgiltigt alternativ, avslutar programmet")
            return False


    def addition(tal_1, tal_2):
        return tal_1 + tal_2
    def subtraktion(tal_1, tal_2):
        return tal_1 - tal_2
    def multiplikation(tal_1, tal_2):
        return tal_1 * tal_2
    def division(tal_1, tal_2): 
        if tal_2 != 0:
            return tal_1 / tal_2
        else:
            print("\nERROR: Division med noll är inte tillåten.\n")
            return "ERROR"
    def upphojt(tal_1, tal_2):
        return tal_1 ** tal_2
    def heltalsdivision(tal_1, tal_2):
        if tal_2 != 0:
            return tal_1 // tal_2
        else:
            print("\nERROR: Division med noll är inte tillåten.\n")
            return "ERROR"
        

    if svarsformat == "b":
        if operation == "+":
            resultat = Fraction(addition(tal_1, tal_2)).limit_denominator()

        elif operation == "-":
            resultat = Fraction(subtraktion(tal_1, tal_2)).limit_denominator()

        elif operation == "*":
            resultat = Fraction(multiplikation(tal_1, tal_2)).limit_denominator()

        elif operation == "/":
            if tal_2 != 0:
                resultat = Fraction(division(tal_1, tal_2)).limit_denominator()
            else:
                print("\nERROR: Division med noll är inte tillåten.\n")
                resultat = "ERROR"
        
        if operation == "**":
            resultat = Fraction(upphojt(tal_1, tal_2)).limit_denominator()

        if operation == "%":
            if tal_2 != 0:
                resultat = Fraction(heltalsdivision(tal_1, tal_2)).limit_denominator()
            else:
                print("\nERROR: Division med noll är inte tillåten.\n")
                resultat = "ERROR"
        print(f"\nResultatet av {tal_1} {operation} {tal_2} är: {resultat}\n")
        beräkningar()
        
        


    elif svarsformat == "d":

        if operation == "+":
            resultat = round(addition(tal_1, tal_2), 4)

        elif operation == "-":
            resultat = round(subtraktion(tal_1, tal_2), 4)

        elif operation == "*":
            resultat = round(multiplikation(tal_1, tal_2), 4)

        elif operation == "/":
            if tal_2 != 0:
                resultat = round(division(tal_1, tal_2), 4)
            else:
                print("\nERROR: Division med noll är inte tillåten.\n")
                resultat = "ERROR"
        
        if operation == "**":
            resultat = round(upphojt(tal_1, tal_2), 4)

        if operation == "%":
            if tal_2 != 0:
                resultat = round(heltalsdivision(tal_1, tal_2), 4)
            else:
                print("\nERROR: Division med noll är inte tillåten.\n")
                resultat = "ERROR"
    
        print(f"\nResultatet av {tal_1} {operation} {tal_2} är: {resultat}\n")
        beräkningar()
    if not fortsatta():
        break