import pandas as pd,numpy as np,json
from matplotlib.path import Path
from pathlib import Path as File
stations={11:[11069001,11203004,11262005],34:[34154001,34301002,34239002],66:[66137003,66136001,66187006]}
d=pd.read_csv('jours.csv',parse_dates=['date']).set_index('date')
bad=pd.DatetimeIndex(pd.read_csv('lacunes.csv').date)
def polygon(dep):
    g=json.loads(File('data/aude.json' if dep==11 else f'brut/{dep}.json').read_text())['geometry']
    return [[Path(r) for r in poly] for poly in ([g['coordinates']] if g['type']=='Polygon' else g['coordinates'])]
shapes={dep:polygon(dep) for dep in stations}
frames=[]
for y in range(2012,2026):
 for pre in ['','m']:
    x=pd.read_csv(f'data/{pre}{y}.csv',low_memory=False)
    x=x[(x.type==0)&x.longitude.between(1,5)&x.latitude.between(42,45)].copy()
    xy=x[['longitude','latitude']].values
    for dep,polys in shapes.items():
        if dep!=11 and (pre or y>2024):continue
        keep=np.zeros(len(x),bool)
        for poly in polys:
            m=poly[0].contains_points(xy)
            for hole in poly[1:]: m &= ~hole.contains_points(xy)
            keep |= m
        t=x.loc[keep,['acq_date','acq_time','confidence']].copy()
        t['dep']=dep
        t['instrument']='MODIS' if pre else 'VIIRS'
        frames.append(t)
p=pd.concat(frames)
p['instant']=pd.to_datetime(p.acq_date+' '+p.acq_time.astype(str).str.zfill(4),format='%Y-%m-%d %H%M')
p=p[p.instant.dt.month.between(5,10)]
p.to_csv('passages.csv',index=False)
# Fenêtres qui débutent à h et se terminent le lendemain à h.
# Les deux dates civiles doivent être disponibles en été, même pour h=0.
valid=d.index.difference(bad)
common=valid.intersection(valid-pd.Timedelta(days=1))
a=p[p.dep==11]
rows=[]
for h in [0,6,12,18]:
 dates=(a.instant-pd.Timedelta(hours=h)).dt.normalize()
 c=pd.crosstab(dates,a.instrument).reindex(d.index,fill_value=0)
 if h==0:assert (c==d[c.columns]).all().all()
 rows.append(c.loc[common].assign(heure=h))
pd.concat(rows).to_csv('fenetres.csv')
# Météo de chaque territoire
out=[]
for dep in stations:
 if dep==11: b=d.loc[:'2024',['temperature','pluie','vent']].copy()
 else:
    x=pd.read_csv(f'brut/{dep}.gz',sep=';',usecols=['AAAAMMJJ','NUM_POSTE','RR','TX','FFM'])
    x=x[x.NUM_POSTE.isin(stations[dep])].copy()
    x.index=pd.to_datetime(x.AAAAMMJJ.astype(str))
    b=pd.DataFrame(index=d.loc[:'2024'].index)
    for code,n,name in [('TX',3,'temperature'),('RR',21,'pluie'),('FFM',1,'vent')]:
        u=x.pivot(columns='NUM_POSTE',values=code)
        z=sum(u.reindex(b.index-pd.Timedelta(days=i)).values for i in range(2,2+n))
        if code=='TX':z/=n
        b[name]=np.where(np.isfinite(z).sum(axis=1)>=2,np.nanmedian(z,axis=1),np.nan)
 b=b.round(8)
 y=p[(p.dep==dep)&(p.instrument=='VIIRS')&p.confidence.isin(['n','h'])]
 b['pixels']=y.instant.dt.normalize().value_counts().reindex(b.index,fill_value=0)
 if dep==11:assert b.pixels.equals(d.loc[:'2024'].VIIRS_filtre)
 print(dep,b.isna().sum())
 out.append(b.assign(dep=dep).drop(index=bad))
pd.concat(out).to_csv('territoires.csv')
x=pd.read_csv('brut/hor.gz',sep=';',usecols=['NUM_POSTE','AAAAMMJJHH','T','U'])
x=x[x.NUM_POSTE.isin(stations[11])&(x.AAAAMMJJHH%100==11)].copy()
x['date']=pd.to_datetime((x.AAAAMMJJHH//100).astype(str))+pd.Timedelta(days=2)
x=x[x.date.isin(valid)&x.date.dt.year.between(2022,2024)]
assert not x.duplicated(['date','NUM_POSTE']).any()
print(x.groupby('NUM_POSTE')[['T','U']].count())
x.to_csv('horaires.csv',index=False)
