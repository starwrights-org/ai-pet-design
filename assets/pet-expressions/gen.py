# Pet expression set (style C: soft Japanese, palette = Pet v2). python3 gen.py
import os
BODY="#FFE4E1"; INNER="#FFB6C1"; HL="#FFF5EE"; INK="#483D3F"; MINT="#98D8C8"; MINT2="#7FC8B8"; FOOT="#FFD5CD"; MOUTH="#E8967A"; DROP="#BFE6F2"; CREAM="#FFF2DC"; TEA="#E8C9A8"; YEL="#FFE27A"

def eye_open(x,dx=0,dy=0,r=1.0):
    return (f'<ellipse cx="{x}" cy="32" rx="5" ry="6" fill="{INK}"/>'
            f'<circle cx="{x+2+dx}" cy="{30+dy}" r="{2*r}" fill="#fff"/><circle cx="{x-1+dx}" cy="{33+dy}" r="1" fill="#fff" opacity=".6"/>')
def eye_arc_up(x):   return f'<path d="M{x-5} 34 Q{x} 27 {x+5} 34" stroke="{INK}" stroke-width="2.4" fill="none" stroke-linecap="round"/>'
def eye_arc_down(x): return f'<path d="M{x-5} 31 Q{x} 36 {x+5} 31" stroke="{INK}" stroke-width="2.4" fill="none" stroke-linecap="round"/>'
def eye_half(x):     return f'<path d="M{x-5} 32 A5 5 0 0 0 {x+5} 32 Z" fill="{INK}"/><path d="M{x-5.5} 32 H{x+5.5}" stroke="{INK}" stroke-width="2" stroke-linecap="round"/><circle cx="{x+2}" cy="34" r="1.2" fill="#fff"/>'
def eye_sparkle(x):
    s=f'<ellipse cx="{x}" cy="32" rx="5.5" ry="6.5" fill="{INK}"/><circle cx="{x+2}" cy="29.5" r="2.4" fill="#fff"/><circle cx="{x-2}" cy="34" r="1.4" fill="#fff"/>'
    return s
def eye_gt(x,left):
    d = f"M{x-4} 28 L{x+4} 32 L{x-4} 36" if left else f"M{x+4} 28 L{x-4} 32 L{x+4} 36"
    return f'<path d="{d}" stroke="{INK}" stroke-width="2.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
def brow(x,tilt):  # tilt>0 worried (inner up)
    a=(x-4,30-8+ (0)); 
    inner_up = tilt
    if x<32: return f'<path d="M{x-4} {24+2} L{x+4} {24-inner_up+2}" stroke="{INK}" stroke-width="1.8" stroke-linecap="round"/>'
    return f'<path d="M{x-4} {24-inner_up+2} L{x+4} {24+2}" stroke="{INK}" stroke-width="1.8" stroke-linecap="round"/>'
def brow_flat(x,y=24,rot=0): return f'<path d="M{x-4} {y} L{x+4} {y}" stroke="{INK}" stroke-width="1.8" stroke-linecap="round" transform="rotate({rot} {x} {y})"/>'

