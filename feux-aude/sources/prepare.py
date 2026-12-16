import json
from pathlib import Path
import numpy as np
import pandas as pd
from matplotlib.path import Path as Polygon
stations=[11069001,11203004,11262005]
def meteo():
    cols=['AAAAMMJJ','NUM_POSTE','RR','TX','FFM']
    x=pd.concat([pd.read_csv(f,sep=';',usecols=cols) for f in sorted(Path('data').glob('*.gz'))])
    x=x[x.NUM_POSTE.isin(stations)&x.AAAAMMJJ.between(20120101,20251231)].copy()
    x['date']=pd.to_datetime(x.AAAAMMJJ.astype(str))
    assert not x.duplicated(['date','NUM_POSTE']).any()
    days=pd.date_range('2012-01-01','2025-12-31')
    def aggregate(col,n,method):
        z=x.pivot(index='date',columns='NUM_POSTE',values=col).reindex(days)
        z=getattr(z.shift(2).rolling(n),method)()
        return z.median(axis=1).where(z.count(axis=1)>=2)
    d=pd.DataFrame({'chaleur':aggregate('TX',3,'mean'),'sec':-aggregate('RR',21,'sum'),
                    'vent':aggregate('FFM',1,'mean')})
    return d[d.index.month.isin([6,7,8,9])]
d=meteo().round(8)
d.columns=['temperature','pluie','vent']
d.pluie=-d.pluie+0.
g=json.loads(Path('data/aude.json').read_text())['geometry']
assert g['type']=='Polygon'
pts=[]
for cap,prefix in [('VIIRS',''),('MODIS','m')]:
    for y in range(2012,2026):
        x=pd.read_csv(f'data/{prefix}{y}.csv',low_memory=False)
        xy=x[['longitude','latitude']].values
        keep=Polygon(g['coordinates'][0]).contains_points(xy)
        for hole in g['coordinates'][1:]:
            keep &= ~Polygon(hole).contains_points(xy)
        x=x[keep & (x.type==0) & x.acq_date.isin(d.loc[str(y)].index.strftime('%Y-%m-%d'))].copy()
        x['capteur']=cap
        pts.append(x[['acq_date','capteur','longitude','latitude','confidence']])
p=pd.concat(pts)
p.to_csv('pixels.csv',index=False)
for k in ['VIIRS','MODIS','VIIRS_filtre']:
    q=p[p.capteur==k] if k!='VIIRS_filtre' else p[(p.capteur=='VIIRS')&p.confidence.isin(['n','h'])]
    d[k]=pd.to_datetime(q.acq_date).value_counts().reindex(d.index,fill_value=0)
assert len(d)==1708 and not d.isna().any().any()
d.to_csv('jours.csv',index_label='date')
Path('contour.json').write_text(json.dumps(g['coordinates'][0]))
