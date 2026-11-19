#!/usr/bin/env python3
"""Auditierte Karte 1850–1900 auf den vom Nutzer angegebenen Kantonsgrenzen von 1901.

Eingaben: wohnbevoelkerung_kantone_1850_1900_geprueft.csv,
          Boundaries_K4_Canton_19010101.geojson
Ausgaben: ..._geprueft.png, ..._geprueft.pdf, ..._geprueft.csv, ..._geprueft.geojson.
Rechenregeln, Grenzdatum und Unsicherheiten siehe Pruefbericht_Kantonskarte_1901.md.
"""
from pathlib import Path
import numpy as np
import pandas as pd
import geopandas as gpd
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from matplotlib.patches import Patch, Rectangle
from matplotlib import patheffects as pe

ROOT=Path(__file__).resolve().parent
INPUT=ROOT/'wohnbevoelkerung_kantone_1850_1900_geprueft.csv'
GEO=ROOT/'Boundaries_K4_Canton_19010101.geojson'
STEM='karte_kantone_1901_bevoelkerung_1850_1900_geprueft'
OUT_PNG=ROOT/(STEM+'.png')
OUT_PDF=ROOT/(STEM+'.pdf')
OUT_CSV=ROOT/'bevoelkerungsentwicklung_kantone_1901_geprueft.csv'
OUT_GEOJSON=ROOT/'bevoelkerungsentwicklung_kantone_1901_geprueft.geojson'

CODES={
    'Zürich':'ZH','Bern':'BE','Luzern':'LU','Uri':'UR','Schwyz':'SZ',
    'Obwalden':'OW','Nidwalden':'NW','Glarus':'GL','Zug':'ZG',
    'Fribourg':'FR','Solothurn':'SO','Basel-Stadt':'BS','Basel-Land':'BL',
    'Schaffhausen':'SH','Appenzell A.-Rh.':'AR','Appenzell I.-Rh.':'AI',
    'St. Gallen':'SG','Graubünden':'GR','Aargau':'AG','Thurgau':'TG',
    'Tessin':'TI','Vaud':'VD','Valais':'VS','Neuchâtel':'NE','Genève':'GE',
}
BINS=[0,15,30,50,100,np.inf]
LABELS=['0 bis <15 %','15 bis <30 %','30 bis <50 %','50 bis <100 %','≥100 %']
PALETTE=['#edf4f2','#c9e0de','#8abfc2','#3e8e9d','#12536c']
LABEL_OFFSETS={
    'BS':(-12,22),'BL':(-20,-10),'SO':(-16,-11),'SH':(1,15),
    'ZG':(13,12),'NW':(20,-3),'OW':(-17,-13),'AI':(19,-12),
    'AR':(19,14),'GE':(-10,-9),'NE':(-10,-9)
}
plt.rcParams.update({'font.family':'DejaVu Sans','pdf.fonttype':42,'savefig.facecolor':'white'})


def fmt_n(n):
    return f'{int(n):,}'.replace(',','’')


