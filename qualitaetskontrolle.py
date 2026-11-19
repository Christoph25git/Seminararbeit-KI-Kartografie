#!/usr/bin/env python3
"""Independent automated checks for the historical Swiss canton map.

Run from the same directory as the original CSV, supplied GeoJSON, and the
updated enriched outputs, after running karte_1901_qualitaetsgeprueft.py.
"""
from pathlib import Path
import numpy as np
import pandas as pd
import geopandas as gpd
from PIL import Image

R=Path(__file__).resolve().parent
stem='schweiz_kantone_bevoelkerungsentwicklung_1850_1900_grenzen_1901'
pop=pd.read_csv(R/'Wohnbevoelkerung_Schweizer_Kantone_1850_1900_geprueft.csv')
out=pd.read_csv(R/(stem+'_daten.csv'))
geom=gpd.read_file(R/'Boundaries_K4_Canton_19010101.geojson')
enriched=gpd.read_file(R/(stem+'_daten.geojson'))

def check(condition,msg):
    assert bool(condition),f'FAIL: {msg}'
    print('PASS:',msg)

check(len(pop)==25 and pop.Kanton.is_unique,'25 unique historic population units')
check(len(geom)==25 and geom.KTKZ.is_unique,'25 unique canton geometries')
check(len(out)==25 and out.Kanton.is_unique and out.KTKZ.is_unique,'25 unique output records')
check(set(out.KTKZ)==set(geom.KTKZ),'all geometry identifiers matched')
check(set(pop.Kanton)==set(out.Kanton),'all historic names matched')
check(out.KTNR.is_unique and set(out.KTNR)==set(range(1,26)),'historical numeric canton identifiers 1–25')
joined=out.merge(pop,on='Kanton',suffixes=('_out','_src'),validate='one_to_one')
for col in ['Bevölkerung_1850','Bevölkerung_1900']:
    check((joined[col+'_out']==joined[col+'_src']).all(),f'raw column {col} preserved for every canton')
check(pop['Bevölkerung_1850'].sum()==2392740,'historical 1850 census sum')
check(pop['Bevölkerung_1900'].sum()==3315443,'historical 1900 census sum')
check((out['Zuwachs_absolut']==out['Bevölkerung_1900']-out['Bevölkerung_1850']).all(),'all absolute differences')
check(np.allclose(out.Wachstum_Prozent,100*(out['Bevölkerung_1900']/out['Bevölkerung_1850']-1),rtol=0,atol=0.000006),'all relative changes (rounding tolerance 0.000006 percentage points)')
check(out.Zuwachs_absolut.sum()==922703,'national absolute change')
check((out.Zuwachs_absolut>0).all(),'all cantons show positive growth')
expected=pd.cut(out.Wachstum_Prozent,[0,20,40,60,100,np.inf],right=False,labels=['unter 20 %','20 bis <40 %','40 bis <60 %','60 bis <100 %','100 % und mehr'])
check((expected.astype(str)==out.Farbklasse).all(),'correct five-class color assignments')
check(expected.value_counts().sort_index().tolist()==[9,6,6,2,2],'class frequencies 9 / 6 / 6 / 2 / 2')
check(geom.crs.to_epsg()==4326 and enriched.crs.to_epsg()==4326,'GeoJSON CRS 4326')
check(geom.is_valid.all() and not geom.is_empty.any(),'valid and nonempty input geometries')
metric=geom.to_crs(2056)
check(abs(metric.area.sum()-metric.union_all().area)<1,'no geometrical overlaps (1 m² tolerance)')
b=metric.set_index('KTKZ'); e=enriched.to_crs(2056).set_index('KTKZ')
check(set(b.index)==set(e.index),'geometry preserved for all 25 IDs')
maxdiff=max(b.loc[k,'geometry'].hausdorff_distance(e.loc[k,'geometry']) for k in b.index)
check(maxdiff<0.001,'geometries preserved on export within 1 mm')
for col in ['Bevölkerung_1850','Bevölkerung_1900','Zuwachs_absolut']:
    check((enriched.set_index('KTKZ')[col].sort_index()==out.set_index('KTKZ')[col].sort_index()).all(),f'GeoJSON attribute {col} agrees with output CSV')
check(np.allclose(enriched.set_index('KTKZ')['Wachstum_Prozent'].sort_index(),out.set_index('KTKZ')['Wachstum_Prozent'].sort_index(),atol=0.000006),'GeoJSON relative change agrees with output CSV')
check((R/(stem+'.pdf')).exists() and (R/(stem+'.svg')).exists(),'PDF and SVG created')
check('<text' in (R/(stem+'.svg')).read_text(encoding='utf-8'),'SVG contains editable text elements')
img=Image.open(R/(stem+'.png'))
check(img.width>=3000 and img.height>=2000,'high resolution PNG')
print('ALL AUTOMATED CHECKS PASSED; independent provenance verification of supplied sources is out of scope')
