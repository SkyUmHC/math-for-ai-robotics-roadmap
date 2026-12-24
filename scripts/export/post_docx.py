import os
BUILD=os.environ.get('BUILD_DIR','.')+'/'
import re,zipfile
X=BUILD
z=zipfile.ZipFile(X+'raw.docx'); f={n:z.read(n) for n in z.namelist()}
d=f['word/document.xml'].decode()
NAVY='1F3A5F'
# tables: cell paragraph style + explicit header styling
def fix_tbl(m):
    t=m.group(0).replace('<w:pStyle w:val="Compact" />','<w:pStyle w:val="TableText" />')
    r=re.search(r'<w:tr>.*?</w:tr>',t,re.S)
    if r:
        row=r.group(0)
        row=row.replace('<w:tcPr />','<w:tcPr><w:shd w:val="clear" w:color="auto" w:fill="%s"/><w:vAlign w:val="center"/></w:tcPr>'%NAVY)
        row=row.replace('<w:r><w:t ','<w:r><w:rPr><w:b/><w:color w:val="FFFFFF"/></w:rPr><w:t ')
        row=row.replace('<w:trPr><w:tblHeader w:val="true" /></w:trPr>','<w:trPr><w:cantSplit/><w:tblHeader/></w:trPr>')
        t=t.replace(r.group(0),row,1)
    return t
d,nt=re.subn(r'<w:tbl>.*?</w:tbl>',fix_tbl,d,flags=re.S)
def brk(m):
    p=m.group(0)
    t=''.join(re.findall(r'<w:t[^>]*>([^<]*)</w:t>',p))
    if 'Heading2' in p[:80]:
        mm=re.match(r'Week (\d+)\.',t)
        if mm and mm.group(1)!='1': p=p.replace('<w:pStyle w:val="Heading2" />','<w:pStyle w:val="Heading2" /><w:pageBreakBefore />',1)
    elif 'Heading1' in p[:80] and t.startswith('Weekly plans'):
        p=p.replace('<w:pStyle w:val="Heading1" />','<w:pStyle w:val="Heading1" /><w:pageBreakBefore />',1)
    return p
d=re.sub(r'<w:p><w:pPr><w:pStyle w:val="Heading[12]" />.*?</w:p>',brk,d,flags=re.S)
sect='<w:sectPr><w:footerReference w:type="default" r:id="rIdFooter1"/><w:pgSz w:w="11906" w:h="16838"/><w:pgMar w:top="1134" w:right="1134" w:bottom="1134" w:left="1134" w:header="567" w:footer="567" w:gutter="0"/></w:sectPr>'
assert d.count('<w:sectPr />')==1
d=d.replace('<w:sectPr />',sect)
if 'xmlns:r=' not in d[:2000]: raise SystemExit('no r namespace')
f['word/document.xml']=d.encode()
footer='''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:ftr xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><w:p><w:pPr><w:pBdr><w:top w:val="single" w:sz="4" w:space="6" w:color="C9D1D9"/></w:pBdr><w:tabs><w:tab w:val="right" w:pos="9638"/></w:tabs><w:spacing w:after="0"/></w:pPr><w:r><w:rPr><w:color w:val="5B6670"/><w:sz w:val="17"/></w:rPr><w:t xml:space="preserve">Mathematics for AI and Robotics · Version 2.8 · 24 December 2026</w:t></w:r><w:r><w:rPr><w:color w:val="5B6670"/><w:sz w:val="17"/></w:rPr><w:tab/><w:t xml:space="preserve">Page </w:t></w:r><w:r><w:rPr><w:color w:val="5B6670"/><w:sz w:val="17"/></w:rPr><w:fldChar w:fldCharType="begin"/></w:r><w:r><w:rPr><w:color w:val="5B6670"/><w:sz w:val="17"/></w:rPr><w:instrText xml:space="preserve"> PAGE </w:instrText></w:r><w:r><w:rPr><w:color w:val="5B6670"/><w:sz w:val="17"/></w:rPr><w:fldChar w:fldCharType="separate"/></w:r><w:r><w:rPr><w:color w:val="5B6670"/><w:sz w:val="17"/></w:rPr><w:t>1</w:t></w:r><w:r><w:rPr><w:color w:val="5B6670"/><w:sz w:val="17"/></w:rPr><w:fldChar w:fldCharType="end"/></w:r></w:p></w:ftr>'''
f['word/footer1.xml']=footer.encode()
ct=f['[Content_Types].xml'].decode()
ct=ct.replace('</Types>','<Override PartName="/word/footer1.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml"/></Types>')
f['[Content_Types].xml']=ct.encode()
rl=f['word/_rels/document.xml.rels'].decode()
rl=rl.replace('</Relationships>','<Relationship Id="rIdFooter1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/footer" Target="footer1.xml"/></Relationships>')
f['word/_rels/document.xml.rels']=rl.encode()
out=BUILD+'Mathematics_for_AI_and_Robotics_Roadmap_v2.docx'
zo=zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED)
for n in ['[Content_Types].xml']+[k for k in f if k!='[Content_Types].xml']: zo.writestr(n,f[n])
zo.close(); print('tables',nt,'written')