def cheeks(op=.6,extra=""): return (f'<ellipse cx="15" cy="38" rx="5" ry="3" fill="{INNER}" opacity="{op}"/><ellipse cx="49" cy="38" rx="5" ry="3" fill="{INNER}" opacity="{op}"/>'+extra)
def m_smile(w=6,d=6): return f'<path d="M{32-w} 42 Q32 {42+d} {32+w} 42" stroke="{MOUTH}" stroke-width="2" fill="none" stroke-linecap="round"/>'
def m_wavy():  return f'<path d="M25 44 Q28.5 40.5 32 44 T39 44" stroke="{MOUTH}" stroke-width="2" fill="none" stroke-linecap="round"/>'
def m_flat():  return f'<path d="M28 43.5 H36" stroke="{MOUTH}" stroke-width="2" stroke-linecap="round"/>'
def m_smirk(): return f'<path d="M27 43 Q33 46.5 39.5 40.5" stroke="{MOUTH}" stroke-width="2" fill="none" stroke-linecap="round"/>'
def m_o(rx=2.2,ry=2.8): return f'<ellipse cx="32" cy="44" rx="{rx}" ry="{ry}" fill="{MOUTH}"/><ellipse cx="32" cy="45" rx="{rx*.55}" ry="{ry*.45}" fill="#FFB6A0"/>'
def m_open_tongue(): return f'<path d="M26 41 Q32 51 38 41 Z" fill="{MOUTH}"/><ellipse cx="32" cy="45.5" rx="3" ry="2" fill="#FFB6A0"/>'
def m_lazy(): return f'<path d="M27 43.5 Q29.5 42 32 43.5 T37 43.5" stroke="{MOUTH}" stroke-width="2" fill="none" stroke-linecap="round"/>'
def m_cat(): return f'<path d="M26 41 Q29 45 32 41 Q35 45 38 41" stroke="{MOUTH}" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'

def arm(x,y,rot,ry=5): return f'<ellipse cx="{x}" cy="{y}" rx="3.6" ry="{ry}" fill="{FOOT}" transform="rotate({rot} {x} {y})"/>'
def sweat(x=50,y=22): return f'<path d="M{x} {y} Q{x+3.2} {y+5} {x} {y+7} Q{x-3.2} {y+5} {x} {y}Z" fill="{DROP}"/><circle cx="{x-1}" cy="{y+4.6}" r="1" fill="#fff" opacity=".8"/>'
def spark(x,y,s=3,c="#fff",op=1): return f'<path d="M{x} {y-s} L{x+s*.28} {y-s*.28} L{x+s} {y} L{x+s*.28} {y+s*.28} L{x} {y+s} L{x-s*.28} {y+s*.28} L{x-s} {y} L{x-s*.28} {y-s*.28}Z" fill="{c}" opacity="{op}"/>'
def heart(x,y,s=1,c="#FF9DB5"): return f'<path d="M{x} {y+3*s} C{x-6*s} {y-2*s} {x-2*s} {y-6*s} {x} {y-2*s} C{x+2*s} {y-6*s} {x+6*s} {y-2*s} {x} {y+3*s}Z" fill="{c}"/>'
def cup(x,y,s=1):  # generic milk-tea cup, no brand
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-1.6" y="-17" width="2.2" height="10" rx="1" fill="{MINT}" transform="rotate(8 0 -7)"/>'
            f'<path d="M-6 -8 H6 L4.6 8 Q4.5 10 2.5 10 H-2.5 Q-4.5 10 -4.6 8 Z" fill="{CREAM}" stroke="#E6C9A0" stroke-width=".8"/>'
            f'<path d="M-5.3 -1 H5.3 L4.6 8 Q4.5 10 2.5 10 H-2.5 Q-4.5 10 -4.6 8Z" fill="{TEA}"/>'
            f'<circle cx="-2" cy="7.5" r="1" fill="#8a6a55"/><circle cx="0.6" cy="8" r="1" fill="#8a6a55"/><circle cx="2.6" cy="7" r="1" fill="#8a6a55"/>'
            f'<rect x="-6.6" y="-10" width="13.2" height="3" rx="1.4" fill="#fff" stroke="#E6C9A0" stroke-width=".8"/></g>')
def flower(x,y,s=1):
    p="".join(f'<ellipse cx="{x}" cy="{y-3.2*s}" rx="2.2*s" ry="3" fill="#FFC9D6" transform="rotate({a} {x} {y})"/>'.replace("2.2*s",str(2.2*s)) for a in (0,72,144,216,288))
    return p+f'<circle cx="{x}" cy="{y}" r="1.8" fill="{YEL}"/>'
