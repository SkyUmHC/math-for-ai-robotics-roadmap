import os
BUILD=os.environ.get('BUILD_DIR','.')+'/'
import json,re,subprocess,zipfile,shutil,os
X=BUILD
weeks=json.load(open(X+'weeks.json'))
body=open(X+'body.md').read()
# split intro (before first '# Design decisions')
k=body.index('# Key idea of this roadmap')
intro,rest=body[:k],body[k:]
contents='''```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

::: {custom-style="ContentsTitle"}
Contents
:::

::: {custom-style="ContentsItem"}
[Key idea](#key-idea-of-this-roadmap) · [Key strengths](#key-strengths) · [How it differs](#how-this-roadmap-differs-from-a-normal-one) · [Why learn this mathematics](#why-learn-this-mathematics) · [How a teacher teaches](#how-a-teacher-teaches-with-this-roadmap) · [Design decisions](#design-decisions) · [Study allocation](#study-allocation) · [How to read a weekly plan](#how-to-read-a-weekly-plan) · [18-week course map](#week-course-map) · [Conventions and resource use](#conventions-and-resource-use) · [Verification labels](#verification-labels)
:::

::: {custom-style="ContentsItem"}
**Weekly plans**
:::

'''
for n,t in weeks:
    num,title=t.split('. ',1)
    contents+='::: {custom-style="ContentsItem"}\n[%s](#week%s)\n:::\n\n'%(t,n)
contents+='```{=openxml}\n<w:p><w:r><w:br w:type="page"/></w:r></w:p>\n```\n\n'
yaml='''---
title: "Mathematics for AI and Robotics"
subtitle: "An 18-week mathematics roadmap with weekly learning plans"
author: "Curriculum working draft"
date: "Version 2.2 · 18 December 2026"
lang: en-GB
---

'''
# explicit ids for front sections
rest=rest.replace('# Design decisions','# Design decisions {#design-decisions}',1).replace('# Study allocation','# Study allocation {#study-allocation}',1).replace('# How to read a weekly plan','# How to read a weekly plan {#how-to-read-a-weekly-plan}',1).replace('# 18-week course map','# 18-week course map {#week-course-map}',1).replace('# Conventions and resource use','# Conventions and resource use {#conventions-and-resource-use}',1).replace('## Verification labels','## Verification labels {#verification-labels}',1)
rest=rest.replace('LINKLISTSTART','::: {custom-style="LinkList"}').replace('LINKLISTEND',':::')
open(X+'docx_in.md','w').write(yaml+intro+contents+rest)
subprocess.run(['pandoc',X+'docx_in.md','-f','markdown+smart','-t','docx','--reference-doc='+X+'ref_custom.docx','-o',X+'raw.docx'],check=True)
print('pandoc ok')
