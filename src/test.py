import sys

basepath = "/"
if len(sys.argv) > 1:
    basepath = sys.argv[1]

print(f"{basepath}")
