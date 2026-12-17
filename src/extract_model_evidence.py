"""Offline evidence refresh. Requires openpyxl and a separately supplied workbook.
Do not copy the source workbook or declaration identifiers into website files.
"""
import json,re,sys
from pathlib import Path
import openpyxl
from model_seeds import S

def main(file):
 data=openpyxl.load_workbook(file,read_only=True,data_only=True)['Original_Data']
 months={f'{m:02}/2024' for m in range(7,13)}|{f'{m:02}/2025' for m in range(1,7)}
 rows=list(dict.fromkeys(r for r in data.iter_rows(min_row=2,values_only=True) if str(r[9]).strip() in months))
 records=[]
 for k,b,name,cat,kind,pattern,url,sku,solution in S:
  hits=[r for r in rows if pattern and re.search(pattern,' '.join(str(r[11] or '').split()),re.I)]
  if pattern and not hits:
   print('No match, excluded:',k)
   continue
  if not pattern: assert url
  counts={'declarations':len({r[5] for r in hits if r[5]}),'importers':len({r[0] for r in hits if r[0]})} if pattern else {}
  records.append(dict(id=k,brand=b,model=name,category=cat,type=kind,evidence='sample' if pattern else 'oem',url=url,sku=sku,solution=solution,**counts))
 out=Path(__file__).parent/'model_catalogue.json'
 out.write_text(json.dumps(dict(sample={'period':'July 2024–June 2025','lines':len(rows),'declarations':len({r[5] for r in rows if r[5]}),'importers':len({r[0] for r in rows if r[0]})},models=records),indent=2,ensure_ascii=False)+'\n')
 print('Model references:',len(records),'Historical:',sum(r['evidence']=='sample' for r in records),'OEM only:',sum(r['evidence']=='oem' for r in records))
 for r in records:print(r['id'],r.get('declarations'),r.get('importers'))
if __name__=='__main__': main(sys.argv[1])