def eye_line(x): return f'<path d="M{x-5} 33 H{x+5}" stroke="{INK}" stroke-width="2.6" stroke-linecap="round"/>'
def eye_closed_d(x): return f'<path d="M{x-5} 31 Q{x} 37 {x+5} 31" stroke="{INK}" stroke-width="2.4" fill="none" stroke-linecap="round"/>'
def dots(x,y): return f'<g fill="#B5A3A3"><circle cx="{x}" cy="{y}" r="1.4"/><circle cx="{x+4}" cy="{y}" r="1.4"/><circle cx="{x+8}" cy="{y}" r="1.4"/></g>'
def nose_bubble(x,y): return f'<circle cx="{x}" cy="{y}" r="3.2" fill="{DROP}" opacity=".7" stroke="#fff" stroke-width=".8"/><circle cx="{x-1}" cy="{y-1}" r=".9" fill="#fff"/>'
def zzz(x,y): return f'<text x="{x}" y="{y}" font-family="Noto Sans CJK SC, sans-serif" font-size="7" font-weight="700" fill="#B8A9D9">z</text><text x="{x+5}" y="{y-6}" font-family="Noto Sans CJK SC, sans-serif" font-size="9" font-weight="700" fill="#B8A9D9">Z</text>'
def limb(x1,y1,x2,y2,w=6): return f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{FOOT}" stroke-width="{w}" stroke-linecap="round"/><circle cx="{x2}" cy="{y2}" r="4.6" fill="{FOOT}" stroke="#F2B8AE" stroke-width="1"/>'
def armc(x1,y1,cx,cy,x2,y2,w=8): return (f'<path d="M{x1} {y1} Q{cx} {cy} {x2} {y2}" stroke="#FFC4BA" stroke-width="{w}" fill="none" stroke-linecap="round"/>'
    f'<circle cx="{x2}" cy="{y2}" r="5.2" fill="#FFB5A8"/><circle cx="{x2}" cy="{y2+1.2}" r="2" fill="#F59A8E"/>'
    f'<circle cx="{x2-2.6}" cy="{y2-2.4}" r="1" fill="#F59A8E"/><circle cx="{x2}" cy="{y2-3.4}" r="1" fill="#F59A8E"/><circle cx="{x2+2.6}" cy="{y2-2.4}" r="1" fill="#F59A8E"/>')
def puff(x,y,s=1): return f'<g fill="#fff" stroke="#6FA8C2" stroke-width="1.2" opacity="1"><circle cx="{x}" cy="{y}" r="{2.6*s}"/><circle cx="{x+3*s}" cy="{y-1*s}" r="{2*s}"/><circle cx="{x+1.5*s}" cy="{y+1.8*s}" r="{1.8*s}"/></g>'

def ears(rot=15,droop=0):
    l=f'<ellipse cx="14" cy="18" rx="6" ry="8" fill="{BODY}" transform="rotate({-rot+droop*-1} 14 18)"/><ellipse cx="14" cy="18" rx="4" ry="5" fill="{INNER}" transform="rotate({-rot-droop} 14 18)"/>'
    r=f'<ellipse cx="50" cy="18" rx="6" ry="8" fill="{BODY}" transform="rotate({rot+droop} 50 18)"/><ellipse cx="50" cy="18" rx="4" ry="5" fill="{INNER}" transform="rotate({rot+droop} 50 18)"/>'
    return l+r
def ears_droop():
    return (f'<ellipse cx="13" cy="21" rx="6" ry="8" fill="{BODY}" transform="rotate(-50 13 21)"/><ellipse cx="13" cy="21" rx="4" ry="5" fill="{INNER}" transform="rotate(-50 13 21)"/>'
            f'<ellipse cx="51" cy="21" rx="6" ry="8" fill="{BODY}" transform="rotate(50 51 21)"/><ellipse cx="51" cy="21" rx="4" ry="5" fill="{INNER}" transform="rotate(50 51 21)"/>')
