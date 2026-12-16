from pathlib import Path
import pandas as pd, re, json, hashlib
import numpy as np
ROOT=Path('P1_ChatGPT_Analysis_Lite')
OUT=Path('research')
p=ROOT/'01_SellerSprite/Products'
files=sorted(f for f in p.rglob('*.csv') if 'Top60' not in str(f))
raw=pd.concat([pd.read_csv(f,dtype=str).assign(source=f.relative_to(ROOT).as_posix(),source_row=lambda x:x.index+2) for f in files],ignore_index=True)
valid=raw[raw.ASIN.str.fullmatch('[A-Z0-9]{10}',na=False)].copy()
ss=valid.sort_values(['ASIN','source']).drop_duplicates('ASIN').copy()
# preserve distinct source occurrences; don't sum duplicate or parent sales.
ss['sources']=ss.ASIN.map(valid.groupby('ASIN').source.agg(lambda x:';'.join(sorted(set(x)))))
ss['parent']=ss['父ASIN'].where(ss['父ASIN'].str.fullmatch('[A-Z0-9]{10}',na=False),ss.ASIN)
# Deliberately separate neutral or adult marketed core from dual-age / age3+; explicit product kit and accessory separately.
# POE source rows (1-based data rows, excluding header). Complete manual review, title/description only.
maps={
'02':{
'adult_or_general':[1,5,7,17,18,21,25,29,32,37,38,40,47,67,70,92,95],
'adult_child_mixed':[8,9,20,27,31,35,43,51,54,59,79,80,84],
'meal_container_set':[19,53,68,71,73,82,93,101],
'children':[2,3,4,10,11,12,13,16,22,24,26,30,36,41,49,52,55,56,60,65,66,69,75,78,85,86,88,89,94,97,98,99,100,104,105,108,112],
'snack_or_small':[6,15,23,28,34,39,42,44,45,46,48,50,58,61,62,63,64,72,76,87,91,96,102,107,109],
'pail_or_tin':[14,33,74,77,103,106],
'thermal':[81],
'electric':[83,90,110],
'replacement':[57,111],
},
'03':{
'adult_or_general':[3,4,5,8,10,11,13,15,17,22,23,26,27,33,34,36,38,39,40,42,45,48,49,54,56,57,58,60,62,63],
'adult_child_mixed':[28],
'meal_container_set':[1,2,7,9,14,21,24,32,35,37,47,51,59],
'children':[20],
'snack_or_small':[16,43],
'thermal':[12],
'bag_or_drink':[18,19,25,29,31,44,50,61],
'glass_substitute':[6,30,52,53,55,64],
'pail_or_tin':[46],
'mixed_kit_unclear':[41],
}}
# architecture descriptor intentionally not proof of independent seal. Same row in different niches gets consistent label.
arch={
'divided_unspecified':[1,21,29,37,95], # metal
'removable_divider':[7,17,32,47,67,70],
'main_plus_separate_cups':[5,38],
'stacked_with_pod':[18,40],
'single_unspecified':[25,92],
'fixed_or_unspecified_divided':[8,20,27,35,43,51,54,59,79],
'removable_divider_mixed':[9,31],
'stacked_independence_unknown':[80,84],
'separate_full_size_set':[19,53,68,71,73,82,93,101]
}
arch3={
'single_unspecified':[3,5,8,13,22,27,38,48,49,56,63],
'divided_unspecified':[4,17,40,42,54,57,58],
'removable_divider':[10,23,26,34,45,60],
'stacked_independence_unknown':[11,28],
'main_plus_separate_cups':[15,62],
'stacked_with_pod':[33,39],
'divider_plus_plastic_shell':[36],
'separate_full_size_set':[1,2,7,9,14,21,24,32,35,37,47,51,59]
}
pp=[]
for n, m in maps.items():
 f=next((ROOT/'02_Amazon_POE/Products').glob('Niche'+n+'*'))
 d=pd.read_csv(f,dtype=str)
 mapping={i:k for k,v in m.items() for i in v}
 assert sum(map(len,m.values()))==len(mapping)==len(d), (n,len(mapping),len(d),set(range(1,len(d)+1))-set(mapping))
 assert set(mapping)==set(range(1,len(d)+1))
 a={i:k for k,v in (arch if n=='02' else arch3).items() for i in v}
 d=d.rename(columns={d.columns[0]:'title',d.columns[2]:'brand',d.columns[5]:'clicks360',d.columns[6]:'click_share360',d.columns[7]:'price360',d.columns[8]:'rating_count',d.columns[9]:'rating'})
 d=d.assign(niche=n,row=d.index+1,segment=d.index.map(lambda i:mapping[i+1]),architecture=d.index.map(lambda i:a.get(i+1,'not_classified')),source=f.relative_to(ROOT).as_posix())
 pp.append(d)
