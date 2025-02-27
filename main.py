from docxtpl import DocxTemplate
from docx2pdf import convert as docx2pdf
import pandas 
from pathlib import Path
import os, re, glob, traceback


def find(patter): return filter(lambda p: Path(p).name[0] != '~', glob.glob(patter))

def main():
  template_files = set(find('./*.docx'))
  excel_files = find('./*.xlsx')
  output_dir = Path('./fertig/word') 
  output_dir_pdf = Path('./fertig') 

  os.makedirs(output_dir, exist_ok=True)

  for excel_file in excel_files:
    data = pandas.read_excel(excel_file)
    for _,row in data.iterrows():
      row = row.to_dict()

      K,V = 'SemKue', 'HR'
      tfs = set(filter(lambda tf: Path(tf).name.find(f'{{{K}={V}}}') != -1, template_files))
      if row[K]!=V: tfs = template_files - tfs

      for template_file in tfs:  
        template = DocxTemplate(template_file)
        for k,v in row.items():

          # Spezielle Berechnungen und Formatierungen
          if isinstance(v, float): row[k] = f'{v:.2f}'  # (ALLE) Fließkommazahlen als x.xx formatieren
          if isinstance(v, pandas.Timestamp): row[k] = v.strftime('%d.%m.%Y')  # Datum schön formatieren

        file_name = Path(template_file).name.split('--',1)[-1].strip()
        
        while (m:=re.match(r'.*(\{+\s*(.*)\s*}+)', file_name)):
          file_name = file_name.replace(m.group(1), str(row[m.group(2).split('=')[0]]))

        print('rendering', file_name)
        template.render(context=row)
        template.save(Path(f"{output_dir}/{file_name}"))

        docx2pdf(Path(f"{output_dir}/{file_name}"), Path(f"{output_dir_pdf}/{file_name}".removesuffix('.docx') + '.pdf'))


if __name__ == '__main__':
  try: main()
  except Exception as e: 
    with open('ERROR.log', 'w') as f: f.write(str(e.__class__) + ' ' + str(e) + '\n' + traceback.format_exc())
