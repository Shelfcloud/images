#!/usr/bin/env python3.13
''' 
Dit progje centraliseert de foutenafhandeling, zodat je niet eindeloos in de defs hoeft te graven 
bij complexe datasystemen.
'''

''' Import block '''

import os
import sys
import traceback

''' Directory tracing'''

cwd = os.getcwd()
print(f"\n📂 Huidige werkdirectory: {cwd}")


def mainerror(error):
    try:
        error_type = type(error).__name__
        message = str(error)

        print(f"\nFout opgetreden: {error_type}", file=sys.stderr)
        print(f"Boodschap: {message}", file=sys.stderr)
        print("Traceback:", file=sys.stderr)
        traceback.print_tb(error.__traceback__, file=sys.stderr)

    except Exception as e:
        print("Fout tijdens foutafhandeling zelf!", file=sys.stderr)
        print(f"Type: {type(e).__name__}, Boodschap: {e}", file=sys.stderr)

    finally:
        print("Fout is afgehandeld en zichtbaar gemaakt.\n", file=sys.stderr)

def bereken(a, b):
    try:
        c = a / b
        print(f"De uitkomst is {c}")
        return c
    
    except Exception as error:
        mainerror(error)
        raise error  # Optioneel: doorgeven aan shell of hoger niveau

if __name__ == "__main__":
    a = eval(input(f"\nVoer een getal in voor a: "))
    b = eval(input(f"\nVoer een getal in voor b: "))
    bereken(a, b)
