# 프로필 README용 SVG 생성: python3 scripts/gen_profile.py (이미지로 삽입되므로 스크립트·외부 글꼴 없이 CSS/SMIL만 사용)
import pathlib
OUT = pathlib.Path(__file__).resolve().parent.parent / 'assets'
F = "-apple-system,BlinkMacSystemFont,'SF Pro Display','Pretendard','Apple SD Gothic Neo','Segoe UI','Malgun Gothic','Noto Sans KR',sans-serif"
RM = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"
LAV, MID, SSAFY = '#c4b5fd', '#8fa4f8', '#3396f4'   # 연보라 → 싸피블루
LAV_D = '#9f86f7'  # 밝은 배경용 진한 연보라
def TG(lav=LAV, gid='tg', extra=''):
    return f'<linearGradient id="{gid}" {extra or 'x1="0" x2="1" y1="0" y2="0"'}><stop offset="0" stop-color="{lav}"/><stop offset="1" stop-color="{SSAFY}"/></linearGradient>'

THEMES = {
  'dark':  dict(bg='#000000', fg='#f5f5f7', sub='#a1a1a6', line='#ffffff', lo='.10', orb='.85', card='#161617', card2='#1d1d1f'),
  'light': dict(bg='#f5f5f7', fg='#1d1d1f', sub='#6e6e73', line='#000000', lo='.08', orb='.50', card='#f5f5f7', card2='#ffffff'),
}

def orb(i, c, o):
    return f'<radialGradient id="g{i}"><stop offset="0" stop-color="{c}" stop-opacity="{o}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>'

def aurora(t):
    T = THEMES[t]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 400" width="1200" height="400" role="img" aria-label="Choe HyeongSoo — AI Engineer · Product Manager">
<defs>
<clipPath id="r"><rect width="1200" height="400" rx="32"/></clipPath>
{orb(1,LAV,T['orb'])}{orb(2,MID,T['orb'])}{orb(3,SSAFY,T['orb'])}
{TG(LAV if t=='dark' else LAV_D)}
</defs>
<style>
text{{font-family:{F}}}
.o1{{animation:d1 17s ease-in-out infinite alternate}}
.o2{{animation:d2 21s ease-in-out infinite alternate}}
.o3{{animation:d3 19s ease-in-out infinite alternate}}
@keyframes d1{{from{{transform:translate(-60px,10px)}}to{{transform:translate(200px,-36px)}}}}
@keyframes d2{{from{{transform:translate(90px,0)}}to{{transform:translate(-150px,-44px)}}}}
@keyframes d3{{from{{transform:translate(60px,-20px)}}to{{transform:translate(-220px,14px)}}}}
.up{{animation:up 1.2s cubic-bezier(.2,.7,.2,1) backwards}}
.a2{{animation-delay:.18s}}.a3{{animation-delay:.36s}}
@keyframes up{{from{{opacity:0;transform:translateY(20px)}}to{{opacity:1;transform:translateY(0)}}}}
{RM}
</style>
<g clip-path="url(#r)">
<rect width="1200" height="400" fill="{T['bg']}"/>
<ellipse class="o1" cx="280" cy="455" rx="430" ry="215" fill="url(#g1)"/>
<ellipse class="o2" cx="620" cy="490" rx="470" ry="235" fill="url(#g2)"/>
<ellipse class="o3" cx="980" cy="455" rx="410" ry="210" fill="url(#g3)"/>
<text class="up" x="600" y="112" text-anchor="middle" font-size="15" font-weight="600" letter-spacing="5" fill="url(#tg)">AI ENGINEER  ·  PRODUCT MANAGER</text>
<text class="up a2" x="600" y="204" text-anchor="middle" font-size="92" font-weight="700" letter-spacing="-3.5" fill="{T['fg']}">Choe HyeongSoo</text>
<text class="up a3" x="600" y="256" text-anchor="middle" font-size="25" font-weight="500" letter-spacing="-.4" fill="{T['sub']}">모델에서 멈추지 않고, 제품까지.</text>
</g>
<rect x=".5" y=".5" width="1199" height="399" rx="31.5" fill="none" stroke="{T['line']}" stroke-opacity="{T['lo']}"/>
</svg>
'''

def swap():
    lines = [
      ('Signal · Vision · LLM', ' — 데이터에서 모델까지'),
      ('RAG · VLM', ' 기반 AI 서비스 설계와 서빙'),
      ('6인 · 5파트', ' 팀의 기획 · 일정 · 릴리즈 리드'),
      ('모델 성능', '을 사용자 경험으로 번역합니다'),
    ]
    n, per = len(lines), 3.5
    body = ''.join(
      f'<text class="l" style="animation-delay:{i*per}s" x="600" y="52" text-anchor="middle" font-size="30" font-weight="600" letter-spacing="-.6" fill="#86868b"><tspan fill="url(#tg)">{a}</tspan>{b}</text>'
      for i,(a,b) in enumerate(lines))
    p = 100/n
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 84" width="1200" height="84" role="img" aria-label="AI Engineer · Product Manager">
<defs>{TG(LAV_D, extra='gradientUnits="userSpaceOnUse" x1="300" x2="900" y1="0" y2="0"')}</defs>
<style>
text{{font-family:{F}}}
.l{{opacity:0;animation:sw {n*per}s cubic-bezier(.2,.7,.2,1) infinite}}
.l:first-of-type{{opacity:1}}
@keyframes sw{{0%{{opacity:0;transform:translateY(22px)}}{p*.16:.2f}%{{opacity:1;transform:translateY(0)}}{p*.84:.2f}%{{opacity:1;transform:translateY(0)}}{p:.2f}%{{opacity:0;transform:translateY(-22px)}}100%{{opacity:0;transform:translateY(-22px)}}}}
@media (prefers-reduced-motion:reduce){{.l{{animation:none}}}}
</style>
{body}
</svg>
'''

CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'

def measure(t, fs, wt):
    import subprocess, tempfile, html, re, os
    if not os.path.exists(CHROME):
        return None
    doc = f'''<svg xmlns="http://www.w3.org/2000/svg"><text id="t" font-size="{fs}" font-weight="{wt}" style="font-family:{F}">{html.escape(t)}</text></svg>
<script>document.title='W'+document.getElementById('t').getComputedTextLength()</script>'''
    with tempfile.NamedTemporaryFile('w', suffix='.html', delete=False) as f:
        f.write(doc)
    out = subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--dump-dom', 'file://' + f.name], capture_output=True, text=True).stdout
    os.unlink(f.name)
    m = re.search(r'<title>W([\d.]+)</title>', out)
    return round(float(m.group(1))) if m else None

def flow():
    # 두 줄 흐름: 윗줄 AI(왼쪽으로), 아랫줄 PM(오른쪽으로). 애니메이션이 멈춰도 x=0부터 글자가 보인다
    sep = '   ·   '
    r1 = ['Signal · Sensor Deep Learning', 'UWB NLoS/LoS', 'Indoor Positioning', 'Hybrid RAG', 'LLM', 'VLM', 'SAM3', 'Qwen3-VL', 'FLUX.2', 'PyTorch', 'FastAPI', 'Spark', 'Kafka']
    r2 = ['Product Manager', '6인 · 5파트 팀 리드', '기능 명세', '인수 조건', 'Jira 스프린트', '매주 금요일 릴리즈', 'Git · Jira · 문서 컨벤션', '파트 간 인터페이스 조율']
    def wid(t, fs, wt):  # 실제 폭을 Chrome으로 재서 textLength로 고정 → 이음매 없이 반복. Chrome이 없으면 추정
        return measure(t, fs, wt) or round(sum(fs * (0.88 if ord(c) > 0x3000 else 0.55 if c != ' ' else 0.27) for c in t))
    def row(cls, y, items, fill, wt, fs, dur, rev):
        txt = sep.join(items) + sep
        W = wid(txt, fs, wt)
        a, b = (f'-{W}px', '0') if rev else ('0', f'-{W}px')
        g = f'<g class="{cls}"><text x="0" y="{y}" textLength="{W}" font-size="{fs}" font-weight="{wt}" fill="{fill}">{txt}</text><text x="{W}" y="{y}" textLength="{W}" font-size="{fs}" font-weight="{wt}" fill="{fill}">{txt}</text></g>'
        css = f'.{cls}{{animation:{cls}k {dur}s linear infinite}}@keyframes {cls}k{{from{{transform:translateX({a})}}to{{transform:translateX({b})}}}}'
        return g, css, W
    g1, c1, W1 = row('ra', 40, r1, 'url(#tg)', 600, 24, 48, False)
    g2, c2, _ = row('rb', 88, r2, '#86868b', 500, 22, 56, True)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 108" width="1200" height="108" role="img" aria-label="AI Engineer · Product Manager keywords">
