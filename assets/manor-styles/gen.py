# Generates 3 manor art-style samples (SVG). Run: python3 gen.py
W,H=900,600
STAGES=["树苗 Sapling","小树 Young","大树 Mature","开花结果 Fruiting"]

def wrap(body,defs="",bg="#fff"):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><defs>{defs}</defs><rect width="{W}" height="{H}" fill="{bg}"/>{body}</svg>'

# ---------- A: isometric 2.5D ----------
def A():
    out=[]
    cx,cy,hw,hh=450,350,400,200
    d=f"M{cx},{cy-hh} L{cx+hw},{cy} L{cx},{cy+hh} L{cx-hw},{cy} Z"
    out.append(f'<path d="M{cx-hw},{cy} L{cx},{cy+hh} L{cx},{cy+hh+36} L{cx-hw},{cy+36} Z" fill="#8a6a4a"/>')
    out.append(f'<path d="M{cx+hw},{cy} L{cx},{cy+hh} L{cx},{cy+hh+36} L{cx+hw},{cy+36} Z" fill="#6f533a"/>')
    out.append(f'<path d="{d}" fill="#a9dc8a"/>')
    # checker tint
    out.append(f'<path d="M{cx},{cy-hh} L{cx+hw/2},{cy-hh/2} L{cx},{cy} L{cx-hw/2},{cy-hh/2} Z" fill="#9fd47f"/>')
    out.append(f'<path d="M{cx},{cy} L{cx+hw/2},{cy+hh/2} L{cx},{cy+hh} L{cx-hw/2},{cy+hh/2} Z" fill="#9fd47f"/>')
    # path
    out.append(f'<path d="M{cx-60},{cy+120} L{cx},{cy+150} L{cx+260},{cy+20} L{cx+200},{cy-10} Z" fill="#ecd9a8"/>')
    # pond
    out.append(f'<ellipse cx="{cx-210}" cy="{cy+60}" rx="95" ry="48" fill="#6fb6d9"/><ellipse cx="{cx-210}" cy="{cy+56}" rx="80" ry="38" fill="#8fd0ec"/><ellipse cx="{cx-230}" cy="{cy+50}" rx="22" ry="8" fill="#fff" opacity=".5"/>')
    def tree(x,y,s,stage):
        o=f'<ellipse cx="{x}" cy="{y}" rx="{30*s}" ry="{15*s}" fill="#000" opacity=".15"/>'
        if stage==0:
            o+=f'<rect x="{x-3}" y="{y-32*s}" width="6" height="{32*s}" fill="#8a5a36"/><ellipse cx="{x-9}" cy="{y-36*s}" rx="12" ry="7" fill="#5fb85a"/><ellipse cx="{x+9}" cy="{y-42*s}" rx="12" ry="7" fill="#7fd06f"/>'
        else:
            th=[0,60,85,90][stage]*s; r=[0,34,48,52][stage]*s
            o+=f'<path d="M{x-8*s},{y} L{x-5*s},{y-th} L{x+5*s},{y-th} L{x+8*s},{y} Z" fill="#8a5a36"/><path d="M{x},{y} L{x+8*s},{y} L{x+5*s},{y-th} L{x},{y-th} Z" fill="#6f4426"/>'
            o+=f'<ellipse cx="{x}" cy="{y-th-r*.5}" rx="{r}" ry="{r*.85}" fill="#3f9a4a"/><ellipse cx="{x-r*.15}" cy="{y-th-r*.7}" rx="{r*.85}" ry="{r*.7}" fill="#5fb85a"/><ellipse cx="{x-r*.3}" cy="{y-th-r*.95}" rx="{r*.45}" ry="{r*.35}" fill="#8fe07a"/>'
            if stage==3:
                for dx,dy,c in [(-.4,-.5,'#ff6b6b'),(.35,-.3,'#ff6b6b'),(0,-.9,'#ffb3c7'),(.45,-.75,'#ffb3c7'),(-.5,-.9,'#ffb3c7')]:
                    o+=f'<circle cx="{x+dx*r}" cy="{y-th+dy*r}" r="{5*s}" fill="{c}"/>'
        return o
    for i,(x,y) in enumerate([(cx-70,cy-60),(cx+20,cy-25),(cx+130,cy-95),(cx+230,cy-45)]):
        out.append(tree(x,y,1.0,i))
        out.append(f'<text x="{x}" y="{y+34}" font-size="13" text-anchor="middle" fill="#3a3a3a" font-family="Noto Sans CJK SC, sans-serif">{STAGES[i]}</text>')
    # bench (boxes)
    bx,by=cx-60,cy+95
    out.append(f'<path d="M{bx},{by} l36,18 l0,10 l-36,-18 Z" fill="#a8764a"/><path d="M{bx},{by} l-36,18 l36,18 l36,-18 Z" fill="#d49a63"/><path d="M{bx-36},{by+18} l0,10 l36,18 l0,-10 Z" fill="#8a5a36"/><path d="M{bx+36},{by+18} l0,10 l-36,18 l0,-10 Z" fill="#a8764a"/>')
    # lamp
    lx,ly=cx+330,cy+12
    out.append(f'<ellipse cx="{lx}" cy="{ly}" rx="14" ry="7" fill="#000" opacity=".15"/><rect x="{lx-3}" y="{ly-70}" width="6" height="70" fill="#4a4a5a"/><circle cx="{lx}" cy="{ly-78}" r="13" fill="#ffe27a"/><circle cx="{lx}" cy="{ly-78}" r="22" fill="#ffe27a" opacity=".3"/>')
    # bird on tree
    out.append(f'<ellipse cx="{cx+150}" cy="{cy-220}" rx="9" ry="7" fill="#ff9f43"/><circle cx="{cx+157}" cy="{cy-224}" r="4" fill="#ff9f43"/><path d="M{cx+161},{cy-224} l6,2 l-6,2 Z" fill="#ffd166"/>')
    out.append('<text x="24" y="40" font-size="22" font-family="Noto Sans CJK SC, sans-serif" font-weight="700" fill="#2d4a2b">A · 等距 2.5D  Isometric</text><text x="24" y="64" font-size="13" font-family="Noto Sans CJK SC, sans-serif" fill="#4a6a48">立体感强、像"庄园"；素材需统一 30° 视角，每个物件要出投影与侧面 → 美术量最大</text>')
    return wrap("".join(out),bg="#eaf6dd")

