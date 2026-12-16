#!/usr/bin/env python3

import sys
import re

if len(sys.argv) < 3:
    print("none")
else:
    words = re.findall(r'\b[tT]\w*', sys.argv[2])
    print(len(words))