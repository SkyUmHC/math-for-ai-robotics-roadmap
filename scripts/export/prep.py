import os
BUILD=os.environ.get('BUILD_DIR','.')+'/'
import re,sys
src=BUILD+'roadmap.md'
L=open(src).read().split('\n')
wk=[i for i,l in enumerate(L) if l=='## Weekly plans'][0]

# ---- visible link lists per week (inserted before "**Known gaps.**")
def linklist(sec):
    items={}  # url -> [label, [ids]]
    order=[]
    def add(rid,label,url):
        url=url.rstrip('.,;')
        if url not in items: items[url]=[label,[]]; order.append(url)
        if rid not in items[url][1]: items[url][1].append(rid)
    for l in sec:
        m=re.match(r'^\| (W\d\d[VREA]\w*) \|',l)
        if m:
            for lab,u in re.findall(r'\[([^\]]+)\]\((https?://[^)\s]+)\)',l): add(m.group(1),lab,u)
        elif l.startswith('**Solved practice.**'):
            for lab,u in re.findall(r'\[([^\]]+)\]\((https?://[^)\s]+)\)',l): add('Solved practice',lab,u)
    return order,items
newL=[];i=0
wkstart=[j for j,l in enumerate(L) if re.match(r'^### Week \d+\.',l)]+[len(L)]
for a,b in zip(wkstart[:-1],wkstart[1:]):
    pass
res=[];cur=None
secs={}
for j,l in enumerate(L):
    if re.match(r'^### Week \d+\.',l): cur=j
    secs.setdefault(cur,[]).append(l)
nl=[]
for key,sec in secs.items():
    if key is None: nl+=sec; continue
    order,items=linklist(sec)
    out2=[];done=False
    for l in sec:
        if l.startswith('**Known gaps.**') and not done and order:
            out2+=['LINKLISTSTART','**Links used in this week**, printed in full:','']
            for ix,u in enumerate(order):
                lab,ids=items[u]
                out2.append('%s · %s: <%s>%s'%(', '.join(ids),lab,u,'\\' if ix<len(order)-1 else ''))
            out2+=['LINKLISTEND','']
            done=True
        out2.append(l)
    if order and not done: print('NO KNOWN GAPS in',sec[0])
    nl+=out2
L=nl
wk=[i for i,l in enumerate(L) if l=='## Weekly plans'][0]
out=[];weeks=[]
front_h1={'Key idea of this roadmap','Key strengths','How this roadmap differs from a normal one','Why learn this mathematics','How a teacher teaches with this roadmap','Design decisions','Study allocation','How to read a weekly plan'}
for i,l in enumerate(L):
    if i<3: continue   # title, blank, "Working draft" line (replaced by cover)
    if re.match(r'^<a id=.*></a>$',l) or l.strip()=='---': continue
    m=re.match(r'^(#+) (.*)$',l)
    if m:
        h,t=len(m.group(1)),m.group(2)
        if i<wk:
            if h==3 and t in ('16-week course map','Conventions and resource use'): l='# '+t
            elif h==4 and t in front_h1: l='# '+t
            elif h==4: l='## '+t
        else:
            if l=='## Weekly plans': l='# Weekly plans'
            elif h==3 and t.startswith('Week '):
                n=re.match(r'Week (\d+)',t).group(1); weeks.append((n,t)); l='## %s {#week%s}'%(t,n)
            elif h==4:
                mm=re.match(r'Week \d+\. Daily study: (Days \d)-(\d)$',t)
                l='### '+('Daily plan: %s–%s'%(mm.group(1),mm.group(2)) if mm else t)
            elif h==5: l='#### '+t
    out.append(l)
body='\n'.join(out)
body=body.replace('Days 1-3','Days 1–3').replace('Days 4-6','Days 4–6')
open(BUILD+'body.md','w').write(body)
import json;json.dump(weeks,open(BUILD+'weeks.json','w'))
print(len(out),len(weeks))

# ---- table column widths (relative widths come from the separator dashes)
body=open('body.md').read().split('\n')
W={5:[9,37,14,15,25],4:[9,36,28,27],3:[40,45,15],2:[42,58]}
H={'Aspect':[18,36,46],'Days it can replace, and topic':[8,29,28,16,19],'Block (weeks)':[22,36,42],'Step':[22,38,40]}
for i,l in enumerate(body):
    if re.match(r'^\|[-| :]+\|$',l):
        n=l.count('|')-1
        hc=[c.strip() for c in body[i-1].strip('|').split('|')]
        hd=hc[0] if hc[0]!='ID' else (hc[2] if len(hc)>2 else 'ID')
        ws=H.get(hd) or W.get(n)
        if ws: body[i]='|'+'|'.join('-'*(w*2) for w in ws)+'|'
open('body.md','w').write('\n'.join(body))

# ---- split Task/Check lettered parts into lists
body=open('body.md').read().split('\n')
res=[];nsplit=0
for l in body:
    m=re.match(r'^(\*\*(?:Task|Check)\.\*\*) (.*)$',l)
    if not m: res.append(l); continue
    head,text=m.group(1),' '+m.group(2)
    pos=[];last=0
    for ch in 'abcdefg':
        i=text.find(' (%s) '%ch,last)
        if i<0: break
        pos.append(i); last=i+4
    if len(pos)<2 or text[pos[0]:pos[0]+5]!=' (a) ':
        res.append(l); continue
    pre=text[:pos[0]].strip()
    items=[text[pos[k]:(pos[k+1] if k+1<len(pos) else len(text))].strip() for k in range(len(pos))]
    res.append(head+(' '+pre if pre else '')); res.append('')
    res.extend(items); res.append(''); nsplit+=1
open('body.md','w').write('\n'.join(res))
print('split',nsplit)
