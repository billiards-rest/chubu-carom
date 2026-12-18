"""docs/index.html から「大会運営（エントリー・組分け／運営依頼書・精算）」用の docs/unei.html を作る。
index.html を直したら毎回これを実行してから push する:  python3 tools/make_unei.py"""
import pathlib
d=pathlib.Path(__file__).resolve().parent.parent/'docs'
s=(d/'index.html').read_text(encoding='utf-8')
R=[('<html lang="ja" data-app="main">','<html lang="ja" data-app="unei">'),
   ('<title>NBA中部支部キャロム</title>','<title>NBA中部支部 大会運営</title>'),
   ('<link rel="apple-touch-icon" href="apple-touch-icon.png?v=2">','<link rel="apple-touch-icon" href="apple-touch-icon-unei.png?v=1">'),
   ('<link rel="icon" type="image/png" sizes="192x192" href="icon-192.png">','<link rel="icon" type="image/png" sizes="192x192" href="icon-192-unei.png">'),
   ('<meta name="apple-mobile-web-app-title" content="NBA中部キャロム">','<meta name="apple-mobile-web-app-title" content="中部 大会運営">'),
   ('<b>NBA中部支部キャロム</b>','<b>NBA中部支部 大会運営</b>'),
   ('<h2 style="text-align:center">NBA中部支部キャロム</h2>','<h2 style="text-align:center">NBA中部支部 大会運営</h2>')]
for a,b in R:
    assert s.count(a)==1,a
    s=s.replace(a,b)
(d/'unei.html').write_text(s,encoding='utf-8')
print('docs/unei.html を作りました')
