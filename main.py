from docxtpl import DocxTemplate
from docx2pdf import convert as docx2pdf
import pandas 
from pathlib import Path
import os, re, glob, traceback
from datetime import datetime

ERRORLOG = ""

def find(patter): return filter(lambda p: Path(p).name[0] != '~', glob.glob(patter))

def main():
  global ERRORLOG
  try: 
    template_files = set(find('./*.docx'))
    excel_files = find('./*.xlsx')
    output_dir = Path('./fertig/word') 
    output_dir_pdf = Path('./fertig') 

    os.makedirs(output_dir, exist_ok=True)

    for excel_file in excel_files:
      data = pandas.read_excel(excel_file)

      for _rowi,row in data.iterrows():
        try: 
          row = row.to_dict()

          K,V = 'SemKue', 'HR'
          tfs = set(filter(lambda tf: Path(tf).name.find(f'{{{K}={V}}}') != -1, template_files))
          if row[K]!=V: tfs = template_files - tfs

          for template_file in tfs:  
            template = DocxTemplate(template_file)
            for k,v in row.items():
              # Fix numbers that potentially got ignored
              if isinstance(v, str) and (m:=re.match(r'^\s*([0-9]+)\s*$', v)): row[k] = int(m.group(1))
              if isinstance(v, str) and (m:=re.match(r'^\s*([0-9]+(\.|\,)[0-9]+)\s*$', v)): row[k] = float(m.group(1))

              # Spezielle Berechnungen und Formatierungen
              if isinstance(v, float): row[k] = f'{v:.2f}'  # (ALLE) Fließkommazahlen als x.xx formatieren
              if isinstance(v, pandas.Timestamp): row[k] = v.strftime('%d.%m.%Y')  # Datum schön formatieren

            file_name = Path(template_file).name.split('--',1)[-1].strip()
            
            while (m:=re.match(r'.*(\{+\s*(.*)\s*}+)', file_name)):
              file_name = file_name.replace(m.group(1), str(row[m.group(2).split('=')[0]]))

            print('rendering', file_name)
            template.render(context=row)
            if os.path.exists(p:=Path(f"{output_dir}/{file_name}")): print('WARNING: Overwriting already existing')
            template.save(p)

            docx2pdf(Path(f"{output_dir}/{file_name}"), Path(f"{output_dir_pdf}/{file_name}".removesuffix('.docx') + '.pdf'))
        except Exception as e: 
          ERRORLOG += f'Error in row {_rowi} in {excel_file}: {e}\n{traceback.format_exc()}\n'
          print(f'Error in row {_rowi} in {excel_file}: {e}')
  
  except Exception as e: 
    ERRORLOG += str(e.__class__) + ' ' + str(e) + '\n' + traceback.format_exc()
    print(e)
  
  if ERRORLOG: 
    ERRORLOG = str(datetime.now()) + '\n' + ERRORLOG
    with open('ERROR.log', 'w') as f: f.write(ERRORLOG)

if __name__ == '__main__': main()
