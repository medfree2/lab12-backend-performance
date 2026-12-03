"""Regroupe les libellés des routes ; conserve les mesures JTL brutes intactes."""
from pathlib import Path
import csv, re, subprocess, sys, hashlib, json
framework,jmeter=sys.argv[1:]
root=Path('results');(root/'reports').mkdir(parents=True,exist_ok=True)
for scenario in ['read','crud']:
    source=root/'benchmarks'/f'{framework}-10-r1'/f'{scenario}.jtl'
    target=source.with_suffix('.routes.jtl')
    with source.open(newline='') as src,target.open('w',newline='') as dst:
        reader=csv.DictReader(src);writer=csv.DictWriter(dst,fieldnames=reader.fieldnames);writer.writeheader()
        count=0
        for row in reader:
            row['label']=re.sub(r'/api/products/\d+', '/api/products/{id}',row['label'])
            writer.writerow(row);count+=1
    # Seul le libellé change : durées, statuts, octets et horodatages restent identiques.
    metadata={'source':str(source),'sha256_source':hashlib.sha256(source.read_bytes()).hexdigest(),'samples':count,'traitement':'Regroupement des identifiants dans les libellés de route uniquement'}
    target.with_suffix('.json').write_text(json.dumps(metadata,ensure_ascii=False,indent=2))
    subprocess.run([jmeter,'-g',str(target),'-o',str(root/'reports'/f'{framework}-{scenario}')],check=True)
