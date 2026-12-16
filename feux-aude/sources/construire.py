from pathlib import Path
import pandas as pd,json,base64
p=pd.read_csv('pixels.csv')
points={k:v[['capteur','longitude','latitude']].values.tolist() for k,v in p.groupby('acq_date')}
s=Path('modele.html').read_text()
for tag,name in [('WINDOWSHERE','fenetres'),('SCORESHERE','scores'),('COMPHERE','comparaison')]:
    s=s.replace(tag,pd.read_csv(name+'.csv').to_json(orient='records'))
for tag,value in [('DATAHERE',pd.read_csv('jours.csv').to_json(orient='values')),('POINTSHERE',json.dumps(points)),('MAPHERE',Path('contour.json').read_text()),('CSVHERE',json.dumps(pd.read_csv('jours.csv').assign(exclu=lambda x:x.date.isin(pd.read_csv('lacunes.csv').date)).to_csv(index=False))),('PDFHERE',base64.b64encode(Path('Aude.pdf').read_bytes()).decode())]:
    s=s.replace(tag,value)
Path('index.html').write_text(s)
