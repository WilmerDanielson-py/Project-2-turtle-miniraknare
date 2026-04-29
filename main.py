import math
from fractions import Fraction
tal_1 = float(input("\nAnge det första talet: "))
tal_2 = float(input("\nAnge det andra talet: "))
operation = input("\nVilken operation vill du utföra? (+, -, *, /): ")
svarsformat = input("\nVill du ha resultatet i decimalform (d) eller bråkform (b)? (d/b): ").lower()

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
if svarsformat == "b":
    if operation == "+":
        resultat = Fraction(addition).limit_denominator()

    elif operation == "-":
        resultat = Fraction(subtraktion).limit_denominator()

    elif operation == "*":
        resultat = Fraction(multiplikation).limit_denominator()

    elif operation == "/":
        if tal_2 != 0:
            resultat = Fraction(division).limit_denominator()
        else:
            print("\nERROR: Division med noll är inte tillåten.\n")
            resultat = "ERROR"

    print(f"\nResultatet av {tal_1} {operation} {tal_2} är: {resultat}")
    


elif svarsformat == "d":

    if operation == "+":
        resultat = round(addition, 4)

    elif operation == "-":
        resultat = round(subtraktion, 4)

    elif operation == "*":
        resultat = round(multiplikation, 4)

    elif operation == "/":
        if tal_2 != 0:
            resultat = round(division, 4)
        else:
            print("\nERROR: Division med noll är inte tillåten.\n")
            resultat = "ERROR"

        print(f"\nResultatet av {tal_1} {operation} {tal_2} är: {resultat}")
