"""Build a self-contained static site without publishing raw workbooks."""
from pathlib import Path
import shutil,json
root=Path(__file__).resolve().parents[1]
out=root/'dist'
out.mkdir(exist_ok=True)
d=json.loads((root/'data/processed/healthcare_workforce_v2.json').read_text())
assert d['metadata']['schema_version']==2
assert len(d['occupations'])==73
assert sum(r['model_eligible'] for r in d['occupations'])==62
shutil.copy2(root/'index.html',out/'index.html')
shutil.copytree(root/'website',out/'website',dirs_exist_ok=True)
(out/'data/processed').mkdir(parents=True,exist_ok=True)
shutil.copy2(root/'data/processed/healthcare_workforce_v2.json',out/'data/processed/healthcare_workforce_v2.json')
(out/'.nojekyll').touch()
print('Built dist/: website assets and validated v2 dataset only.')

shutil.copy2(root/"data/processed/work_activities_extension.json",out/"data/processed/work_activities_extension.json")

# UC-themed showcase site for presentations (reads ../data/processed/healthcare_workforce_v2.json)
if (root/"showcase").exists():
    shutil.copytree(root/"showcase",out/"showcase",dirs_exist_ok=True)
if (root/"demo.html").exists():
    shutil.copy2(root/"demo.html",out/"demo.html")
if (root/"presenter.html").exists():
    shutil.copy2(root/"presenter.html",out/"presenter.html")
