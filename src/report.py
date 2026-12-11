import csv
from common import ROOT

def main():
    p=ROOT/'REPORT.md'
    original=p.read_text(encoding='utf-8').split('\n## Yerli icra nəticələri')[0]
    sections=[]
    for f in sorted((ROOT/'results').glob('*.csv')):
        with f.open(encoding='utf-8') as stream:
            rows=list(csv.reader(stream))
        if rows:
            sections.append('### '+f.stem+'\n```text\n'+'\n'.join(' | '.join(r) for r in rows[:6])+f'\n```\nNəticə sayı: {len(rows)-1}')
    plan=ROOT/'results/index_benchmark.txt'
    if plan.exists(): sections.append('### İndeks benchmark\n```text\n'+plan.read_text(encoding='utf-8')+'\n```\nDuckDB analitik sorğularda tam skan seçə bilər; indeks sürət artımına zəmanət vermir.')
    p.write_text(original+'\n## Yerli icra nəticələri\n\n'+'\n\n'.join(sections)+'\n',encoding='utf-8')
    print('REPORT.md updated')
if __name__=='__main__': main()
