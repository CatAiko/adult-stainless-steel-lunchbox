import pandas as pd,re,html,sys
p=sys.argv[1]
f=pd.read_csv(p,dtype=str).fillna('')
g=f[f.analysis_scope.isin(['adult_stainless_A','adult_stainless_B_ref']) & (f.in_sampled_200_400!='Y')].copy()
g['txt']=(g.review_title+' '+g.review_body_original).map(lambda t:re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]*>',' ',t))).strip())
# Search for explicit adult context cues (not proof of adult use).
pattern=r'\b(?:my (?:husband|wife|boyfriend|girlfriend|partner|office|job)|(?:to|at|for|from) work\b|(?:at|to|for) (?:the |my )?office\b|co[ -]?workers?\b|(?:my|our) commute\b|(?:soy|mi) esposo\b|mi esposa\b|mi trabajo\b)'
g=g[g.txt.str.contains(pattern,case=False,regex=True,na=False)].copy()
g['low']=(g.rating_1_5.astype(int)<=3)
g['day']=pd.to_datetime(g.review_date)
g['norm']=g.txt.str.lower().str.replace(r'\W+',' ',regex=True)
g=g.sort_values(['day','review_id'],ascending=[False,True]).drop_duplicates('norm')
print('regex hits not in original sample, exact text dedup:',len(g),file=sys.stderr)
print(g.groupby(['source_asin','low']).size().unstack(fill_value=0).to_string(),file=sys.stderr)
# Maximum 2 newest hits per star bin per source pool; deterministic; not representative.
a=g.groupby(['source_asin','low'],group_keys=False).head(2).sort_values(['source_asin','low','day','review_id'],ascending=[True,False,False,True])
a=a.reset_index(drop=True);a.insert(0,'target_row',a.index+1)
a[['target_row','review_id','source_asin','review_date','rating_1_5','variant_text']].to_csv('P2-01-adult-screen-selection.csv',index=False)
print('selected',len(a),file=sys.stderr)
for i,r in a.iterrows(): print(f"{r.target_row:02} {r.source_asin} {r.rating_1_5} {r.variant_text[:40]} {r.txt[:700]}"+(' [MORE]' if len(r.txt)>700 else ''))
