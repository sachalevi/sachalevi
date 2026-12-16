import pandas as pd,numpy as np,json
from pathlib import Path
df=pd.read_csv('jours.csv',parse_dates=['date']).set_index('date')
assert df.index.equals(pd.DatetimeIndex([t for t in pd.date_range('2012-01-01','2025-12-31') if 6<=t.month<=9]))
x=pd.concat([pd.read_csv(f,sep=';',usecols=['AAAAMMJJ','NUM_POSTE','RR','TX','FFM']) for f in Path('data').glob('*.gz')])
x=x[x.NUM_POSTE.isin([11069001,11203004,11262005])]
x.index=pd.to_datetime(x.AAAAMMJJ.astype(str))
for code,n,col in [('TX',3,'temperature'),('RR',21,'pluie'),('FFM',1,'vent')]:
 a=x.pivot(columns='NUM_POSTE',values=code)
 b=sum(a.reindex(df.index-pd.Timedelta(days=i)).values for i in range(2,2+n))
 if code=='TX': b/=3
 assert np.allclose(np.nanmedian(b,axis=1),df[col],atol=1e-8,rtol=0)
 print(code,'incomplets',np.isnan(b).any(axis=1).sum())
def inside(ring,x,y):
 z=np.zeros(len(x),dtype=bool)
 for (a,b),(c,d) in zip(ring,ring[1:]):
  if d!=b:z ^= ((b>y)!=(d>y)) & (x < (c-a)*(y-b)/(d-b)+a)
 return z
rings=json.load(open('data/aude.json'))['geometry']['coordinates']
frames=[]
for cap in ['VIIRS','MODIS']:
 for yr in range(2012,2026):
  t=pd.read_csv('data/'+('m' if cap=='MODIS' else '')+str(yr)+'.csv',low_memory=False)
  t=t[(t.type==0)&t.longitude.between(1.6,3.3)&t.latitude.between(42.6,43.5)]
  xy=t.longitude.values,t.latitude.values
  k=inside(rings[0],*xy)
  for ring in rings[1:]: k &= ~inside(ring,*xy)
  t=t[k].copy()
  t['instant']=pd.to_datetime(t.acq_date+' '+t.acq_time.astype(str).str.zfill(4),format='%Y-%m-%d %H%M')
  t['cap']=cap
  frames.append(t)
p=pd.concat(frames)
print(p[p.acq_date.between('2025-08-05','2025-08-06')].groupby(['instant','cap']).size())
for h in (0,-2,6,12,18):
 days=(p.instant-pd.Timedelta(hours=h)).dt.normalize()
 c=pd.crosstab(days,p.cap).reindex(df.index,fill_value=0)
 if h==0:
  assert (c==df[c.columns]).all().all()
  assert (days[(p.cap=='VIIRS')&p.confidence.isin(['n','h'])].value_counts().reindex(df.index,fill_value=0)==df.VIIRS_filtre).all()
 v,m=c.VIIRS>0,c.MODIS>0
 print(h,(v&m).sum(),(v|m).sum(),(v&m).sum()/(v|m).sum())
d= df.iloc[1220:1586]
x=df.iloc[:1220]
s=(d.temperature>x.temperature.median()).astype(int)+(d.pluie<x.pluie.median()).astype(int)+(d.vent>x.vent.median()).astype(int)
print(d[d.VIIRS_filtre>=3].to_string())
print('2022 excl',s.loc['2022-07-27':'2022-08-10'].value_counts())
for k in [1,3]:
 print(pd.crosstab(s,d.VIIRS_filtre>=k))
for col in ['VIIRS','MODIS']:
 a=df[col]>0;print(col,a.sum())
