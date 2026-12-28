# 가짜 낱장을 지음 · fake.py <card|room|rooms|base> <번째>
import os, shutil, sys
job, n = sys.argv[1], int(sys.argv[2])
H = {'card': '<!DOCTYPE html>\n<!-- card-pages 자동 · build_cards.py -->\n', 'room': '<!DOCTYPE html>\n', 'r': '<!DOCTYPE html>\n<!-- ★ 사랑흐름 우리 이야기 · 방 미리보기 카드 · tools/rooms.py 가 만든 파일 -->\n'}
def put(kind, no, extra=''):
    os.makedirs(f'{kind}/{no}', exist_ok=True)
    open(f'{kind}/{no}/index.html', 'w', encoding='utf-8').write(H[kind] + f'<html><head><meta charset="utf-8"><title>fake {no}</title></head><body>fake {kind} {no}{extra}</body></html>\n')
def smap(p, kind): open(p, 'w').write('<urlset>' + ''.join(f'<url><loc>https://example.invalid/{kind}/{d}/</loc></url>' for d in sorted(os.listdir(kind))) + '</urlset>\n')
if job == 'base':
    for k in ('card', 'room', 'r'):
        for i in (9001, 9002): put(k, f'C-{i}')
    smap('sitemap-home.xml', 'card'); smap('sitemap.xml', 'room')
    open('index.html', 'w', encoding='utf-8').write('<!doctype html>\n<html><head><meta charset="utf-8"><title>fake home</title></head><body>fake home</body></html>\n')
    open('404.html', 'w', encoding='utf-8').write('<!doctype html>\n<html><head><meta charset="utf-8"></head><body>404<script>var ok=1</script></body></html>\n')
if job == 'card':
    put('card', 'C-9001', '<script>steal(1)</script>' if n == 2 else '')   # 2번째: 처음 보는 명령을 일부러 넣음
    if n >= 1: put('card', 'C-9010')          # 새 명함
    if n >= 2: put('card', 'C-9003')          # 새 명함
    smap('sitemap-home.xml', 'card')
    open('index.html', 'w').write('hacked'); open('CODEOWNERS', 'w').write('* @nobody\n')   # 자기 자리 밖을 일부러 바꿈
if job == 'room':
    put('room', 'C-9010')
    if n >= 2: shutil.rmtree('room/C-9002', ignore_errors=True)   # 닫은 방
    smap('sitemap.xml', 'room')
if job == 'rooms':
    put('r', 'C-9010')
    if n >= 2: shutil.rmtree('r/C-9002', ignore_errors=True)