# ---------- B: flat cartoon ----------
def B():
    out=[]; ol='stroke="#2b2b3a" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"'
    out.append(f'<rect y="330" width="{W}" height="270" fill="#8fdc7a"/><path d="M0,330 H{W}" stroke="#2b2b3a" stroke-width="4"/>')
    out.append(f'<rect y="430" width="{W}" height="60" fill="#f2d98b" {ol}/>')
    def tree(x,y,stage):
        o=f'<ellipse cx="{x}" cy="{y}" rx="48" ry="10" fill="#000" opacity=".15"/>'
        if stage==0:
            o+=f'<path d="M{x},{y} V{y-40}" {ol} fill="none"/><path d="M{x},{y-38} q-30,-6 -26,-26 q24,2 26,26 Z" fill="#6bd16b" {ol}/><path d="M{x},{y-48} q28,-4 24,-26 q-24,4 -24,26 Z" fill="#8fe58a" {ol}/>'
        else:
            th=[0,60,90,100][stage]; r=[0,40,56,62][stage]
            o+=f'<rect x="{x-10}" y="{y-th}" width="20" height="{th}" rx="4" fill="#b8793f" {ol}/>'
            o+=f'<circle cx="{x}" cy="{y-th-r*.6}" r="{r}" fill="#4fc25a" {ol}/><path d="M{x-r*.6},{y-th-r*1.1} q{r*.3},-{r*.3} {r*.7},-{r*.2}" stroke="#a6f08f" stroke-width="6" fill="none" stroke-linecap="round"/>'
            if stage==3:
                for dx,dy in [(-.45,-.4),(.4,-.2),(0,-1.0),(.5,-.8)]:
                    o+=f'<circle cx="{x+dx*r}" cy="{y-th+dy*r}" r="9" fill="#ff5d5d" {ol.replace("4","3")}/>'
                for dx,dy in [(-.6,-.9),(.1,-.5)]:
                    o+=f'<circle cx="{x+dx*r}" cy="{y-th+dy*r}" r="7" fill="#ffc2d6" stroke="#2b2b3a" stroke-width="3"/>'
        return o
    for i,x in enumerate([130,320,520,730]):
        out.append(tree(x,400,i)); out.append(f'<text x="{x}" y="470" font-size="14" text-anchor="middle" font-weight="700" font-family="Noto Sans CJK SC, sans-serif" fill="#2b2b3a">{STAGES[i]}</text>')
    # pond
    out.append(f'<ellipse cx="170" cy="545" rx="110" ry="30" fill="#6ec6f2" {ol}/><path d="M110,545 q12,-8 24,0 M170,550 q12,-8 24,0" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round"/>')
    # bench
    out.append(f'<rect x="400" y="542" width="110" height="14" rx="4" fill="#e39a55" {ol}/><rect x="400" y="514" width="110" height="14" rx="4" fill="#e39a55" {ol}/><path d="M412,556 v24 M498,556 v24 M412,528 v14 M498,528 v14" {ol} fill="none"/>')
    # lamp
    out.append(f'<rect x="846" y="545" width="10" height="40" rx="3" fill="#5a5a72" {ol}/><circle cx="851" cy="530" r="22" fill="#ffe36b" {ol}/>')
    # bird + cloud + sun
    out.append(f'<circle cx="780" cy="90" r="40" fill="#ffd34d" {ol}/><ellipse cx="300" cy="110" rx="70" ry="26" fill="#fff" {ol}/><ellipse cx="350" cy="95" rx="40" ry="22" fill="#fff" {ol}/>')
    out.append(f'<ellipse cx="560" cy="262" rx="14" ry="11" fill="#ff9f43" {ol.replace("4","3")}/><circle cx="572" cy="256" r="6" fill="#ff9f43" stroke="#2b2b3a" stroke-width="3"/>')
    out.append('<text x="24" y="40" font-size="22" font-family="Noto Sans CJK SC, sans-serif" font-weight="700" fill="#2b2b3a">B · 扁平卡通  Flat Cartoon</text><text x="24" y="64" font-size="13" font-family="Noto Sans CJK SC, sans-serif" fill="#2b2b3a">轮廓线统一、色块简单、最易 AI 出图 + 批量修；侧视无需多角度 → 美术量最小、最稳</text>')
    return wrap("".join(out),bg="#c9ecff")