def prepare():
    table=pd.read_csv(INPUT)
    assert list(table.columns)==['Kanton','Bevölkerung_1850','Bevölkerung_1900']
    assert len(table)==25 and table.Kanton.is_unique
    assert set(table.Kanton)==set(CODES)
    for yr in [1850,1900]:
        table[f'Bevölkerung_{yr}']=pd.to_numeric(table[f'Bevölkerung_{yr}'],errors='raise').astype('int64')
        assert (table[f'Bevölkerung_{yr}']>0).all()
    assert int(table['Bevölkerung_1850'].sum())==2392740
    assert int(table['Bevölkerung_1900'].sum())==3315443
    table['KTKZ']=table['Kanton'].map(CODES)
    table['Zuwachs_absolut']=table['Bevölkerung_1900']-table['Bevölkerung_1850']
    table['Zuwachs_prozent']=table['Zuwachs_absolut']/table['Bevölkerung_1850']*100
    assert table['Zuwachs_absolut'].sum()==922703
    assert (table.Zuwachs_absolut>0).all()
    table['Relative_Klasse']=pd.cut(table.Zuwachs_prozent,bins=BINS,labels=LABELS,right=False)
    assert table.Relative_Klasse.notna().all()
    assert table.loc[table.KTKZ.eq('BS'),'Zuwachs_absolut'].iloc[0]==82529
    assert table.loc[table.KTKZ.eq('ZH'),'Zuwachs_absolut'].iloc[0]==180338
    assert table.loc[table.KTKZ.eq('UR'),'Bevölkerung_1850'].iloc[0]==14505

    borders=gpd.read_file(GEO)
    assert len(borders)==25 and borders.KTKZ.is_unique
    assert set(borders.KTKZ)==set(table.KTKZ)
    assert borders.crs is not None and borders.to_crs(4326).total_bounds[0]>5
    assert borders.geometry.notna().all() and (~borders.geometry.is_empty).all()
    assert borders.is_valid.all()
    proj=borders.to_crs('EPSG:2056')
    # Negative return only at floating-point numerical precision: no overlaps.
    assert abs(proj.area.sum()-proj.union_all().area)<1, 'Überlappende Flächen'
    joined=borders.merge(table,on='KTKZ',validate='one_to_one',how='inner')
    assert len(joined)==25 and joined.Kanton.notna().all()
    assert joined['Bevölkerung_1850'].sum()==2392740
    assert joined['Bevölkerung_1900'].sum()==3315443
    df=joined.drop(columns='geometry').sort_values('KTNR')
    df.to_csv(OUT_CSV,index=False,encoding='utf-8-sig',float_format='%.6f')
    export=joined.copy()
    export['Relative_Klasse']=export['Relative_Klasse'].astype(str)
    export.to_crs(4326).to_file(OUT_GEOJSON,driver='GeoJSON')
    return joined.to_crs('EPSG:2056')


def draw_map(ax, g):
    for i,col in enumerate(PALETTE):
        subset=g[g.Relative_Klasse==LABELS[i]]
        if len(subset): subset.plot(ax=ax,color=col,edgecolor='#ffffff',linewidth=0.65,zorder=1)
    g.boundary.plot(ax=ax,color='#617079',linewidth=0.47,zorder=3)
    gpd.GeoSeries([g.union_all().boundary],crs=g.crs).plot(ax=ax,color='#2c4853',linewidth=.9,zorder=4)
    for row in g.itertuples():
        pt=row.geometry.representative_point()
        code=row.KTKZ
        if code in ['GE','BS']:
            # Show exceptional tiny polygons clearly using separately placed callouts below.
            continue
        dx,dy=LABEL_OFFSETS.get(code,(0,0))
        ax.annotate(code,xy=(pt.x,pt.y),xytext=(dx,dy),textcoords='offset points',
                    va='center',ha='center',fontsize=9.0,fontweight='bold',color='#1d3642',zorder=6,
                    path_effects=[pe.withStroke(linewidth=2.8,foreground='white')],
                    arrowprops=(dict(arrowstyle='-',color='#66777a',lw=.7,shrinkA=2,shrinkB=0)
                                if code in LABEL_OFFSETS else None))
    for code, offset, text in [
        ('BS',(32,27),'BS  +277,9 %'),
        ('GE',(56,-24),'GE  +106,7 %')]:
        row=g[g.KTKZ.eq(code)].iloc[0]
        p=row.geometry.representative_point()
        ax.annotate(text,xy=(p.x,p.y),xytext=offset,textcoords='offset points',
                    va='center',ha='center',fontsize=9.1,fontweight='bold',color='#143f52',zorder=7,
                    path_effects=[pe.withStroke(linewidth=4,foreground='white')],
                    arrowprops=dict(arrowstyle='-',color='#3a6471',lw=.8,shrinkA=2,shrinkB=1))
    minx,miny,maxx,maxy=g.total_bounds
    ax.set_xlim(minx-23000,maxx+16000)
    ax.set_ylim(miny-14000,maxy+13500)
    ax.set_aspect('equal')
    ax.axis('off')