<defs>
{TG(LAV_D, extra=f'gradientUnits="userSpaceOnUse" x1="0" x2="{W1//2}" y1="0" y2="0" spreadMethod="reflect"')}
<linearGradient id="mk" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".12" stop-color="#fff"/><stop offset=".88" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<mask id="m" maskUnits="userSpaceOnUse" x="0" y="0" width="1200" height="108"><rect width="1200" height="108" fill="url(#mk)"/></mask>
</defs>
<style>
text{{font-family:{F}}}
{c1}
{c2}
{RM}
</style>
<g mask="url(#m)">
{g1}
{g2}
</g>
</svg>
'''

def cover(name, kicker, tags, ac):
    # Featured 카드용 16:9 커버 (SSAPLASH play.gif 800x450과 같은 비율, 다크 고정)
    a, b = ac
    chips, x = '', 56
    for t in tags:
        w = 40 + sum(26 if ord(c) > 0x3000 else 16 for c in t)
        chips += f'<rect x="{x}" y="300" width="{w}" height="56" rx="28" fill="#ffffff" fill-opacity=".07" stroke="#ffffff" stroke-opacity=".14"/><text x="{x + w/2}" y="337" text-anchor="middle" font-size="26" font-weight="500" fill="#d2d2d7">{t}</text>'
        x += w + 14
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 450" width="800" height="450" role="img" aria-label="{name} — {kicker}">
<defs>
<clipPath id="r"><rect width="800" height="450" rx="24"/></clipPath>
{orb(1, a, '.80')}{orb(2, b, '.75')}
<linearGradient id="tg" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>
</defs>
<style>
text{{font-family:{F}}}
.o1{{animation:d1 15s ease-in-out infinite alternate}}
.o2{{animation:d2 19s ease-in-out infinite alternate}}
@keyframes d1{{from{{transform:translate(-40px,0)}}to{{transform:translate(120px,-24px)}}}}
@keyframes d2{{from{{transform:translate(40px,0)}}to{{transform:translate(-120px,-20px)}}}}
{RM}
</style>
<g clip-path="url(#r)">
<rect width="800" height="450" fill="#000000"/>
<ellipse class="o1" cx="240" cy="520" rx="380" ry="200" fill="url(#g1)"/>
<ellipse class="o2" cx="600" cy="540" rx="380" ry="210" fill="url(#g2)"/>
<text x="56" y="112" font-size="26" font-weight="700" letter-spacing="3" fill="url(#tg)">{kicker}</text>
<text x="50" y="230" font-size="112" font-weight="700" letter-spacing="-3" fill="#f5f5f7">{name}</text>
{chips}
</g>
<rect x=".5" y=".5" width="799" height="449" rx="23.5" fill="none" stroke="#ffffff" stroke-opacity=".10"/>
</svg>
'''

