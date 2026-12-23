#!/usr/bin/env python3
"""Ubah harga Hafsah di azmayra.com/hafsah: Rp229.000 -> Rp199.000 (bundle tetap Rp348.000)."""
import shutil, sys, time
p = sys.argv[1] if len(sys.argv) > 1 else '/var/www/azmayra-lp/site/hafsah.html'
s = open(p, encoding='utf-8').read()
if 'Rp229.000' not in s and 'Rp199.000' in s:
    print('SUDAH BERES: harga sudah Rp199.000, tidak ada yang diubah.'); sys.exit(0)
ubah = [('Rp229.000', 'Rp199.000'), ('Rp50.200', 'Rp80.200'), ('>Rp50rb<', '>Rp80rb<'), ('Hemat Rp60.000', 'Hemat Rp30.000')]
hilang = [a for a, b in ubah if a not in s]
if hilang:
    print('GAGAL, tidak ada yang diubah. Teks tidak ditemukan: ' + ', '.join(hilang)); sys.exit(1)
for a, b in ubah:
    print('%s -> %s (%d tempat)' % (a.strip('><'), b.strip('><'), s.count(a)))
    s = s.replace(a, b)
cadangan = p + '.bak-' + time.strftime('%Y%m%d-%H%M%S')
shutil.copy2(p, cadangan)
open(p, 'w', encoding='utf-8').write(s)
print('BERHASIL. Cadangan: ' + cadangan)