def draw_bar(ax,g):
    d=g.sort_values('Zuwachs_absolut',ascending=False).reset_index(drop=True)
    ys=np.arange(25)
    colors=['#b85a3b' if code in ('ZH','BE') else '#db8e72' for code in d.KTKZ]
    ax.barh(ys,d.Zuwachs_absolut/1000,color=colors,height=.68,zorder=3)
    ax.invert_yaxis()
    ax.set_yticks(ys)
    ax.set_yticklabels([f'{r.KTKZ}  {r.Kanton}' for r in d.itertuples()],fontsize=7.7,color='#304751')
    ax.set_xlim(0,207)
    ax.set_xticks([0,50,100,150,200])
    ax.set_xticklabels(['0','50','100','150','200'],fontsize=8,color='#657880')
    ax.set_xlabel('Zusätzliche Personen (Tsd.)',fontsize=8.8,labelpad=9,color='#586e76')
    ax.grid(axis='x',color='#e7eeed',lw=.75)
    ax.set_axisbelow(True)
    ax.tick_params(axis='y',length=0,pad=7)
    ax.tick_params(axis='x',length=0,pad=5)
    for spine in ax.spines.values(): spine.set_visible(False)
    for i,v in enumerate(d.Zuwachs_absolut):
        # Labels are exact numbers, bars are in thousands.
        ax.text(v/1000+3.3,i,fmt_n(v),ha='left',va='center',fontsize=7.2,color='#354751')
    ax.set_ylim(24.7,-.7)


def main():
    g=prepare()
    fig=plt.figure(figsize=(18.4,10.45),facecolor='white')
    fig.text(.053,.963,'SCHWEIZER BEVÖLKERUNGSGESCHICHTE  /  1850–1900',va='top',
             fontsize=10.4,fontweight='bold',color='#307b86')
    fig.text(.053,.929,'Ungleiches Wachstum der Kantone',va='top',
             fontsize=26,fontweight='bold',color='#163541')
    fig.text(.053,.869,'Kantonale Volkszählungen 1850 und 1900  •  Grenzen: vom Nutzer angegebener Stand 01.01.1901',
             fontsize=10.8,color='#526975',va='top')
    fig.add_artist(plt.Line2D([.053,.955],[.85,.85],transform=fig.transFigure,lw=.9,color='#d8e0df'))
    fig.text(.061,.816,'01  Relative Veränderung nach Kanton',fontsize=14.5,
             fontweight='bold',color='#1c4150')
    fig.text(.061,.787,'Prozentualer Zuwachs bezogen auf die Bevölkerung von 1850',fontsize=9.6,color='#5d737d')
    fig.text(.659,.816,'02  Absolute Zunahme',fontsize=14.5,
             fontweight='bold',color='#1c4150')
    fig.text(.659,.787,'Alle Kantone nach zusätzlichen Einwohnern geordnet',fontsize=9.6,color='#5d737d')
    axmap=fig.add_axes([.043,.238,.580,.540])
    draw_map(axmap,g)
    axbars=fig.add_axes([.757,.224,.183,.540])
    draw_bar(axbars,g)
    # Relative legend: ordered sequence (not arbitrary qualitative colors).
    fig.text(.062,.206,'Bevölkerungszunahme',fontsize=10.4,weight='bold',color='#234450')
    for i,(color,lbl) in enumerate(zip(PALETTE,LABELS)):
        x=.064+i*.109
        fig.add_artist(Rectangle((x,.167),.080,.022,transform=fig.transFigure,fc=color,ec='#cad8d8',lw=.55))
        fig.text(x+.04,.153,lbl,fontsize=8.6,va='top',ha='center',color='#435c68')
    fig.text(.065,.111,'Schweiz: +922’703 Personen  (+38,6 %)',fontsize=12.0,weight='bold',color='#214958')
    fig.text(.065,.080,'Bemerkenswerte Unterschiede: Basel-Stadt +277,9 %, Aargau +3,3 %',fontsize=9.2,color='#60727a')
    fig.add_artist(plt.Line2D([.053,.955],[.056,.056],transform=fig.transFigure,lw=.8,color='#dce5e5'))
    fig.text(.053,.041,'Daten: historische Volkszählungstabelle 1850/1900; Geometrien: bereitgestelltes GeoJSON (01.01.1901 laut Datei/Nutzerangabe).',
             fontsize=7.6,color='#64737a',ha='left')
    fig.text(.053,.022,'Einheitliche Grenzen für beide Jahre; Uri 1850 im Scan schwach lesbar. Flächenfarbe = Rate, Balkenlänge = Personenzahl.',
             fontsize=7.6,color='#64737a',ha='left')
    fig.savefig(OUT_PNG,dpi=220,facecolor='white')
    fig.savefig(OUT_PDF,facecolor='white')
    plt.close(fig)
    print('Fertig:',OUT_PNG,OUT_PDF,OUT_CSV,OUT_GEOJSON)


if __name__=='__main__':
    main()