# Featured Projects 표의 역할 배지. Tech Stack의 shields flat-square 배지와 같은 모양(높이 20, 11px)으로 만든다.
# shields는 한글 폭을 Verdana 기준으로 잡아 자간이 벌어지므로, 실제 글자 폭을 재서 직접 그린다
BF = "Verdana,Geneva,'DejaVu Sans','Apple SD Gothic Neo','Malgun Gothic','Noto Sans KR',sans-serif"
LEAD, PART = '#7c5ce6', SSAFY   # 리드 역할은 보라, 담당 파트는 싸피블루
ROLES = {
  'pm': ('PM(팀장)', LEAD), 'lead': ('팀장', LEAD), 'first-author': ('제1저자', LEAD),
  'frontend': ('Frontend', PART), 'ai': ('AI', PART), 'ai-data': ('AI/Data', PART), 'fullstack': ('Full-stack', PART),
}
def role(label, color):
    import html
    global F
    keep, F = F, BF
    w = measure(label, 11, 400) or round(len(label) * 7.5)
    F = keep
    W = w + 16   # 좌우 6px + 다른 OS 글꼴 폭 차이를 위한 여유
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} 20" width="{W}" height="20" role="img" aria-label="{html.escape(label)}">
<rect width="{W}" height="20" fill="{color}"/>
<text x="{W/2}" y="14" text-anchor="middle" font-size="11" fill="#fff" style="font-family:{BF};text-rendering:geometricPrecision">{html.escape(label)}</text>
</svg>
'''

# Featured Projects 표의 프로젝트명. GitHub README는 글자 크기를 못 키우므로 이모지 + 18px 워드마크 SVG로 그린다.
# 글자색은 GitHub 본문색(다크 화면용 흰색 / 라이트 화면용 검정) 두 벌. README에서는 링크 주소 끝의
# #gh-dark-mode-only / #gh-light-mode-only로 테마에 맞는 쪽만 보이게 한다(<picture>는 링크 안에서 깨진다).
# textLength로 폭을 고정해 다른 OS 글꼴에서도 잘리지 않는다.
# 이름이 긴 UWB NLoS/LoS Classification은 두 줄(-2는 이모지 없이 같은 들여쓰기)로 나눈다
NAME_X = 26   # 이모지 자리. 글자는 항상 여기서 시작한다
NAME_FG = {'dark': '#f0f6fc', 'light': '#1f2328'}
NAMES = {
  'ssaplash': ('🥁', 'SSAPLASH'), 'vintib': ('🧥', 'Vintib'), 'devbridge': ('🌉', 'DevBridge AX'), 'sumgil': ('🚇', '숨길 · SUMGIL'),
  'kamp': ('🏭', 'KAMP 제조 AI 경진대회'), 'uwb-nlos': ('📡', 'UWB NLoS/LoS'), 'uwb-nlos-2': ('', 'Classification'),
  'uwb-ips': ('📍', 'UWB Indoor Positioning'),
}
def name(emoji, label, fg, fs=18):
    import html
    w = measure(label, fs, 700) or round(sum(fs * (0.9 if ord(c) > 0x3000 else 0.6 if c != ' ' else 0.27) for c in label))
    W = NAME_X + w + 4
    aria = html.escape(f'{emoji} {label}'.strip())
    em = f'<text x="1" y="19" font-size="16" style="font-family:\'Apple Color Emoji\',\'Segoe UI Emoji\',\'Noto Color Emoji\',sans-serif">{emoji}</text>\n' if emoji else ''
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} 26" width="{W}" height="26" role="img" aria-label="{aria}">
{em}<text x="{NAME_X}" y="19.5" font-size="{fs}" font-weight="700" fill="{fg}" textLength="{w}" lengthAdjust="spacingAndGlyphs" style="font-family:{F}">{html.escape(label)}</text>
</svg>
'''

for t in THEMES:
    (OUT/f'banner-aurora-{t}.svg').write_text(aurora(t))
for k, (label, color) in ROLES.items():
    (OUT/f'role-{k}.svg').write_text(role(label, color))
for k, (emoji, label) in NAMES.items():
    for t, fg in NAME_FG.items():
        (OUT/f'name-{k}-{t}.svg').write_text(name(emoji, label, fg))
(OUT/'motion-flow.svg').write_text(flow())   # motion-swap.svg는 swap()으로 다시 만들 수 있다
# 카드형 Featured용 커버는 cover()로 다시 만들 수 있다
print(sorted(p.name for p in OUT.iterdir()))
