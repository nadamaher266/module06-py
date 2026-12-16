#!/usr/bin/env python3


import sys

sentence = " ".join(sys.argv[1:])
if len(sentence) < 2:
    print("none")
else:
    for word in sys.argv[:0:-1]:
       print(word)