poe=pd.concat(pp,ignore_index=True)
# Cross-niche shared titles same segments; flag differences (none expected) for audit.
print('cross-segment disagreements',poe.groupby('ASIN').segment.nunique().loc[lambda x:x>1].to_dict())
for c in ['clicks360','click_share360','price360','rating_count','rating']:poe[c]=pd.to_numeric(poe[c],errors='coerce')
cols=['ASIN','parent','商品标题','品牌','详细参数','月销量','月销售额($)','子体销量','子体销售额($)','价格($)','评分','评分数','上架时间','FBA($)','商品重量（单位换算）','商品尺寸（单位换算）','sources','商品详情页链接','商品主图']
joined=poe.merge(ss[cols],on='ASIN',how='left',validate='many_to_one')
for c in ['月销量','月销售额($)','子体销量','子体销售额($)','价格($)','评分','评分数','FBA($)']: joined[c]=pd.to_numeric(joined[c],errors='coerce')
joined['parent_or_asin']=joined.parent.fillna(joined.ASIN)
use=['niche','row','ASIN','parent_or_asin','segment','architecture','brand','title','clicks360','click_share360','price360','rating_count','rating','月销量','子体销量','价格($)','评分','评分数','FBA($)','source','sources']
joined[use].to_csv(OUT/'P1-02-poe-classified.csv',index=False)
for n,d in joined.groupby('niche'):
 print('\nNICHE',n,'ASIN',len(d),'clicks sum',d.clicks360.sum(),'share sum',d.click_share360.sum(),'SS overlap',d.parent.notna().sum())
 for seg,g in d.groupby('segment'):
  print(seg,len(g),g.clicks360.sum(),round(g.click_share360.sum()*100,2),round(g.price360.median(),2),g['子体销量'].notna().sum())
 core=d[d.segment.isin(['adult_or_general','adult_child_mixed'])]
 print('core+mixed',len(core),'clicks%',core.clicks360.sum()/d.clicks360.sum()*100,'price median',core.price360.median(),'p25p75',core.price360.quantile([.25,.75]).tolist())
 for seg,g in core.groupby('architecture'):print(' ARCH',seg,len(g),g.clicks360.sum(),round(g.price360.median(),2))
 print(' core by price')
 for band,g in core.groupby(pd.cut(core.price360,[0,20,30,40,50,1000],right=False),observed=True): print(band,len(g),g.clicks360.sum(),round(g.clicks360.sum()/core.clicks360.sum()*100,1))
 print(' CORE records')
 for _,r in core.sort_values('clicks360',ascending=False).iterrows():print(r.ASIN,r.parent_or_asin,r.brand,r.architecture,r.clicks360,r.price360,r['月销量'],r['子体销量'],r['价格($)'],r['FBA($)'])
# exact historical complete month totals (not sum across keywords)
h=pd.read_csv(ROOT/'01_SellerSprite/Keywords/Batch19_CoreKeywords_MonthlyHistory_Long.csv')
for k in ['stainless steel lunch box','stainless steel bento box','stainless steel lunch container','stainless steel lunch box for adults','microwavable stainless steel lunch box','stainless steel food containers','stainless steel meal prep containers']:
 d=h[h['关键词']==k].set_index('月份')['月搜索量'].sort_index()
 print('KW',k,'2025 Jan-Nov',d.loc['2025-01':'2025-11'].sum(min_count=11),'2026 Jan-Nov',d.loc['2026-01':'2026-11'].sum(min_count=11),'2026 monthly',d.loc['2026-01':'2026-11'].tolist())
