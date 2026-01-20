'''
Script for solving CTF task of HTB.
Category: Reversing
Name: FlagCasino

PREREQUISITES: 
- Analyze casino ELF with GHIDRA
- Find 'check' memory address and retrieve all bytes.
- Convert bytes to little endian integers (HEX) (BYTE: 12 34 56 78 --> LITTLE ENDIAN: 0x78563412 )
- Pass INT-HEX_Little Endian values in "check" variable below. 
- Get that Flag! 
'''

import ctypes
import string

libc = ctypes.CDLL("libc.so.6")

check = [ # --> Remember to pass the correct values here
    0x244B28BE, 0x0AF77805, 0x110DFC17, 0x07AFC3A1,
    0x6AFEC533, 0x4ED659A2, 0x33C5D4B0, 0x286582B8,
    0x43383720, 0x055A14FC, 0x19195F9F, 0x43383720,
    0x63149380, 0x615AB299, 0x6AFEC533, 0x6C6FCFB8,
    0x43383720, 0x0F3DA237, 0x6AFEC533, 0x615AB299,
    0x286582B8, 0x055A14FC, 0x3AE44994, 0x06D7DFE9,
    0x4ED659A2, 0x0CCD4ACD, 0x57D8ED64, 0x615AB299, 0x22E9BC2A
]

flag = ""

for target in check:
    # For every printable character, convert it to unicode and use srand to create a pseudo-random number using a global state seed
    for c in string.printable:
        libc.srand(ord(c))
        # If reading from the seed matches target, then append the character to flag
        if libc.rand() == target:
            flag += c
            break

print("FLAG:", flag)
