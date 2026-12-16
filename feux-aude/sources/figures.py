import pandas as pd,numpy as np, matplotlib.pyplot as plt,json
from pathlib import Path
Path('fig').mkdir(exist_ok=True)
m='#006862';o='#b14622';b='#21374a'
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.labelcolor':b,'text.color':b,'axes.spines.left':False})
d=pd.read_csv('jours.csv')
a=pd.read_csv('accord.csv',index_col=0)
def plot(name,w=7,h=2.3):
    f,ax=plt.subplots(figsize=(w,h),layout='constrained')
    ax.set_axisbelow(True);ax.grid(axis='y',color='#e5ebeb')
    return ax
def save(k):
    plt.savefig('fig/'+k+'.png',dpi=200);plt.close()
x,y=np.array(json.load(open('contour.json'))).T
ax=plot('map',7,3)
ax.fill(x,y,color='#e1eeea',ec=m);ax.set_aspect(1.37)
for lon,lat,n,dx,dy in [(2.2955,43.21533,'Carcassonne',-83,7),(2.72883,43.173,'Lézignan-Corbières',-95,-17),(2.95583,43.15033,'Narbonne',-23,12)]:
 ax.scatter(lon,lat,color=o,s=36);ax.annotate(n,(lon,lat),xytext=(dx,dy),textcoords='offset points')
ax.axis('off');save('stations')
fig,axes=plt.subplots(1,2,figsize=(7,2.1),layout='constrained')
for ax,col,label,c in zip(axes,['temperature','pluie'],['Température (°C)','Pluie sur 21 jours (mm)'],[o,m]):
 ax.hist(d[col][:1220],bins=24,color=c,rwidth=.91);ax.set_xlabel(label);ax.axvline(d[col][:1220].median(),color=b,ls='--')
axes[0].set_ylabel('Jours');save('distributions')
z=d.iloc[:,1:4].copy()
z.pluie=-z.pluie
score=z.gt(z[:1220].median()).sum(axis=1)
test=d.iloc[1220:1586]
test=test[~test.date.isin(pd.read_csv("lacunes.csv").date)]
groups=test.VIIRS_filtre.ge(3).groupby(score.loc[test.index])
for k,v,label in [('score',groups.size().tolist(),'Nombre de jours'),('freq',(100*groups.mean()).tolist(),'Part positive (%)')]:
 ax=plot(k,h=1.95);bars=ax.bar(range(4),v,color=m if k=='score' else o,width=.56)
 ax.bar_label(bars,labels=[str(i) for i in v] if k=='score' else [str(round(i,2)).replace('.',',') for i in v],padding=3)
 ax.set_xticks(range(4),['0 point','1 point','2 points','3 points']);ax.set_ylim(0,max(v)*1.25);ax.set_ylabel(label);save(k)
ax=plot('j');ax.bar(a.index,100*a.J,color=m);ax.set_xticks(a.index,a.index,rotation=45);ax.set_ylabel('Dates communes (%)');save('jaccard')
z=d[d.date.between('2025-08-01','2025-08-10')]
ax=plot('dates');i=np.arange(10)
for cap,dt,c in [('MODIS',-.18,o),('VIIRS',.18,m)]:
 bars=ax.bar(i+dt,z[cap],width=.36,label=cap,color=c);ax.bar_label(bars,labels=[str(x) if x else '' for x in z[cap]])
ax.set_xticks(i,list(range(1,11)));ax.set_xlabel('Août 2025, jour UTC');ax.set_ylabel('Pixels');ax.set_ylim(0,200);ax.legend(frameon=False);save('dates')
