import os,urllib.request
import json,math,random
random.seed(7)
q='query{user(login:"dineshs7207-glitch"){contributionsCollection{contributionCalendar{weeks{contributionDays{contributionLevel weekday}}}}}}'
req=urllib.request.Request('https://api.github.com/graphql',json.dumps({'query':q}).encode(),{'Authorization':'bearer '+os.environ['GITHUB_TOKEN']})
W=json.load(urllib.request.urlopen(req))['data']['user']['contributionsCollection']['contributionCalendar']['weeks'][-35:]
N=['NONE','FIRST_QUARTILE','SECOND_QUARTILE','THIRD_QUARTILE','FOURTH_QUARTILE']
LEVELS={(c,d['weekday']):N.index(d['contributionLevel']) for c,w in enumerate(W) for d in w['contributionDays']}
NAVY,INK,MU,CARD='#17213f','#141826','#474c5c','#fbf8f3'
BL,CO,GR,AM='#5b6cff','#ff6b4a','#1fa463','#f5a623'
F="font-family='Hanken Grotesk,Segoe UI,Helvetica,Arial,sans-serif'"
def svg(w,h,body,bg=CARD): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" {F}><rect width="{w}" height="{h}" rx="24" fill="{bg}"/>{body}</svg>'
def T(x,y,s,sz=18,c=INK,w=400,a='start'): return f'<text x="{x}" y="{y}" font-size="{sz}" fill="{c}" font-weight="{w}" text-anchor="{a}">{s}</text>'
def anim(attr,vals,kt,dur,extra=''): return f'<animate attributeName="{attr}" values="{vals}" keyTimes="{kt}" dur="{dur}s" repeatCount="indefinite" {extra}/>'
# DINESH letters
FONT={'D':['11110','10001','10001','10001','10001','10001','11110'],'I':['11111','00100','00100','00100','00100','00100','11111'],'N':['10001','11001','11001','10101','10011','10011','10001'],'E':['11111','10000','10000','11110','10000','10000','11111'],'S':['01111','10000','10000','01110','00001','00001','11110'],'H':['10001','10001','10001','11111','10001','10001','10001']}
lit={(li*6+c,r) for li,ch in enumerate('DINESH') for r,row in enumerate(FONT[ch]) for c,v in enumerate(row) if v=='1'}
NIGHT='#0f1530'; SH=['#232c52','#2f3f8f','#4656d6','#6f7dff','#a9b2ff']
pos=lambda c,r:(36+c*22,92+r*22)
def head(t,s): return T(28,42,t,26,'#fff',700)+T(28,66,s,15,'#aab1d6')
# black hole
b=head('Black hole','my commits get swallowed, then come back as my name')
cx,cy=420,190
b+=f'<g><circle cx="{cx}" cy="{cy}" r="0" fill="#000" stroke="{CO}" stroke-width="6">'+anim('r','0;0;62;62;0;0','0;0.08;0.2;0.42;0.5;1',10)+'</circle></g>'
for c in range(35):
    for r in range(7):
        x,y=pos(c,r); col=SH[LEVELS.get((c,r),0)]
        dx,dy=x+9-cx,y+9-cy; a=math.atan2(dy,dx); d=math.hypot(dx,dy)
        def sp(k,turn): return f'{cx+d*k*math.cos(a+turn)-9:.0f} {cy+d*k*math.sin(a+turn)-9:.0f}'
        j=random.random()*0.05
        tw=(1-min(d,420)/520)*2.2
        pts=[f'{x} {y}',f'{x} {y}']+[sp(k,n*(0.55+tw)) for n,k in enumerate([.72,.48,.3,.16,.05],1)]+[f'{x} {y}',f'{x} {y}']
        end=AM if (c,r) in lit else '#1b2242'
        b+=f'<rect width="18" height="18" rx="4" fill="{col}" x="0" y="0" transform="translate({x} {y})"><animateTransform attributeName="transform" type="translate" values="{";".join(pts)}" keyTimes="0;{0.1+j:.3f};{0.16+j:.3f};{0.22+j:.3f};{0.28+j:.3f};{0.34+j:.3f};{0.40+j:.3f};{0.56+j:.3f};1" dur="10s" repeatCount="indefinite"/>'+anim('fill',f'{col};{col};{end};{end};{col}',f'0;0.44;0.6;0.92;1',10)+'</rect>'
b+=f'<circle cx="{cx}" cy="{cy}" r="0" fill="none" stroke="#fff" stroke-width="8" opacity="0">'+anim('r','0;0;430;430','0;0.45;0.6;1',10)+anim('opacity','0;0;0.9;0;0','0;0.44;0.46;0.6;1',10)+'</circle>'
hole=svg(840,270,b,NIGHT)
os.makedirs('assets',exist_ok=True)
open('assets/blackhole.svg','w').write(hole)
