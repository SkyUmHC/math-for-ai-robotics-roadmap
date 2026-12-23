import os
BUILD=os.environ.get('BUILD_DIR','.')+'/'
import re,subprocess
X=BUILD
body=open(X+'body.md').read()
k=body.index('# Key idea of this roadmap')
intro,rest=body[:k].strip(),body[k:]
cover=r'''```{=latex}
\begin{titlepage}
\thispagestyle{empty}
\vspace*{3.2cm}
{\raggedright\sffamily\bfseries\fontsize{36}{42}\selectfont\color{navy} Mathematics for AI\\ and Robotics\par}
\vspace{0.5cm}
{\color{teal}\rule{\textwidth}{1.6pt}}\par
\vspace{0.4cm}
{\raggedright\sffamily\fontsize{15}{20}\selectfont\color{greyt} A 16-week mathematics roadmap\\ with weekly learning plans\par}
\vspace{1.6cm}
{\sffamily\color{greyt} Curriculum working draft\par}
{\sffamily\bfseries\large\color{navy} Version 2.7 \textperiodcentered{} 23 December 2026\par}
\vspace{1.2cm}
```

'''
cover+=intro+r'''

```{=latex}
\end{titlepage}
\setcounter{tocdepth}{2}
\renewcommand{\contentsname}{Contents}
{\hypersetup{linkcolor=navy}\tableofcontents}
\clearpage
```

'''
rest=rest.replace('# 16-week course map','```{=latex}\n\\clearpage\n```\n\n# 16-week course map',1)
for hd in ('# How this roadmap differs from a normal one',):
    rest=rest.replace(hd,'```{=latex}\n\\clearpage\n```\n\n'+hd,1)
rest=rest.replace('\n### Resources\n','\n```{=latex}\n\\Needspace{14\\baselineskip}\n```\n\n### Resources\n')
rest=rest.replace('\n# Design decisions','\n```{=latex}\n\\needspace{10\\baselineskip}\n```\n\n# Design decisions',1)
rest=rest.replace('# Weekly plans','```{=latex}\n\\clearpage\\weekpagebreaks\n```\n\n# Weekly plans',1)
rest=rest.replace('LINKLISTSTART','```{=latex}\n\\begingroup\\sffamily\\scriptsize\\raggedright\\setlength{\\parskip}{0pt}\\setlength{\\emergencystretch}{3em}\\vspace{2pt}\n```\n').replace('LINKLISTEND','\n```{=latex}\n\\endgroup\n```\n')
open(X+'pdf_in.md','w').write(cover+rest)
subprocess.run(['pandoc',X+'pdf_in.md','-f','markdown+smart','--lua-filter='+X+'hdr.lua','-s','-t','latex','--pdf-engine=pdflatex',
 '-V','documentclass=article','-V','classoption=table,dvipsnames','-V','geometry:a4paper,margin=2cm,bottom=2.2cm','-V','fontsize=11pt',

 '-V','lang=en-GB','-H',X+'pdf_header.tex','-o',X+'out.tex'],check=True)
t=open(X+'out.tex').read()
n=t.count('\\toprule\\noalign{}')
t=t.replace('\\toprule\\noalign{}','\\toprule\\noalign{}\\rowcolor{navy}')
# a header of two or more lines rose above its coloured band; a little space inside each header cell covers it
t=t.replace('\\raggedright\n\\textcolor{white}','\\raggedright\\vspace*{3pt}\n\\textcolor{white}')
open(X+'out.tex','w').write(t); print('header rows',n)
