import os
BUILD=os.environ.get('BUILD_DIR','.')+'/'
import re,zipfile,shutil
X=BUILD
z=zipfile.ZipFile(X+'ref.docx'); files={n:z.read(n) for n in z.namelist()}
s=files['word/styles.xml'].decode()
NAVY='1F3A5F';TEAL='2A7F8E';GREY='5B6670'
def setstyle(sid,xml):
    global s
    pat=re.compile(r'<w:style [^>]*w:styleId="%s".*?</w:style>'%sid,re.S)
    if pat.search(s): s=pat.sub(lambda m:xml,s,count=1)
    else: s=s.replace('</w:styles>',xml+'\n</w:styles>')
# document defaults
s=re.sub(r'<w:docDefaults>.*?</w:docDefaults>','''<w:docDefaults><w:rPrDefault><w:rPr><w:rFonts w:ascii="Calibri" w:hAnsi="Calibri" w:eastAsia="Calibri" w:cs="Calibri"/><w:sz w:val="21"/><w:szCs w:val="21"/><w:lang w:val="en-GB" w:eastAsia="en-US" w:bidi="ar-SA"/></w:rPr></w:rPrDefault><w:pPrDefault><w:pPr><w:spacing w:after="100" w:line="276" w:lineRule="auto"/></w:pPr></w:pPrDefault></w:docDefaults>''',s,flags=re.S)
def para(sid,name,based='Normal',nxt=None,ppr='',rpr='',custom=False):
    return '<w:style w:type="paragraph" %sw:styleId="%s"><w:name w:val="%s"/><w:basedOn w:val="%s"/>%s<w:qFormat/><w:pPr>%s</w:pPr><w:rPr>%s</w:rPr></w:style>'%('w:customStyle="1" ' if custom else '',sid,name,based,('<w:next w:val="%s"/>'%nxt) if nxt else '',ppr,rpr)
