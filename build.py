"""강의 목록 페이지 만들기. 강의를 더하려면 lectures.json 에 한 줄 넣고 python3 build.py."""
import html, json, os
H = os.path.dirname(os.path.abspath(__file__)); e = html.escape
L = sorted(json.load(open(os.path.join(H, "lectures.json"))), key=lambda x: x["date"], reverse=True)
def card(x):
    base = f"https://moomoogrange.github.io/{x['repo']}/"
    links = f'<a class="go" href="{base}">발표 화면</a>'
    if x.get("script"): links += f'<a href="{base}script.html">원고</a>'
    if x.get("practice"): links += f'<a href="{base}practice/">실습 안내</a>'
    y, m, d = x["date"].split("-")
    return f'''<article><time>{y}. {int(m)}. {int(d)}.</time><h2><a href="{base}">{e(x["title"])}</a></h2>
<p class="sub">{e(x["sub"])}</p><p class="where">{e(x["where"])}</p><nav>{links}</nav></article>'''
doc = f"""<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>강의 자료 · 박요셉 · 무무목장</title><style>
body{{margin:0;background:#F7F2E6;color:#24392D;font-family:Pretendard,-apple-system,"Apple SD Gothic Neo",sans-serif;word-break:keep-all}}
main{{max-width:860px;margin:0 auto;padding:56px 22px 90px}}
header h1{{font-size:34px;margin:0 0 8px;color:#2C6349}} header p{{margin:0;color:#4D6B5A;font-size:17px;line-height:1.7}}
article{{background:#fff;border:2px solid #D8E3CF;border-left:10px solid #43825E;border-radius:14px;padding:24px 28px;margin-top:22px}}
time{{font-size:15px;font-weight:700;color:#43825E}}
h2{{font-size:25px;margin:6px 0 6px;line-height:1.35}} h2 a{{color:#24392D;text-decoration:none}} h2 a:hover{{color:#2C6349;text-decoration:underline}}
.sub{{margin:0;font-size:17px;color:#24392D}} .where{{margin:6px 0 14px;font-size:15px;color:#4D6B5A}}
nav{{display:flex;gap:10px;flex-wrap:wrap}} nav a{{font-size:15px;padding:7px 14px;border-radius:20px;border:1.5px solid #43825E;color:#2C6349;text-decoration:none}}
nav a.go{{background:#43825E;color:#fff}} footer{{margin-top:40px;font-size:14px;color:#4D6B5A}} footer a{{color:#2C6349}}
</style></head><body><main><header><h1>강의 자료</h1><p>박요셉 · 무무목장 대표 · 한국초지협회 사무총장<br>발표 화면은 → ← 로 넘기고, N 을 누르면 원고가 나옵니다.</p></header>
{''.join(card(x) for x in L)}
<footer><a href="https://moomooranch.net">moomooranch.net</a> · <a href="https://choji.org">choji.org</a></footer></main></body></html>"""
open(os.path.join(H, "index.html"), "w").write(doc); print("index.html", len(L))
