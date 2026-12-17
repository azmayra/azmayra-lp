#!/usr/bin/env python3
# Menambah rute /hafsah dan /ghaida di blok azmayra.com pada Caddyfile. Aman: cadangan, validasi, batal otomatis.
import re, shutil, subprocess, sys
P = '/etc/caddy/Caddyfile'
B = P + '.sebelum-hafsah-ghaida'
s = open(P, encoding='utf-8').read()
if 'rewrite * /hafsah.html' in s:
    print('SUDAH ADA: rute hafsah sudah terpasang, tidak ada yang diubah.'); sys.exit(0)
m = re.search(r'(?m)^azmayra\.com \{', s)
if not m:
    print('GAGAL: blok azmayra.com tidak ditemukan. Tidak ada yang diubah.'); sys.exit(1)
f = re.compile(r'(?m)^([ \t]*)handle \{\n[ \t]*respond "Not found" 404').search(s, m.end())
if not f:
    print('GAGAL: baris "Not found" tidak ditemukan di blok azmayra.com. Tidak ada yang diubah.'); sys.exit(1)
ind = f.group(1)
def blok(n):
    return ('{i}handle /{n} {{\n{i}\theader Cache-Control "no-cache"\n{i}\trewrite * /{n}.html\n{i}\tfile_server\n{i}}}\n'
            '{i}handle /{n}/ {{\n{i}\tredir /{n} 301\n{i}}}\n').format(i=ind, n=n)
baru = s[:f.start()] + blok('hafsah') + blok('ghaida') + s[f.start():]
shutil.copy2(P, B)
open(P, 'w', encoding='utf-8').write(baru)
r = subprocess.run(['caddy', 'validate', '--config', P, '--adapter', 'caddyfile'], capture_output=True, text=True)
if r.returncode != 0:
    shutil.copy2(B, P)
    print('GAGAL validasi, Caddyfile DIKEMBALIKAN seperti semula.\n' + (r.stderr or r.stdout)[-600:]); sys.exit(1)
r = subprocess.run(['systemctl', 'reload', 'caddy'], capture_output=True, text=True)
if r.returncode != 0:
    shutil.copy2(B, P); subprocess.run(['systemctl', 'reload', 'caddy'])
    print('GAGAL reload, Caddyfile DIKEMBALIKAN.\n' + r.stderr[-400:]); sys.exit(1)
print('BERHASIL: rute /hafsah dan /ghaida terpasang. Cadangan: ' + B)
