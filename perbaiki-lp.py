#!/usr/bin/env python3
"""Perbaiki teks LP azmayra.com (Sakeena, Ghaida, Hafsah) langsung di VPS.
Semua teks lama dicek dulu; kalau ada yang tidak cocok, halaman itu tidak disentuh. Cadangan dibuat."""
import os, re, shutil, sys, time

DIR = sys.argv[1] if len(sys.argv) > 1 else '/var/www/azmayra-lp/site'
TAG = '<script src="/azm-lead-tracking.js" defer></script>'

UBAH = {
 'sakeena.html': [
  ('jadi admin bisa langsung cek stok.', 'jadi admin bisa langsung mencatat PO-mu.'),
  ('Cek ketersediaan stok warna pilihanmu lewat WhatsApp.', 'Semua warna bisa dipesan lewat sistem PO via WhatsApp.'),
  ('Pilih warna favoritmu dan cek stok sekarang.', 'Pilih warna favoritmu dan ikut PO sekarang.'),
 ],
 'ghaida.html': [
  ('<span>Tanya stok via WA</span>', '<span>PO via WA</span>'),
  ('COD tersedia · Respons cepat · Tanya stok dulu', 'COD tersedia · Respons cepat · Sistem PO 7–10 hari'),
  ('Sebelum order, mohon tanyakan stok warna & ukuran terlebih dahulu.', 'Pesanan dibuat dengan sistem PO (proses 7–10 hari).'),
  ('Cek Stok & Harga via WA</a>', 'Tanya Harga & PO via WA</a>'),
  ('tanyakan stok warna & ukuran via WA dulu ya.', 'pesanan dibuat dengan sistem PO (proses 7–10 hari).'),
 ],
 'hafsah.html': [
  ('Cek Stok & Harga via WA', 'Tanya Harga & PO via WA'),
  ('tanyakan stok warna & ukuran via WA.', 'pesanan dibuat dengan sistem PO (proses 7–10 hari).'),
  ('Stok terbatas · Tanyakan stok via WhatsApp', 'Sistem PO · proses pembuatan 7–10 hari'),
  ('Mohon%20info%20stok%20warna%20dan%20ukuran%20yang%20tersedia.', 'Boleh%20info%20detail%20%26%20estimasi%20pengirimannya%3F'),
  ('foto menyusul, tanya stok via WA', 'foto menyusul'),
 ],
}

def foto_ghaida(s):
    """Ganti foto rak lama (masih ada Khaki) di slide atas, dan hapus dari galeri."""
    slide = re.search(r'(<div class="hero-slide"><img src=")(data:image/[^"]+)(" alt="Ghaida Skirt 3 warna[^"]*")', s)
    rak = re.search(r'var _fx0="(data:image/[^"]+)"', s)
    lain = re.search(r'var _fx6="(data:image/[^"]+)"', s)
    galeri = re.search(r'\n[ \t]*\{src:_fx0,[^\n]*\},', s)
    if not (slide and rak and lain and galeri) or slide.group(2) != rak.group(1):
        return None
    s = s.replace(galeri.group(0), '', 1)
    return s.replace(slide.group(0), slide.group(1) + lain.group(1) + '" alt="Ghaida Skirt dipakai outdoor"', 1)

stamp = time.strftime('%Y%m%d-%H%M%S')
gagal = False
for nama, daftar in UBAH.items():
    p = os.path.join(DIR, nama)
    asli = s = open(p, encoding='utf-8').read()
    hilang = [a for a, b in daftar if a not in s and b not in s]
    for a, b in daftar:
        s = s.replace(a, b)
    if nama == 'ghaida.html' and 'alt="Ghaida Skirt dipakai outdoor"' not in s:
        hasil = foto_ghaida(s)
        if hasil is None:
            hilang.append('foto rak lama')
        else:
            s = hasil
    if 'azm-lead-tracking.js' not in s:
        if '</body>' in s:
            s = s.replace('</body>', TAG + '</body>', 1)
            print(nama + ': pelacak iklan sebelumnya BELUM ada, sekarang ditambahkan.')
        else:
            hilang.append('</body>')
    if hilang:
        gagal = True
        print('DILEWATI ' + nama + ' (isi tidak cocok, tidak diubah): ' + '; '.join(x[:40] for x in hilang))
        continue
    if s == asli:
        print('SUDAH BERES ' + nama + ', tidak ada yang diubah.')
        continue
    shutil.copy2(p, p + '.bak-' + stamp)
    with open(p, 'w', encoding='utf-8') as f:
        f.write(s)
    print('BERHASIL ' + nama + ' (cadangan: ' + nama + '.bak-' + stamp + ')')
sys.exit(1 if gagal else 0)
