#!/usr/bin/env python3
"""kb-unbit: convert kilobits/kilobytes to bits.

Usage:
  python kb_unbit.py 4        # assumes 4 kilobits -> 4000 bits
  python kb_unbit.py 4kb      # explicit kilobits -> 4000 bits
  python kb_unbit.py 4kib     # kibibits -> 4096 bits
  python kb_unbit.py 4kB      # kilobytes -> 32768 bits (4*1024*8)
  python kb_unbit.py 4KiB     # kibibytes -> 32768 bits (4*1024*8)
  python kb_unbit.py 4 --binary  # same as 4kib
"""

import argparse
import re

UNIT_MAP = {
    'kb': ('decimal', 'bit', 1000),
    'kib': ('binary', 'bit', 1024),
    'kB': ('decimal', 'byte', 1000),
    'kibB': ('binary', 'byte', 1024),
    'kibibyte': ('binary', 'byte', 1024),
    'kilobyte': ('decimal', 'byte', 1000),
    'kilobit': ('decimal', 'bit', 1000),
    'kibibit': ('binary', 'bit', 1024),
}


def parse_input(value: str):
    value = value.strip()
    match = re.fullmatch(r"([0-9]+(?:\.[0-9]+)?)\s*([a-zA-Z]+)?", value)
    if not match:
        raise ValueError(f"Invalid value '{value}'")

    amount = float(match.group(1))
    unit = match.group(2) or 'kb'
    unit = unit.lower()

    if unit == 'kb' and value.endswith('kb'):
        # explicit kilobit
        unit = 'kb'

    if unit in ('k', 'kbit'):
        unit = 'kb'
    elif unit in ('kib', 'kibit'):
        unit = 'kib'
    elif unit in ('kbps',):
        unit = 'kb'
    elif unit in ('kb/s',):
        unit = 'kb'
    elif unit in ('kb', 'kib', 'kb', 'kib'):
        pass

    if unit in ('kb', 'kib', 'kB', 'kibB', 'kibibyte', 'kilobyte', 'kilobit', 'kibibit'):
        # no change
        pass
    else:
        raise ValueError(f"Unsupported unit '{unit}'")

    if unit in UNIT_MAP:
        semantic, base, factor = UNIT_MAP[unit]
    else:
        raise ValueError(f"Unsupported unit '{unit}'")

    bits = amount * factor * (8 if base == 'byte' else 1)
    return bits


def main():
    parser = argparse.ArgumentParser(description='Convert kilobits/kilobytes to bits for kb-unbit usage')
    parser.add_argument('value', help='Input value (e.g. 4, 4kb, 4kib, 4kB, 4KiB)')
    parser.add_argument('--binary', action='store_true', help='Treat kb as kib (1024) instead of decimal (1000)')

    args = parser.parse_args()

    bits = parse_input(args.value)
    if args.binary:
        # force binary kib if input is bare number or kb
        match = re.fullmatch(r"([0-9]+(?:\.[0-9]+)?)\s*([a-zA-Z]+)?", args.value.strip())
        if match and (match.group(2) is None or match.group(2).lower() in ('kb', 'k')):
            bits = float(match.group(1)) * 1024

    print(int(bits) if bits.is_integer() else bits)


if __name__ == '__main__':
    main()
