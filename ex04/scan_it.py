#!/usr/bin/env python3
import re
import sys

if len(sys.argv) != 3:
    print("none")
    sys.exit(0)

keyword = sys.argv[1]
text = sys.argv[2]

if not keyword:
    print("none")
    sys.exit(0)

matches = re.findall(re.escape(keyword), text)

if not matches:
    print("none")
else:
    print(len(matches))
