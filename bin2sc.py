#!/usr/bin/env python3
import sys

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print(f"usage: {sys.argv[0]} file.bin c|cs\n")
        sys.exit(0)
    
    if sys.argv[2] == "c":
        # for c shellcode
        shellcode = "\""
        ctr = 1
        maxlen = 15
        for b in open(sys.argv[1], "rb").read():
            shellcode += "\\x" + format(b, '02x')
            if ctr == maxlen:
                shellcode += "\" \n\""
                ctr = 0
            ctr += 1
        shellcode += "\""
        print(shellcode)
    else:
        # for cs shellcode
        shellcode = ""
        ctr = 1
        maxlen = 15
        
        for b in open(sys.argv[1], "rb").read():
            shellcode += "0x" + format(b, '02x') + ","
            if ctr == maxlen:
                shellcode += "\n"
                ctr = 0
            ctr += 1
        print(shellcode)