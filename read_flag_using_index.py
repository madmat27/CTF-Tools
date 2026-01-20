"""
Script for solving CTF task of HTB.
Category: Miscellaneous
Name: Character
"""

from pwn import *

p = remote("94.237.49.88", 36586) # --> Use the IP and the PORT from the container running the challenge

flag = ""

for i in range(110): # --> Change the index from 110 to number of your choice
    p.recvuntil(b"Enter an index:") # --> Change the "Enter an index:" with the respective prompt
    p.sendline(str(i).encode())

    char = p.recvline().strip().decode()[-1]
    flag += char

    print(f"[{i}] -> {char}")

    if char == "}": # --> End of flag, so end of script! :-)
        break

print("\nFlag:", flag)