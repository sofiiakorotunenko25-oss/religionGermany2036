import pandas as pd, numpy as np
from pathlib import Path
out=Path('.')
d=pd.concat([pd.read_csv('/tmp/'+s+'.csv').assign(survey=s) for s in ['WVS','EVS']],ignore_index=True).sort_values(['S020','survey'])
raw=d.copy(); cols=['F050','F063','A006','F034','F025','F028']; print('raw',len(d)); print('raw NA',d.groupby('S020')[cols].agg(lambda s:(s<0).sum()))
d=d.loc[d.X003.ge(18)&d.X002.gt(0)&d.S017.gt(0)].copy(); print('n',d.groupby('S020').size())
for c,valid in zip(cols,[range(2),range(1,11),range(1,5),range(1,4),range(10),range(1,9)]):d[c]=d[c].where(d[c].isin(valid)).astype('Int64')
for c,rule in {'F050':lambda x:x==1,'F063':lambda x:x>=6,'A006':lambda x:x<=2,'F034':lambda x:x==1,'F025':lambda x:x>=1,'F028':lambda x:x<=3}.items():d[c+'_binary']=rule(d[c]).astype('Int64')
d['believing']=d.F050_binary.where(d.S020.ne(2006),d.F063_binary);d['believing_source']=np.where(d.S020.eq(2006),'F063_proxy','F050_direct');d['belonging']=d.F025_binary;d['practice']=d.F028_binary
d['cohort']=d.X002.map(lambda y:'Before 1940' if y<1940 else f'{y//10*10}-{y//10*10+9}')
for c in ['X001','X007','X011','X025','X028','X049','F024']:d[c]=d[c].where(d[c]>=0).astype('Int64')
d['wave']=d.S002VS;d=d.rename(columns={'S020':'year','S017':'weight','X002':'birth_year','X003':'age','X001':'sex'}); keep=['survey','year','wave','weight','birth_year','cohort','age','sex','X007','X011','X025','X028','X049','F024']+cols+[c+'_binary' for c in cols]+['believing','believing_source','belonging','practice'];d=d[keep];d.to_csv(out/'germany_train_1997_2013.csv',index=False)
a=[]; bcols=cols+['believing'];
for y,g in list(d.groupby('year'))+[('All',d)]:
 a.append(dict(year=y,N=len(g),**{c+'_NA_n':g[c].isna().sum() for c in bcols},**{c+'_NA_pct':round(g[c].isna().mean()*100,3) for c in bcols},any_NA_n=g[[c+'_binary' for c in cols[1:]]+['believing']].isna().any(axis=1).sum(),any_NA_pct=round(g[[c+'_binary' for c in cols[1:]]+['believing']].isna().any(axis=1).mean()*100,3)))
a=pd.DataFrame(a);a.to_csv(out/'germany_missingness_audit.csv',index=False);print(a.to_string(index=False));co=pd.crosstab(d.cohort,d.year);print(co);co.to_csv(out/'germany_cohort_counts.csv');
for y,g in d[d.year.ne(2006)].groupby('year'):
 p=g.dropna(subset=['F050_binary','F063_binary']);x=p.F050_binary;yhat=p.F063_binary;w=p.weight
 print(y,len(p),'direct',round(np.average(x,weights=w)*100,2),'proxy',round(np.average(yhat,weights=w)*100,2),'agree',round(np.average(x==yhat,weights=w)*100,2),'sens',round(np.average(yhat[x==1],weights=w[x==1])*100,2),'spec',round(np.average(1-yhat[x==0],weights=w[x==0])*100,2))
print('raw any',raw[cols].lt(0).any(axis=1).sum()); print('clean raw any',d[cols].isna().any(axis=1).sum());print('weight totals',d.groupby('year').weight.agg(['min','max','sum']));print('birth age diff', (d.year-d.birth_year-d.age).value_counts())
