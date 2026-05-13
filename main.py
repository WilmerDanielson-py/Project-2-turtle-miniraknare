import math as m
from fractions import Fraction
import matplotlib.pyplot as plt
import numpy as np
import re



berakning = []
raknare = input("Vilken typ av miniräknare vill du använda? (Standard (s) eller Grafisk (g))\n--> ").lower()
def evaluera_uttryck(uttryck):

    try:
        resultat = eval(uttryck, {
            "__builtins__": None
        }, {
            "sin": m.sin,
            "cos": m.cos,
            "tan": m.tan,
            "sqrt": m.sqrt,
            "log": m.log,
            "factorial": m.factorial,
            "pi": m.pi,
            "e": m.e
        })

        return resultat

    except ZeroDivisionError:
        print("\nERROR: Division med noll är inte tillåten.\n")
        return "ERROR"

    except Exception as e:
        print(f"\nERROR: Ogiltigt uttryck. {e}\n")
        return "ERROR"

def beräkningar(uttryck, resultat):
    berakning.append(f"{uttryck} = {resultat}")
    print(f"\nHistorik av beräkningar: \n")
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
if raknare == "s":
    while True:
        print("\nExempel på operationer du kan använda: \n+\n-\n*\n/\n**\nsin(x)\ncos(x)\ntan(x)\nsqrt(x)\nlog(x)\nfactorial(x)\n")
        uttryck = input("\nAnge ett matematiskt uttryck:\n--> ")
        
        svarsformat = input("\nVill du ha resultatet i decimalform (d) eller bråkform (b)? (d/b)\n--> ").lower()
        
        resultat = evaluera_uttryck(uttryck)
        

        if resultat == "ERROR":
            if not fortsatta():
                break
            continue
        
        if svarsformat == "b":
            try:
                resultat = Fraction(resultat).limit_denominator()
            except:
                resultat = float(resultat)
        else:
            resultat = round(resultat, 4)
        
        print(f"\nResultatet av {uttryck} är: {resultat}\n")
        beräkningar(uttryck, resultat)
        
        if not fortsatta():
            break


elif raknare == "g":
    funktion = input("\nSkriv in en funktion av x\n-->")
    x = np.linspace(-10, 10, 400)
    funktion = re.sub(r'(\d)([a-zA-Z])', r'\1*\2', funktion)

    y = eval(funktion, {"x": x},{"sin": np.sin,"cos": np.cos,"tan": np.tan,"sqrt": np.sqrt,"log": np.log,"pi": np.pi,"e": np.e})

    plt.plot(x, y)
    plt.title(f"Graph of y = {funktion}")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.grid(True)


    plt.show()
else:
    print("\nOgiltigt val av miniräknare. Programmet avslutas.\n")