setstyle('BodyText',para('BodyText','Body Text',ppr='<w:spacing w:before="60" w:after="100"/>'))
setstyle('FirstParagraph',para('FirstParagraph','First Paragraph','BodyText','BodyText',custom=True))
setstyle('Compact',para('Compact','Compact','BodyText',ppr='<w:spacing w:before="20" w:after="40"/>',custom=True))
setstyle('Title',para('Title','Title','Normal','Subtitle','<w:keepNext/><w:pBdr><w:bottom w:val="single" w:sz="18" w:space="10" w:color="%s"/></w:pBdr><w:spacing w:before="3000" w:after="240" w:line="240" w:lineRule="auto"/>'%TEAL,'<w:b/><w:color w:val="%s"/><w:sz w:val="68"/><w:szCs w:val="68"/>'%NAVY))
setstyle('Subtitle',para('Subtitle','Subtitle','Normal','BodyText','<w:spacing w:before="120" w:after="240"/>','<w:color w:val="%s"/><w:sz w:val="32"/><w:szCs w:val="32"/>'%GREY))
setstyle('Author',para('Author','Author','Normal','BodyText','<w:spacing w:before="600" w:after="60"/>','<w:color w:val="%s"/><w:sz w:val="24"/>'%GREY))
setstyle('Date',para('Date','Date','Normal','BodyText','<w:spacing w:before="0" w:after="60"/>','<w:b/><w:color w:val="%s"/><w:sz w:val="24"/>'%NAVY))
setstyle('Heading1',para('Heading1','heading 1','Normal','BodyText','<w:keepNext/><w:keepLines/><w:pBdr><w:bottom w:val="single" w:sz="8" w:space="4" w:color="%s"/></w:pBdr><w:spacing w:before="360" w:after="140"/><w:outlineLvl w:val="0"/>'%TEAL,'<w:b/><w:color w:val="%s"/><w:sz w:val="40"/><w:szCs w:val="40"/>'%NAVY))
setstyle('Heading2',para('Heading2','heading 2','Normal','BodyText','<w:keepNext/><w:keepLines/><w:pBdr><w:bottom w:val="single" w:sz="12" w:space="6" w:color="%s"/></w:pBdr><w:spacing w:before="0" w:after="200"/><w:outlineLvl w:val="1"/>'%TEAL,'<w:b/><w:color w:val="%s"/><w:sz w:val="36"/><w:szCs w:val="36"/>'%NAVY))
setstyle('Heading3',para('Heading3','heading 3','Normal','BodyText','<w:keepNext/><w:keepLines/><w:spacing w:before="260" w:after="80"/><w:outlineLvl w:val="2"/>','<w:b/><w:color w:val="%s"/><w:sz w:val="27"/><w:szCs w:val="27"/>'%NAVY))
setstyle('Heading4',para('Heading4','heading 4','Normal','BodyText','<w:keepNext/><w:keepLines/><w:pBdr><w:left w:val="single" w:sz="24" w:space="6" w:color="%s"/></w:pBdr><w:shd w:val="clear" w:color="auto" w:fill="EDF4F6"/><w:spacing w:before="240" w:after="80"/><w:outlineLvl w:val="3"/>'%TEAL,'<w:b/><w:color w:val="%s"/><w:sz w:val="23"/><w:szCs w:val="23"/>'%NAVY))
setstyle('Hyperlink','<w:style w:type="character" w:styleId="Hyperlink"><w:name w:val="Hyperlink"/><w:basedOn w:val="DefaultParagraphFont"/><w:rPr><w:color w:val="1F5FA8"/><w:u w:val="single"/></w:rPr></w:style>')
setstyle('TableText',para('TableText','Table Text','Normal',ppr='<w:spacing w:before="30" w:after="30" w:line="252" w:lineRule="auto"/>',rpr='<w:sz w:val="17"/><w:szCs w:val="17"/>',custom=True))
setstyle('ContentsTitle',para('ContentsTitle','Contents Title','Normal','Normal','<w:keepNext/><w:pBdr><w:bottom w:val="single" w:sz="8" w:space="4" w:color="%s"/></w:pBdr><w:spacing w:before="0" w:after="200"/>'%TEAL,'<w:b/><w:color w:val="%s"/><w:sz w:val="40"/>'%NAVY,custom=True))
setstyle('LinkList',para('LinkList','Link List','Normal',ppr='<w:spacing w:before="0" w:after="30"/><w:ind w:left="200" w:hanging="200"/>',rpr='<w:sz w:val="15"/><w:szCs w:val="15"/>',custom=True))
setstyle('ContentsItem',para('ContentsItem','Contents Item','Normal',ppr='<w:spacing w:before="40" w:after="40"/><w:ind w:left="280"/>',rpr='<w:sz w:val="22"/>',custom=True))
setstyle('Table','''<w:style w:type="table" w:default="1" w:styleId="Table"><w:name w:val="Table"/><w:basedOn w:val="TableNormal"/><w:uiPriority w:val="59"/><w:qFormat/><w:tblPr><w:tblInd w:w="0" w:type="dxa"/><w:tblBorders><w:top w:val="single" w:sz="6" w:space="0" w:color="%s"/><w:bottom w:val="single" w:sz="6" w:space="0" w:color="%s"/><w:insideH w:val="single" w:sz="4" w:space="0" w:color="C9D1D9"/></w:tblBorders><w:tblCellMar><w:top w:w="40" w:type="dxa"/><w:left w:w="90" w:type="dxa"/><w:bottom w:w="40" w:type="dxa"/><w:right w:w="90" w:type="dxa"/></w:tblCellMar></w:tblPr><w:tblStylePr w:type="firstRow"><w:rPr><w:b/><w:color w:val="FFFFFF"/></w:rPr><w:tcPr><w:shd w:val="clear" w:color="auto" w:fill="%s"/><w:vAlign w:val="center"/></w:tcPr></w:tblStylePr></w:style>'''%(NAVY,NAVY,NAVY))
files['word/styles.xml']=s.encode()
zo=zipfile.ZipFile(X+'ref_custom.docx','w',zipfile.ZIP_DEFLATED)
for n,b in files.items(): zo.writestr(n,b)
zo.close(); print('ref ok')
