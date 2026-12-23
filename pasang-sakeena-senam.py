#!/usr/bin/env python3
# Membuat halaman azmayra.com/sakeena-senam dari sakeena.html yang tayang. sakeena.html tidak diubah.
import re, shutil, subprocess, sys, time
SITE = sys.argv[1] if len(sys.argv) > 1 else '/var/www/azmayra-lp/site'
P = sys.argv[2] if len(sys.argv) > 2 else '/etc/caddy/Caddyfile'
CAP = time.strftime('%Y%m%d-%H%M%S')
def stop(msg):
    print('GAGAL: ' + msg + '. Tidak ada yang diubah.'); sys.exit(1)
s = open(SITE + '/sakeena.html', encoding='utf-8').read()
def r(a,b,n=1):
    global s
    if a not in s: stop('teks sakeena.html tidak cocok: '+a[:60])
    s=s.replace(a,b) if n==0 else s.replace(a,b,n)
r('<title>Sakeena Set — Azmayra | Setelan Tunik &amp; Kulot Muslimah Busui Friendly</title>','<title>Sakeena Set untuk Senam — Azmayra</title>')
r('<h1>Move Strong, Stay Modest.</h1>','<h1>Gerak bebas saat senam, aurat tetap terjaga.</h1>')
r('Sakeena Set: tunik dan kulot berbahan Flexilon yang longgar, rapi, dan siap menemani aktivitasmu, dari olahraga sampai nongkrong cantik bareng bestie.',
  'Sakeena Set: tunik longgar dan kulot berbahan Flexilon yang lentur, untuk senam dan aerobik bareng teman.')
r('<h2>Dirancang untuk kamu yang AKTIF.</h2>','<h2>Dibuat untuk ikut bergerak.</h2>')
s=re.sub(r'<p class="lead">Setiap detail Sakeena menjawab.*?</p>','<p class="lead">Angkat tangan, melangkah, memutar badan: ini detail Sakeena yang membantu selama senam.</p>',s,count=1)
r('Lengan tidak melorot saat berolahraga atau beraktivitas,','Lengan tidak melorot saat tangan diangkat waktu senam,')
r('ADJUSTABLE MANSET','Manset lengan bisa diatur.')
r('Ruang gerak ekstra dan tidak mengencangkan bagian pinggul.','Ruang gerak ekstra untuk melangkah, tanpa mengencangkan pinggul.')
r('Dari lapangan sampai nongkrong.','Selesai senam, tetap rapi.')
r('Siap bergerak bebas, tetap terjaga.','Senam berikutnya, pakai Sakeena.')
# FAQ senam paling atas
faq=re.search(r'<details[^>]*>\s*<summary>Bisa untuk olahraga\?.*?</details>\s*',s,re.S)
if not faq: stop('FAQ olahraga tidak ditemukan')
block=faq.group(0).replace('Bisa untuk olahraga?','Bisa untuk senam atau aerobik?')
s=s[:faq.start()]+s[faq.end():]
m=re.search(r'<details[^>]*>\s*<summary>Warna apa',s); if not m: stop('FAQ warna tidak ditemukan')
s=s[:m.start()]+block+s[m.start():]
# tema Dusty Pink terang
theme='''<style id="tema-senam">
:root{--ink:#4A1F2D;--ink2:#6B3345;--stone:#F6DEE0;--paper:#FFF8F7;--text:#3A2229;--mute:#80626A;--pink:#B4546A;--pink-d:#9C4258;--lav:#B4546A}
.btn{color:#fff}.btn:hover{background:#9C4258}
.top{background:rgba(255,248,247,.95);color:var(--ink);border-bottom:1px solid #efd3d6}.logo{color:var(--ink)}
.hero{background:linear-gradient(160deg,#FBE4E6,#F1C5CA);color:var(--ink)}
.hero p{color:#5d3440}.hero .note{color:#7a4a56}
.strip{background:#B4546A;color:#fff;border:0}.strip ul{background:rgba(255,255,255,.25)}.strip li{background:#B4546A}
.pick{background:#4A1F2D}
.sw button[aria-pressed=true],.sz button[aria-pressed=true]{border-color:#F1C5CA;background:rgba(241,197,202,.18)}
</style>
</head>'''
r('</head>',theme)

# pelacak iklan: sakeena-senam dicatat sebagai Sakeena
T = SITE + '/azm-lead-tracking.js'
t = open(T, encoding='utf-8').read()
tbaru = t
if "'sakeena-senam'" not in t:
    kunci = "product==='sakeena-bs'||"
    if kunci not in t: stop('baris varian Sakeena di pelacak tidak ditemukan')
    tbaru = t.replace(kunci, "product==='sakeena-senam'||" + kunci, 1)
# rute Caddy
c = open(P, encoding='utf-8').read()
cbaru = c
if 'rewrite * /sakeena-senam.html' not in c:
    m = re.search(r'(?m)^azmayra\.com \{', c)
    if not m: stop('blok azmayra.com tidak ditemukan')
    f = re.compile(r'(?m)^([ \t]*)handle \{\n[ \t]*respond "Not found" 404').search(c, m.end())
    if not f: stop('baris "Not found" tidak ditemukan di Caddyfile')
    i = f.group(1); n = 'sakeena-senam'
    blok = (f'{i}handle /{n} {{\n{i}\theader Cache-Control "no-cache"\n{i}\trewrite * /{n}.html\n{i}\tfile_server\n{i}}}\n'
            f'{i}handle /{n}/ {{\n{i}\tredir /{n} 301\n{i}}}\n')
    cbaru = c[:f.start()] + blok + c[f.start():]

open(SITE + '/sakeena-senam.html', 'w', encoding='utf-8').write(s)
print('OK: halaman sakeena-senam.html dibuat')
if tbaru != t:
    shutil.copy2(T, T + '.bak-' + CAP); open(T, 'w', encoding='utf-8').write(tbaru)
    print('OK: pelacak iklan diperbarui')
if cbaru != c:
    B = P + '.bak-' + CAP
    shutil.copy2(P, B); open(P, 'w', encoding='utf-8').write(cbaru)
    for cmd in (['caddy', 'validate', '--config', P, '--adapter', 'caddyfile'], ['systemctl', 'reload', 'caddy']):
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode != 0:
            shutil.copy2(B, P); subprocess.run(['systemctl', 'reload', 'caddy'])
            print('GAGAL memasang alamat, Caddyfile DIKEMBALIKAN.\n' + (r.stderr or r.stdout)[-500:]); sys.exit(1)
    print('OK: alamat /sakeena-senam terpasang')
print('BERHASIL: https://azmayra.com/sakeena-senam')
