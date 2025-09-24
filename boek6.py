import sys
import math
from math import log

def string_log(s):
    v = convert(s)
    return log(v)

def convert(s):
    try:
        return int(s)

    except (ValueError, TypeError) as e:
        print(f"Conversion error: {e}", file=sys.stderr)
        raise
        