def bow(tilt=0,y=12): return f'<g transform="translate(32 {y}) rotate({tilt})"><ellipse cx="-6" cy="0" rx="4" ry="3" fill="{MINT}"/><ellipse cx="6" cy="0" rx="4" ry="3" fill="{MINT}"/><circle cx="0" cy="0" r="2" fill="{MINT2}"/></g>'
def feet(): return f'<ellipse cx="22" cy="54" rx="6" ry="4" fill="{FOOT}"/><ellipse cx="42" cy="54" rx="6" ry="4" fill="{FOOT}"/>'
def body(rx=24,ry=22,cy=36): return f'<ellipse cx="32" cy="{cy}" rx="{rx}" ry="{ry}" fill="{BODY}"/><ellipse cx="32" cy="{cy-4}" rx="18" ry="16" fill="{HL}" opacity=".3"/>'
def shadow(rx=22): return f'<ellipse cx="32" cy="59" rx="{rx}" ry="3" fill="#C9A9A6" opacity=".25"/>'

def anim(kind):
    # returns (open,close) wrapping animated group; pivot at feet (32,58)
    P='<g transform="translate(32 58)">{a}<g transform="translate(-32 -58)">'
    def wrap(a): return (P.format(a=a), '</g></g>'.replace('</g></g>','</g></g>'))
    if kind=="sway":   a='<animateTransform attributeName="transform" type="rotate" values="-4;4;-4" dur="1.8s" repeatCount="indefinite" additive="sum"/>'
    elif kind=="bob":  a='<animateTransform attributeName="transform" type="translate" values="0 0;0 -1.5;0 0" dur="1.2s" repeatCount="indefinite" additive="sum"/>'
    elif kind=="shake":a='<animateTransform attributeName="transform" type="translate" values="-.7 0;.7 0;-.7 0" dur=".18s" repeatCount="indefinite" additive="sum"/>'
    elif kind=="slow": a='<animateTransform attributeName="transform" type="translate" values="0 0;0 -1;0 0" dur="2.6s" repeatCount="indefinite" additive="sum"/>'
    elif kind=="melt": a='<animateTransform attributeName="transform" type="scale" values="1 1;1.04 .96;1 1" dur="3s" repeatCount="indefinite" additive="sum"/>'
    elif kind=="breathe":a='<animateTransform attributeName="transform" type="scale" values="1 1;1.07 1.07;1.07 1.07;1 1;1 1" keyTimes="0;.4;.6;.9;1" dur="6s" repeatCount="indefinite" additive="sum"/>'
    elif kind=="jump": a='<animateTransform attributeName="transform" type="translate" values="0 0;0 -4;0 0;0 0" keyTimes="0;.3;.6;1" dur="1s" repeatCount="indefinite" additive="sum"/>'
    elif kind=="nod":  a='<animateTransform attributeName="transform" type="rotate" values="0;5;0;0" keyTimes="0;.5;.8;1" dur="3s" repeatCount="indefinite" additive="sum"/>'
    else: a=''
    return wrap(a)

E=[]  # (id, 中文, English, motion, svg-inner, ui_use, video_use)
def add(i,zh,en,motion,inner,use): E.append((i,zh,en,motion,inner,use))

# 1 纠结
add("01-torn","纠结","Torn","sway",
    shadow()+ears(15)+body()+feet()+arm(10,40,25)+arm(54,40,-35,4.5)+cup(59,46,.7)
    +brow(24,3)+brow(40,3)+eye_open(24,-1,0)+eye_open(40,-1,0)+cheeks(.5)+m_wavy()+sweat(3,26)+bow(-8),
    "冲动时刻：点「我想喝」后的待机 / 短视频开头 3 秒纠结")
# 2 想喝(馋)
add("02-craving","想喝","Craving","bob",
    shadow()+ears(15)+body()+feet()+arm(12,42,20)+arm(53,44,-45)
    +eye_sparkle(24)+eye_sparkle(40)+cheeks(.7)+m_o(2,2.6)+f'<path d="M37.5 44 Q39 49 37.5 51" stroke="{DROP}" stroke-width="2.2" fill="none" stroke-linecap="round"/>'+cup(60,46,.7)+bow(),
    "冲动出现：饮料弹出时 Pet 的反应")
