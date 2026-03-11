#!/usr/bin/env python3
"""swatch - Terminal color swatch display. Zero deps."""
import sys
def main():
    if "--256" in sys.argv:
        for i in range(256):
            sys.stdout.write(f"\033[48;5;{i}m {i:>3d} \033[0m")
            if (i+1)%16==0:print()
    else:
        for i in range(8):sys.stdout.write(f"\033[4{i}m  {i}  \033[0m")
        print()
        for i in range(8):sys.stdout.write(f"\033[10{i}m  {i+8} \033[0m")
        print()
if __name__=="__main__":main()
