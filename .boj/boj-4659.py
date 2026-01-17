# boj-4659
import sys
read = sys.stdin.read
write = sys.stdout.write
msg = ["<%s> is acceptable.\n", "<%s> is not acceptable.\n"]
while 1:
    a = read().strip()
    if a == "end": break
    
    write(msg[0] % a)
"""
a
tv
ptoui
bontres
zoggax
wiinq
eep
houctuh
end
"""