# 3 忍住
add("03-resist","忍住","Holding on","shake",
    shadow()+ears(8)+body()+feet()+arm(20,46,-10,4.5)+arm(44,46,10,4.5)
    +f'<circle cx="19" cy="40" r="5.5" fill="{BODY}" opacity=".0"/>'
    +eye_gt(24,True)+eye_gt(40,False)+cheeks(.8)+m_flat()+sweat(60,30)+brow_flat(24,25,-12)+brow_flat(40,25,12)+bow(),
    "深呼吸 60 秒倒计时中 / 短视频「忍住」高潮镜头")
# 4 得意
add("04-smug","得意","Smug","slow",
    shadow()+ears(18)+body()+feet()+arm(12,42,18)+arm(52,44,-60,4.5)
    +eye_half(24)+eye_half(40)+cheeks(.7)+m_smirk()+f'<path d="M36 22 Q40 19 44 22" stroke="{INK}" stroke-width="1.8" fill="none" stroke-linecap="round"/>'+spark(4,14,3.2,YEL)+spark(60,12,2.4,YEL)+bow(6),
    "「忍住了」结算页 / 庄园多开一朵花 / 「夸我」文案配图")
# 5 犯懒
add("05-lazy","犯懒","Lazy","melt",
    shadow(26)+ears_droop()+body(26,20,38)+feet()+arm(9,46,-70,4)+arm(55,46,70,4)
    +eye_line(24)+eye_line(40)+cheeks(.45)+m_flat()+dots(46,6)+bow(18,15),
    "久坐提醒 / 今天没走够步数 / Threads 吐槽图「今天不想动」")
# 6 深呼吸
add("06-breathe","深呼吸","Deep breath","breathe",
    shadow()+ears(10)+body()+feet()+arm(25,49,80,4)+arm(39,49,-80,4)
    +eye_arc_down(24)+eye_arc_down(40)+cheeks(.6)+m_o(1.6,2)+puff(41,45,.6)+puff(48,44,.8)+puff(56,43,1.0)+puff(64,41,1.2)+bow(),
    "呼吸动画主角（吸气放大、停顿、呼气缩小，循环 6 秒）/ 冥想计时页")
# 7 开心
add("07-cheer","开心","Cheer","jump",
    shadow()+ears(25)+body()+feet()+armc(12,41,-1,38,1,27,8).replace("rx=\"3.6\"","rx=\"4.4\"")+armc(52,41,65,38,63,27,8).replace("rx=\"3.6\"","rx=\"4.4\"")
    +eye_arc_up(24)+eye_arc_up(40)+cheeks(.8)+m_open_tongue().replace(f'<ellipse cx="32" cy="45.5" rx="3" ry="2" fill="#FFB6A0"/>',f'<ellipse cx="32" cy="46.5" rx="3" ry="1.6" fill="#FFB6A0"/>')+spark(8,10,3,YEL)+spark(56,8,3.4,YEL)+spark(66,10,2,"#FFB6C1")+bow(),
    "步数达标 / 睡眠拿满 / 里程碑弹窗")
# 8 熬夜困
add("08-sleepy","熬夜困","Up too late","nod",
    shadow()+ears_droop()+body()+feet()+arm(14,44,20)+arm(50,44,-20)
    +eye_closed_d(24)+eye_closed_d(40)+cheeks(.35)+m_flat()+nose_bubble(38,40)+zzz(52,8)+f'<path d="M20 37 Q24 39 28 37 M36 37 Q40 39 44 37" stroke="#B5A3C9" stroke-width="1.6" fill="none" stroke-linecap="round"/>'+bow(14,13),
    "夜间提醒「该睡了」/ 睡眠不足时的 Pet 状态 / 熬夜吐槽")
