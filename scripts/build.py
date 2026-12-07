"""Build a portable static site; keep private source archives out of deployment."""
from pathlib import Path
import shutil,re,html,json
root=Path(__file__).resolve().parents[1]
out=root/'dist'
if out.exists():shutil.rmtree(out)
out.mkdir()
queue=[p for p in root.glob('*.html') if p.name!='index-first-draft.html']+[root/'case-gallery.css']
seen=set()
while queue:
 p=queue.pop()
 if p in seen:continue
 seen.add(p)
 if not p.exists():raise SystemExit(f'Missing asset: {p}')
 dest=out/p.relative_to(root);dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,dest)
 if p.suffix not in ['.html','.css','.js','.json']:continue
 s=html.unescape(p.read_text())
 refs=re.findall(r'''(?:src|href)=["']([^"']+)["']''',s)+re.findall(r'''["'](assets/[^"']+)["']''',s)
 for ref in refs:
  if ref.startswith(('data:','http:','https:','mailto:','tel:','#')):continue
  ref=ref.split('#')[0].split('?')[0]
  if ref:queue.append(root/ref)
(out/'.nojekyll').touch()
print(f'Built {len(seen)} files, {sum(p.stat().st_size for p in out.rglob("*") if p.is_file())/1024/1024:.1f} MB')