print('SS raw/valid/unique',len(raw),len(valid),len(ss))
# P2 sample purposefully balances structures and price/ratings, not a random sample.
plan=[
('A','B09TGDV8DX','Everusely 27oz divided + cup','high-click neutral listing; identify actual adult vs child use; verify whether main seal independent'),
('A','B0DP9N87TP','GOLDEN KEY 47oz adjustable divider','high-click flexible dividers; portioning, dry vs wet'),
('A','B086VGB1LN','Blockhuette 40oz adjustable dividers','premium benchmark; spare gasket, thin soups, ease of cleaning'),
('A','B0FT3B6GWP','Bestfull 40oz divided','low price alternative; thickness, dimensions, leak claims'),
('A','B096WC6V2Z','Bentgo MicroSteel removable divider','low rating and high estimated sales; heating, lid and divider failure'),
('A','B0H2CHMHKP','Modaniam main + 2 small cups','simple alternative to either historical concept; effective capacity and separate liquids'),
('A','B0G4PND9J8','Modaniam 42oz single unspecified','compare basic container with same-brand cup bundle; heat claims'),
('A','B0716B2ZFK','GreenLunch 6 cup stack + pod','adult stack anchor; identify seal/closure and parts burden'),
('A','B0D1C2FHH4','Reabulun 2-layer mixed-age','stack high-click anchor; actual usage and independent seals'),
('A','B0D72NW814','Reabulun 3-layer','different layer count; same rating count as 2-layer, verify review-family overlap before collection'),
('A','B09N6MPH71','Ecozoi 60oz stacked + pod','prior benchmark; leakage, lids, rust; verify exact variant'),
('A','B09FY7SFHF','Black+Blum two 500ml','premium independent stack counterexample; low rating count, collect all available'),
('A','B0BYPFQJ85','Black+Blum 900ml microwave claim','microwave niche click leader single container; check usage and claimed instructions'),
('A','B0DVDQ7VJN',"S’well removable internal tray",'nested tray comparison; removal, usable capacity, lid and heat'),
('A','B0DSJ6Q7RP','HOMEKOL 3.3 cup mixed-age','fixed/unspecified partition and clear lid; actual age segmentation'),
('A','B0GXZ5QS9Z','GadgBlizza adult 4-compartment','adult explicit fixed/unspecified competitor; compartment transfer and food fit'),
('A','B0F9LK4ZNK','Le Creuset 30oz','premium design/handwashing; price versus use value'),
('A','B0H87N3ZVG','Modaniam two full-size steel/glass-lid containers','parallel independent set vs stack; glass lid and heat convenience'),
('B','B09KTLWGXH','Lille Home 28oz 2-compartment','older partitioned benchmark; serving size, cleaning'),
('B','B0BWM11CZB','Easy Togo 43oz 3-tier','lower-rated affordable multilayer; parts and leak'),
('B','B0GY62ZK4H','Bentgo 4.3 cup ages3+','high estimated sales mixed age; classify adult/child contexts'),
('B','B0DXF1KRZ4','BOSEDSANG kids three compartment','child control, do not blend with adult VOC'),
('B','B07177LV2V','Bentgo glass 5-cup divided','glass substitute, compare heating, weight and breakage'),
('B','B0BDB6PNV8','Smash 1300ml 3-compartment','microwave claim / divided architecture counterexample'),
]
allpoe=pd.concat([pd.read_csv(f,dtype=str).assign(poe_source=f.relative_to(ROOT).as_posix()) for f in sorted((ROOT/'02_Amazon_POE/Products').glob('*.csv'))],ignore_index=True)
rows=[]
for priority,asin,model,why in plan:
 a=ss[ss.ASIN==asin];b=allpoe[allpoe.ASIN==asin]; assert len(a)+len(b)>0
 q=b.iloc[0] if len(b) else None
 e=a.iloc[0] if len(a) else None
 r={'priority':priority,'ASIN':asin,'url':'https://www.amazon.com/dp/'+asin,'model_locator':model,'research_question':why,
 'SS_parent':e['parent'] if e is not None else '',
 'SS_price_USD_30d_snapshot':e['价格($)'] if e is not None else '',
 'SS_parent_or_listing_units_est':e['月销量'] if e is not None else '',
 'SS_child_units_est':e['子体销量'] if e is not None else '',
 'SS_rating_count':e['评分数'] if e is not None else '',
 'SS_rating':e['评分'] if e is not None else '',
 'POE_rating_count':q['总评分'] if q is not None else '',
 'POE_rating':q['客户评分平均值'] if q is not None else '',
 'SS_sources':e['sources'] if e is not None else '',
 'POE_sources':';'.join(b.poe_source) if len(b) else ''}
 for n in ['02','03']:
  row=joined[(joined.niche==n)&(joined.ASIN==asin)]
  r['POE_'+n+'_clicks360']=row.clicks360.iloc[0] if len(row) else ''
  r['POE_'+n+'_avgprice360']=row.price360.iloc[0] if len(row) else ''
 rows.append(r)
pd.DataFrame(rows).to_csv(OUT/'P2-Data-01-target-ASIN.csv',index=False)
print('review plan records',len(rows),'priority A',sum(x['priority']=='A' for x in rows),'priority B',sum(x['priority']=='B' for x in rows))
print('full POE rows unique',len(allpoe),allpoe.ASIN.nunique(),'intersection',len(set(ss.ASIN)&set(allpoe.ASIN)),'union',len(set(ss.ASIN)|set(allpoe.ASIN)))
# Guard comparing snapshots from different sources/parents, no imputation of missing child ASIN units
assert ss.ASIN.is_unique and allpoe.ASIN.str.fullmatch('[A-Z0-9]{10}').all()
assert len(joined)==176 and joined[['niche','ASIN']].duplicated().sum()==0
assert len(rows)==len({r['ASIN'] for r in rows})
assert len(set(ss.ASIN)|set(allpoe.ASIN))==4790
