#!/usr/bin/env python3
# Memasang azmayra.com/ghania-lari (file ghania-lari.html harus ada di folder yang sama).
import os, re, shutil, subprocess, sys, time
SITE = sys.argv[1] if len(sys.argv) > 1 else '/var/www/azmayra-lp/site'
P = sys.argv[2] if len(sys.argv) > 2 else '/etc/caddy/Caddyfile'
CAP = time.strftime('%Y%m%d-%H%M%S'); n = 'ghania-lari'
def stop(msg):
    print('GAGAL: ' + msg + '. Tidak ada yang diubah.'); sys.exit(1)
html = open(n + '.html', 'rb').read()
T = SITE + '/azm-lead-tracking.js'
t = open(T, encoding='utf-8').read(); tbaru = t
if "'ghania-lari'" not in t:
    kunci = "if(['ghaida'"
    if kunci not in t: stop('daftar produk di pelacak tidak ditemukan')
    tbaru = t.replace(kunci, "if(product==='ghania-lari')product='ghania';\n " + kunci, 1)
c = open(P, encoding='utf-8').read(); cbaru = c
if 'rewrite * /ghania-lari.html' not in c:
    m = re.search(r'(?m)^azmayra\.com \{', c)
    if not m: stop('blok azmayra.com tidak ditemukan')
    f = re.compile(r'(?m)^([ \t]*)handle \{\n[ \t]*respond "Not found" 404').search(c, m.end())
    if not f: stop('baris "Not found" tidak ditemukan di Caddyfile')
    i = f.group(1)
    blok = (f'{i}handle /{n} {{\n{i}\theader Cache-Control "no-cache"\n{i}\trewrite * /{n}.html\n{i}\tfile_server\n{i}}}\n'
            f'{i}handle /{n}/ {{\n{i}\tredir /{n} 301\n{i}}}\n')
    cbaru = c[:f.start()] + blok + c[f.start():]
d = SITE + '/' + n + '.html'
if os.path.exists(d): shutil.copy2(d, d + '.bak-' + CAP)
open(d, 'wb').write(html); os.chmod(d, 0o644); print('OK: halaman ghania-lari.html disalin')
if tbaru != t:
    shutil.copy2(T, T + '.bak-' + CAP); open(T, 'w', encoding='utf-8').write(tbaru); print('OK: pelacak iklan diperbarui')
if cbaru != c:
    B = P + '.bak-' + CAP
    shutil.copy2(P, B); open(P, 'w', encoding='utf-8').write(cbaru)
    for cmd in (['caddy', 'validate', '--config', P, '--adapter', 'caddyfile'], ['systemctl', 'reload', 'caddy']):
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode != 0:
            shutil.copy2(B, P); subprocess.run(['systemctl', 'reload', 'caddy'])
            print('GAGAL memasang alamat, Caddyfile DIKEMBALIKAN.\n' + (r.stderr or r.stdout)[-500:]); sys.exit(1)
    print('OK: alamat /ghania-lari terpasang')
print('BERHASIL: https://azmayra.com/ghania-lari')
