"""Repeatable evidence audit, not an adult population classifier.
Run: python g01_reaudit.py p1-classified.csv all-voc.csv main-coded.csv ledger.json
ledger.json only review IDs, dates and stars (no full consumer text).
"""
import pandas as pd, sys, re, html, json
p=pd.read_csv(sys.argv[1],dtype={'niche':str})
f=pd.read_csv(sys.argv[2],dtype=str).fillna('')
c=pd.read_csv(sys.argv[3],dtype=str)
ledger=json.load(open(sys.argv[4]))
# No cross-niche sum. Exact P1 category codes (the original classification, not a fresh blind classification).
for n,g in p.groupby('niche'):
    print(n,'total rows/clicks',len(g),g.clicks360.sum())
    for label,z in [('adult_or_general',g[g.segment=='adult_or_general']),('adult_core',g[g.segment.isin(['adult_or_general','adult_child_mixed'])])]:
        print(label,len(z),'median',z.price360.median(),'ge35',z.price360.ge(35).sum(),'ge40',z.price360.ge(40).sum(),'20-<30 click share',round(z.loc[z.price360.ge(20)&z.price360.lt(30),'clicks360'].sum()/z.clicks360.sum()*100,2))
        print('stacked click share',round(z.loc[z.architecture.str.startswith('stacked'),'clicks360'].sum()/z.clicks360.sum()*100,2))
print('VOC scope sizes',f.analysis_scope.value_counts().to_dict())
assert f.review_id.is_unique
print('ledger id/date/stars matching')
for x in ledger:
    z=f[f.review_id==x['id']]
    assert len(z)==1
    r=z.iloc[0]
    assert r.review_date==x['date'].split(' / ')[0] and r.rating_1_5==x['date'].split(' / ')[1][0]
    print(x['num'],x['id'],r.source_asin,r.review_url_asin,r.review_date,r.rating_1_5,r.in_sampled_200_400)
# Two illustrative lexical rules; compare to manual context labels, which are not known age ground truth.
g=f[f.analysis_scope.isin(['adult_stainless_A','adult_stainless_B_ref'])].copy()
g['text']=(g.review_title+' '+g.review_body_original).map(lambda t:re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]*>',' ',t))).strip())
strong=r'\b(?:my (?:husband|wife|boyfriend|girlfriend|partner|office|job)|(?:to|at|for|from) work\b|(?:at|to|for) (?:the |my )?office\b|co[ -]?workers?\b|(?:my|our) commute\b|mi esposo\b|mi esposa\b|mi trabajo\b)'
wide=strong+r'|\b(?:adults?|office|workplace|commut(?:e|ing|er)|meal prep(?:ping)?|husband|wife|work lunch|trabajo)\b'
child=r'\b(?:child(?:ren)?|kids?|toddler|school|son|daughter|grandson|granddaughter|preschool|kindergarten|niñ[oa]s?|escuela|hij[oa]s?)\b'
for name,pat in [('work_relationship_cue',strong),('wide_adult_cue',wide),('child_school_cue',child)]:
    g[name]=g.text.str.contains(pat,case=False,regex=True)
    print(name,int(g[name].sum()),'/',len(g),'not age evidence')
s=g.merge(c[['review_id','context']],on='review_id')
for name in ['work_relationship_cue','wide_adult_cue','child_school_cue']:
    print(name,'against manually coded 330')
    print(pd.crosstab(s.context,s[name]).to_string())