# ---------- C: soft Japanese (matches Pet v2 palette) ----------
def C():
    defs='''<radialGradient id="g1"><stop offset="0" stop-color="#d9f3d0"/><stop offset="1" stop-color="#b6e3b0"/></radialGradient>
<radialGradient id="leaf" cx=".4" cy=".35"><stop offset="0" stop-color="#d2f2c4"/><stop offset="1" stop-color="#8fd0a0"/></radialGradient>
<radialGradient id="blos" cx=".4" cy=".35"><stop offset="0" stop-color="#fff0f3"/><stop offset="1" stop-color="#ffc9d6"/></radialGradient>
<radialGradient id="pond"><stop offset="0" stop-color="#e3f6fb"/><stop offset="1" stop-color="#a9dbe8"/></radialGradient>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff4ea"/><stop offset="1" stop-color="#ffe4e1"/></linearGradient>'''
    out=[f'<rect width="{W}" height="{H}" fill="url(#sky)"/>']
    out.append('<ellipse cx="450" cy="440" rx="440" ry="150" fill="url(#g1)"/>')
    out.append('<ellipse cx="440" cy="526" rx="150" ry="22" fill="#fff5ee" opacity=".8"/>')
    def tree(x,y,stage):
        o=f'<ellipse cx="{x}" cy="{y+2}" rx="46" ry="11" fill="#7aa88a" opacity=".25"/>'
        if stage==0:
            o+=f'<rect x="{x-3}" y="{y-40}" width="6" height="40" rx="3" fill="#c9a07a"/><ellipse cx="{x-14}" cy="{y-44}" rx="16" ry="10" fill="url(#leaf)" transform="rotate(-25 {x-14} {y-44})"/><ellipse cx="{x+14}" cy="{y-52}" rx="16" ry="10" fill="url(#leaf)" transform="rotate(25 {x+14} {y-52})"/>'
        else:
            th=[0,56,80,88][stage]; r=[0,36,52,58][stage]
            o+=f'<path d="M{x-9},{y} Q{x-4},{y-th/2} {x-5},{y-th} L{x+5},{y-th} Q{x+4},{y-th/2} {x+9},{y} Z" fill="#c9a07a"/>'
            for dx,dy,k in [(-.55,-.35,.7),(.55,-.35,.7),(0,-.75,.9),(-.3,-1.1,.6),(.3,-1.1,.6)]:
                o+=f'<circle cx="{x+dx*r}" cy="{y-th+dy*r}" r="{r*k}" fill="url(#leaf)"/>'
            if stage==3:
                for dx,dy in [(-.7,-.3),(.6,-.2),(0,-.9),(.4,-1.2),(-.4,-1.2),(.1,-.4)]:
                    o+=f'<circle cx="{x+dx*r}" cy="{y-th+dy*r}" r="8" fill="url(#blos)"/><circle cx="{x+dx*r}" cy="{y-th+dy*r}" r="2.5" fill="#ffe27a"/>'
                o+=f'<circle cx="{x+.15*r}" cy="{y-th-.1*r}" r="7" fill="#ffb6a0"/><circle cx="{x-.3*r}" cy="{y-th-.55*r}" r="7" fill="#ffb6a0"/>'
        return o
    for i,x in enumerate([190,360,540,720]):
        out.append(tree(x,400+ (i%2)*20,i)); out.append(f'<text x="{x}" y="470" font-size="13" text-anchor="middle" font-family="Noto Sans CJK SC, sans-serif" fill="#5a4646">{STAGES[i]}</text>')
    out.append('<ellipse cx="190" cy="520" rx="105" ry="30" fill="url(#pond)"/><ellipse cx="170" cy="514" rx="26" ry="6" fill="#fff" opacity=".6"/><ellipse cx="230" cy="524" rx="14" ry="5" fill="#b6e3b0"/>')
    out.append('<rect x="420" y="514" width="110" height="14" rx="7" fill="#f3d3b5"/><rect x="424" y="486" width="102" height="12" rx="6" fill="#f3d3b5"/><rect x="434" y="496" width="6" height="18" rx="3" fill="#e4bd98"/><rect x="510" y="496" width="6" height="18" rx="3" fill="#e4bd98"/><rect x="432" y="528" width="8" height="22" rx="4" fill="#e4bd98"/><rect x="510" y="528" width="8" height="22" rx="4" fill="#e4bd98"/>')
    out.append('<rect x="776" y="440" width="8" height="90" rx="4" fill="#cdbfd8"/><circle cx="780" cy="430" r="30" fill="#fff3b8" opacity=".6"/><circle cx="780" cy="430" r="15" fill="#ffeaa0"/>')
    # bird, petals, sparkles
    out.append('<ellipse cx="600" cy="246" rx="12" ry="10" fill="#ffd4a3"/><circle cx="610" cy="241" r="6" fill="#ffd4a3"/><circle cx="612" cy="240" r="1.6" fill="#483d3f"/><path d="M616,242 l6,2 l-6,2 Z" fill="#ffb6a0"/><ellipse cx="609" cy="244" rx="3" ry="2" fill="#ffb6c1" opacity=".8"/>')
    for sx,sy in [(120,150),(300,100),(500,140),(780,160),(840,300),(60,330)]:
        out.append(f'<path d="M{sx},{sy-8} L{sx+2},{sy-2} L{sx+8},{sy} L{sx+2},{sy+2} L{sx},{sy+8} L{sx-2},{sy+2} L{sx-8},{sy} L{sx-2},{sy-2} Z" fill="#fff" opacity=".9"/>')
    out.append('<text x="24" y="40" font-size="22" font-family="Noto Sans CJK SC, sans-serif" font-weight="700" fill="#7a5a5a">C · 清新日系  Soft Japanese</text><text x="24" y="64" font-size="13" font-family="Noto Sans CJK SC, sans-serif" fill="#8a7070">与现有 Pet v2 配色一致、IP 统一感最强；渐变+无描边，AI 出图需手修统一，美术量中等</text>')
    return "".join(out) and wrap("".join(out),defs)

for n,f in [("style-A-isometric",A),("style-B-flat-cartoon",B),("style-C-soft-japanese",C)]:
    open(n+".svg","w").write(f())
