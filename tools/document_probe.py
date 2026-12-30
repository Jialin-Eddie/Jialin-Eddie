"""python tools/document_probe.py /path/to/DocTranslate ; uses a fresh temporary directory."""
from pathlib import Path
import sys, tempfile, subprocess, json, fitz
scripts=Path(sys.argv[1]).resolve()/'.claude/workflows/pdf-translate/scripts'
with tempfile.TemporaryDirectory() as d:
 w=Path(d)
 def run(name,*args):
  p=subprocess.run([sys.executable,str(scripts/(name+'.py')),'--workdir',d,*args],capture_output=True,text=True,encoding='utf8')
  if p.returncode not in (0,2) or (p.returncode and name not in ('qa_precheck','check_coverage')): raise RuntimeError(p.stderr+p.stdout)
  return p
 pdf=fitz.open()
 for i in range(1,7):
  page=pdf.new_page()
  assert page.insert_textbox((50,50,520,730),f'Page {i}\nItem | Price\nA | 20\n'+'Do not release the report before approval. Verify each table and retain the original invoice. '*5)>0
 pdf.save(w/'source.pdf')
 run('extract','--pdf',str(w/'source.pdf'))
 run('scan_ocr')
 run('make_chunks','--chunk-pages','2')
 m=json.loads((w/'manifest.json').read_text())
 assert [c["pages"] for c in m["chunks"]]==[[1,2],[3,4],[5,6]]
 results={}
 t=w/'translations'
 t.mkdir(exist_ok=True)
 for mode in ['clean','empty','reverse','missing']:
  for chunk in m['chunks']:
   path=t/(chunk['id']+'.md')
   if mode=='missing' and chunk['id']=='chunk_03':
    path.unlink()
    continue
   s=''
   for i in chunk['pages']:
    body=f'第{i}页\n项目 | 价格\nA | 20\n'+'获得批准之前不得发布报告。核对每一张表格并保留原始发票。'*5
    if i==5 and mode=='empty': body=''
    if i==5 and mode=='reverse': body=body.replace('不得','可以')
    s+=f'=== PAGE {i} ===\n{body}\n'
   path.write_text(s,encoding='utf8')
  c=run('check_coverage')
  q=run('qa_precheck','--out',str(w/'qa.json'))
  results[mode]=[c.returncode,q.returncode]
  if mode=='missing' and json.loads(c.stdout)['missingChunks']!=['chunk_03']:
   raise RuntimeError('missing chunk not localized')
  if mode=='clean':
   run('assemble','--out',str(w/'out'),'--format','both')
   for ext in ('.docx','.md'):
    if not (w/('out'+ext)).stat().st_size: raise RuntimeError('empty output')
 print(json.dumps(results,sort_keys=True))