# 9 求夸
add("09-praise-me","求夸","Praise me","bob",
    shadow()+ears(20)+body()+feet()+arm(8,44,40,4.5)+arm(56,44,-40,4.5)
    +brow_flat(24,22,-8)+brow_flat(40,22,8)+eye_open(24,1,-1.5,1.1)+eye_open(40,1,-1.5,1.1)+cheeks(.9)+m_open_tongue()+heart(2,6,.9)+heart(62,8,.9)+heart(60,24,.6)+bow(-5),
    "Threads「今天忍住了，夸我」/ 分享卡角落 / 提示用户记录")
# 10 破功
add("10-oops","破功","Oops, it's ok","shake",
    shadow()+ears(12)+body()+feet()+arm(14,44,25)+arm(46,20,-20,4.5)
    +eye_arc_up(24)+eye_open(40)+cheeks(.65)+m_open_tongue()+sweat(60,30)+bow(8),
    "「还是喝了」反馈页（不惩罚，配文：没关系）/ 自嘲类短视频")


def check(x,y): return f'<circle cx="{x}" cy="{y}" r="6" fill="{MINT}"/><path d="M{x-3} {y} L{x-0.6} {y+2.6} L{x+3.4} {y-2.6}" stroke="#fff" stroke-width="1.9" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
def mug(x,y,s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-6 -6 H6 V5 Q6 9 2 9 H-2 Q-6 9 -6 5Z" fill="#fff" stroke="#E6C9A0" stroke-width=".9"/>'
            f'<path d="M6 -3 Q10.5 -3 10.5 1 Q10.5 5 6 4" stroke="#E6C9A0" stroke-width="1.6" fill="none"/>'
            f'<ellipse cx="0" cy="-5.5" rx="5.4" ry="1.4" fill="{TEA}"/>'
            f'<path d="M-2 -10 Q-4 -13 -2 -16 M2 -10 Q0 -13 2 -16" stroke="#D9CFCF" stroke-width="1.2" fill="none" stroke-linecap="round"/></g>')
def blanket(): return (f'<path d="M8 53 Q32 45 56 53 Q60 59 50 60 Q32 63 14 60 Q4 59 8 53Z" fill="#CFEAE3"/><path d="M8 53 Q32 45 56 53" stroke="#98D8C8" stroke-width="2" fill="none"/>'
                       f'<path d="M22 53 Q24 57 21 60 M38 52 Q40 57 37 61" stroke="#B5DDD2" stroke-width="1.2" fill="none" stroke-linecap="round"/>')

add("11-resisted","忍住了","Resisted it","slow",
    shadow()+ears(12)+body()+feet()+arm(25,47,60,4.5)+arm(39,47,-60,4.5)
    +eye_closed_d(24)+eye_closed_d(40)+cheeks(.7)+m_smile(4.5,4)+check(61,6)+spark(7,14,3,YEL)+bow(),
    "冲动过去后的放松 / 「渴望像浪一样会过去」收尾镜头 / 紧接 03 忍住 之后")
add("12-cozy","舒服","Cozy","breathe",
    shadow()+ears_droop()+body(25,21,37)+feet()+blanket()+mug(56,47,.75)+arm(50,50,-70,4)
    +eye_arc_down(24)+eye_arc_down(40)+cheeks(.75)+m_smile(4,3.5)+heart(8,14,.9)+bow(10,14),
    "睡前放松 / 睡眠达标结算 / Threads 夜间「今天也不错」")

def svg(i,motion,inner,size=128,animate=True):
    o,c=anim(motion if animate else "none")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-6 -6 76 76" width="{size}" height="{size}">'
            f'<!-- Pet expression {i} · style C · palette = Pet v2 -->{o}{inner}{bow() if False else ""}{c}</svg>')

os.makedirs("svg",exist_ok=True)
for i,zh,en,motion,inner,use in E:
    open(f"svg/pet-{i}.svg","w").write(svg(i,motion,inner))
    open(f"svg/pet-{i}-static.svg","w").write(svg(i,motion,inner,animate=False))

