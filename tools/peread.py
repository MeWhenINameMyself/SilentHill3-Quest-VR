import struct, sys
# usage: peread.py EXE VA COUNT  -> COUNT dwords at virtual address VA
exe, va, n = sys.argv[1], int(sys.argv[2], 16), int(sys.argv[3])
d = open(exe, 'rb').read()
pe = struct.unpack_from('<I', d, 0x3C)[0]
nsec = struct.unpack_from('<H', d, pe + 6)[0]
optsz = struct.unpack_from('<H', d, pe + 20)[0]
base = struct.unpack_from('<I', d, pe + 24 + 28)[0]
sec = pe + 24 + optsz
for i in range(nsec):
    name, vsz, vaddr, rsz, raddr = struct.unpack_from('<8sIIII', d, sec + 40 * i)
    rva = va - base
    if vaddr <= rva < vaddr + max(vsz, rsz):
        off = raddr + rva - vaddr
        print(' '.join('%08X' % struct.unpack_from('<I', d, off + 4 * k)[0] for k in range(n)))
        break
