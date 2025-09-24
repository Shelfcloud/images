#!/usr/bin/env python3

''' Dit eenvoudige proggie toont het gebruik van een dictionary. '''

import time


''' Progstructuurtje zonder def '''

weekmenu = {
    "maandag": "patat met frikandel",
    "dinsdag": "rotti met kip",
    "woensdag": "macDonalds, KFC of Burger King",
    "donderdag": "Kapsalon met döner",
    "vrijdag": "pizza calzone en pasta met kaas ala Eros Ramazotti",
    "zaterdag": "gewoon brood",
    "zondag": "pannenkoeken",
}

dag = input(f"\nKies de dag uit wat we eten (maandag, dinsdag, woensdag, donderdag, vrijdag, zaterdag of zondag): ")
# while dag.lower() not in weekmenu.keys(): (uitgeschakeld)
    # dag = input("Dat is geen geldige dag. Kies een dag van de week: ").lower() (uitgeschakeld)

print(f"\nNu is de grote vraag...\n")
time.sleep(3)
print("Wat eten we vandaag?")
time.sleep(3)
try:
    print(f"\nOp {dag} eten we {weekmenu[dag.lower()]}.")

except KeyError as error:
    print("Er is iets misgegaan, probeer het opnieuw.\n")
    raise ValueError("Fout in de dag-naam als string waardenaam voor key, deze bestaat niet.\n") from error

except TypeError as error:
    print("Er is iets misgegaan, probeer het opnieuw.\n")
    raise TypeError("Fout in de dag-naam, het type is geen keystring.\n") from error

except AttributeError as error:
    print("Er is iets misgegaan, probeer het opnieuw.\n")
    raise AttributeError("Fout in de dag-naam, het attribuut is waarschijnlijk een lijst.\n") from error

finally:
    print("Tot ziens!\n")