# contact sheet
cw,ch=210,236; cols=6; rows=2
cells=[]
for n,(i,zh,en,motion,inner,use) in enumerate(E):
    x=(n%cols)*cw; y=(n//cols)*ch
    cells.append(f'<g transform="translate({x} {y})"><rect x="8" y="8" width="{cw-16}" height="{ch-16}" rx="18" fill="#FFF5EE"/>'
      f'<svg x="25" y="18" width="160" height="160" viewBox="-6 -6 76 76">{inner}</svg>'
      f'<text x="{cw/2}" y="204" text-anchor="middle" font-family="Noto Sans CJK SC, sans-serif" font-size="17" font-weight="700" fill="#7a5a5a">{i[:2]} {zh}</text>'
      f'<text x="{cw/2}" y="224" text-anchor="middle" font-family="Noto Sans CJK SC, sans-serif" font-size="12" fill="#a08a8a">{en}</text></g>')
SW,SH=cw*cols,ch*rows+72
open("pet-expressions-sheet.svg","w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {SW} {SH}" width="{SW}" height="{SH}"><rect width="{SW}" height="{SH}" fill="#FFE4E1"/>'
  f'<text x="16" y="34" font-family="Noto Sans CJK SC, sans-serif" font-size="22" font-weight="700" fill="#7a5a5a">Pet 表情/动作 v1 · 12 个 · 清新日系 (C)</text>'
  f'<g transform="translate(0 48)">{"".join(cells)}</g></svg>')

# usage doc
rows="\n".join(f"| {i[:2]} | {zh} | {en} | `svg/pet-{i}.svg` | {use} |" for i,zh,en,m,inn,use in E)
open("README.md","w").write(f"""# Pet 表情/动作集 v1（清新日系 C）

沿用 Pet v2 的身体、耳朵、蝴蝶结与配色（柔粉 {BODY} / 薄荷 {MINT} / 米白 {HL}），12 个情绪覆盖：纠结、忍住、忍住了（结果）、得意、犯懒，以及呼吸、开心、熬夜、舒服、求夸、破功。

| # | 中文 | English | 文件 | 用途 |
|---|------|---------|------|------|
{rows}

## 与 Echo 人设文档的对应
| Echo 清单 | 本集编号 |
|---|---|
| tempted | 02 想喝 |
| torn | 01 纠结 |
| holding on | 03 忍住 |
| resisted | 11 忍住了 |
| lazy | 05 犯懒 |
| sleepy | 08 熬夜困 |
| proud | 04 得意 |
| oops I did it anyway | 10 破功 |
| cozy | 12 舒服 |
| celebrating | 07 开心 |
| （额外）| 06 深呼吸、09 求夸 |

## 文件
- `svg/pet-XX-*.svg`：带循环小动作（SMIL，浏览器/WebView 可直接播放）
- `svg/pet-XX-*-static.svg`：静态版
- `png/pet-XX-*.png`：512×512 透明底，短视频剪辑/表情包用
- `pet-expressions-sheet.png`：总览图
- `gen.py`：生成脚本，改颜色/表情部件后重跑即可

## 合规
- 饮料道具为通用奶茶杯，无任何品牌元素，对应「不点名品牌」红线。
- 无体型/体重相关表达，不暗示减重或治疗效果。

## 状态
- 画风按 C 制作。如果陆老板最终选 B，需要重画描边版；Pet 的情绪设计、命名和用途可直接复用。
- 这是矢量程序化 v1，用来锁定表情清单和使用场景；正式动画（逐帧/Lottie）等画风确认后再做。
""")

import subprocess
os.makedirs("png",exist_ok=True)
for i,zh,en,motion,inner,use in E:
    subprocess.run(["convert","-background","none","-density","600",f"svg/pet-{i}-static.svg","-resize","512x512",f"png/pet-{i}.png"],check=False)
