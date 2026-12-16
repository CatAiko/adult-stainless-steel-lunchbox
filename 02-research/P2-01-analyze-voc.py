"""P2-01: reproduce coded sample aggregates. Input: unmodified collected sample CSV + hand-coded row labels CSV.
No sentiment model, no population inference. Run: python analyze_voc.py <sample.csv> <codes.csv>
"""
import pandas as pd,sys
s=pd.read_csv(sys.argv[1],dtype=str).fillna('')
c=pd.read_csv(sys.argv[2],dtype=str).fillna('')
assert s.review_id.is_unique and c.review_id.is_unique and set(s.review_id)==set(c.review_id)
d=s.merge(c[['review_id','sample_row','context','positive_codes','negative_codes']],on='review_id',validate='one_to_one')
themes={'Q':'portion/fit','W':'weight/bulk','X':'between compartments','L':'outside leakage','Z':'seal unspecified','D':'divider/configuration','S':'closure/gasket','O':'operation','R':'durability/finish','H':'thermal/reheat','E':'cleaning/odor','P':'material preference','V':'value','A':'style','K':'accessories/system','T':'safety event/concern'}
scope={'A':'adult_stainless_A','B':'adult_stainless_B_ref','child':'control_group_child','glass':'control_group_glass'}
steel=d[d.analysis_scope.isin([scope['A'],scope['B']])]
print('Context by scope\n',pd.crosstab(d.analysis_scope,d.context).to_string())
print('Steel sample, context×star\n',pd.crosstab(steel.context,steel.rating_1_5).to_string())
for name,g in [('steel',steel),('explicit adult only',steel[steel.context=='A']),('adult+self+mixed',steel[steel.context.isin(['A','S','M'])]),('child within steel',steel[steel.context=='C']),('A-only steel',steel[steel.analysis_scope==scope['A']]),('child control',d[d.analysis_scope==scope['child']]),('glass control',d[d.analysis_scope==scope['glass']])]:
 print('\n',name,len(g))
 print('code | positive n | negative n | negative source groups')
 for k,v in themes.items():
  p=g.positive_codes.str.contains(k,regex=False); n=g.negative_codes.str.contains(k,regex=False)
  print(k,v,p.sum(),n.sum(),g[n].source_asin.nunique())
print('\nSteel distribution')
print(steel.groupby(['source_asin','model_locator','context']).size().unstack(fill_value=0).to_string())
print('\nStrong adult and self rows for negative evidence')
for k in ['Q','X','L','Z','D','S','O','R','H','E','P','V','W','K','T']:
 rows=steel[steel.context.isin(['A','S','M']) & steel.negative_codes.str.contains(k,regex=False)]
 print(k,','.join(rows.sample_row))
