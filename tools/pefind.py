import struct, sys
# usage: pefind.py EXE VALUE  -> every virtual address whose dword is VALUE (hex)
exe, val = sys.argv[1], int(sys.argv[2], 16)
d = open(exe, 'rb').read()
pe = struct.unpack_from('<I', d, 0x3C)[0]
nsec = struct.unpack_from('<H', d, pe + 6)[0]
optsz = struct.unpack_from('<H', d, pe + 20)[0]
base = struct.unpack_from('<I', d, pe + 24 + 28)[0]
sec = pe + 24 + optsz
needle = struct.pack('<I', val)
for i in range(nsec):
    name, vsz, vaddr, rsz, raddr = struct.unpack_from('<8sIIII', d, sec + 40 * i)
    blob = d[raddr:raddr + rsz]
    at = blob.find(needle)
    while at >= 0:
        print('%08X %s' % (base + vaddr + at, name.rstrip(b'\0').decode()))
        at = blob.find(needle, at + 1)
