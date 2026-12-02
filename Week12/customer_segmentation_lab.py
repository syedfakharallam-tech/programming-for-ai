from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import joblib, sklearn
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler, FunctionTransformer
from sklearn.pipeline import make_pipeline
from sklearn.metrics import silhouette_score, adjusted_rand_score
from sklearn.decomposition import PCA

W = Path(__file__).resolve().parent / 'week12'
for folder in ['data','reports','figures','models']:
    (W/folder).mkdir(parents=True, exist_ok=True)
R = W/'reports'
F = ['Fresh','Milk','Grocery','Frozen','Detergents_Paper','Delicassen']
d = pd.read_csv(W/'data/wholesale_customers.csv')
assert d.shape == (440,8) and set(d)==set(F+['Channel','Region'])
assert np.isfinite(d.to_numpy()).all() and d[F].ge(0).all().all()
assert set(d.Channel)=={1,2} and set(d.Region)=={1,2,3}
print(d.head(), d.dtypes, 'Missing:',d.isna().sum().sum(),'Duplicates:',d.duplicated().sum())
X=d[F].copy(); print(X.describe(), X.skew())
X.describe().to_csv(R/'descriptive.csv')
p=make_pipeline(FunctionTransformer(np.log1p,inverse_func=np.expm1),StandardScaler())
Z=p.fit_transform(X)
assert np.allclose(Z.mean(0),0) and np.allclose(Z.std(0),1)
def fit(z,k,seed=42):
    return KMeans(n_clusters=k,random_state=seed,n_init=10).fit(z)
ref=fit(Z,3).labels_
rows=[]
for name,z in [('Raw',X.to_numpy()),('Standardised',StandardScaler().fit_transform(X)),('Log + scaled',Z)]:
    l=fit(z,3).labels_; rows.append([name,str(np.bincount(l).tolist()),adjusted_rand_score(ref,l)])
rep=pd.DataFrame(rows,columns=['representation','sizes','ARI']); rep.to_csv(R/'representations.csv',index=False)
rows=[]; models={}
for k in range(1,9):
    m=fit(Z,k); models[k]=m; counts=np.bincount(m.labels_); rows.append([k,m.inertia_,silhouette_score(Z,m.labels_) if k>1 else np.nan,counts.min(),counts.max()])
c=pd.DataFrame(rows,columns=['k','inertia','silhouette','smallest','largest']); c.to_csv(R/'k_evaluation.csv',index=False)
for k in [2,3,4]:
    d.assign(cluster=models[k].labels_).groupby('cluster')[F].median().to_csv(R/f'candidate_{k}_medians.csv')
# Three groups provide a compact pilot with differentiated spending patterns.
k=3; m=models[k]; l=m.labels_; a=d.copy(); a.insert(0,'customer_id',np.arange(1,len(a)+1)); a['cluster']=l; a['total_spend_mu']=X.sum(axis=1)
a.to_csv(R/'clustered_customers.csv',index=False)
g=a.groupby('cluster'); s=g.size().to_frame('customers'); s['customer_share']=s.customers/len(a); s['spend_mu']=g.total_spend_mu.sum(); s['spend_share']=s.spend_mu/s.spend_mu.sum(); assert s.customers.sum()==440 and np.isclose(s.spend_share.sum(),1)
s.to_csv(R/'segment_summary.csv'); med=g[F].median(); med.to_csv(R/'segment_medians.csv'); g[F].mean().to_csv(R/'segment_means.csv'); pd.crosstab(a.cluster,a.Channel,normalize='index').to_csv(R/'channel_context.csv'); pd.DataFrame(p.inverse_transform(m.cluster_centers_),columns=F).to_csv(R/'inverse_centers_mu.csv',index=False)
fig,ax=plt.subplots(1,2,figsize=(9,3)); ax[0].hist(X.Grocery,bins=25); ax[0].set(xlabel='Grocery (m.u.)',ylabel='Customers'); ax[1].hist(np.log1p(X.Grocery),bins=25); ax[1].set(xlabel='log(1 + Grocery)',ylabel='Customers'); fig.tight_layout(); fig.savefig(W/'figures/spending_skew.png'); plt.close(fig)
fig,ax=plt.subplots(1,2,figsize=(9,3)); ax[0].plot(c.k,c.inertia,'o-'); ax[0].set(xlabel='k',ylabel='Inertia'); ax[1].plot(c.k,c.silhouette,'o-'); ax[1].set(xlabel='k',ylabel='Silhouette'); fig.tight_layout(); fig.savefig(W/'figures/k_evaluation.png'); plt.close(fig)
pca=PCA(2); V=pca.fit_transform(Z); fig,ax=plt.subplots();
for j in range(k): ax.scatter(*V[l==j].T,label=f'Segment {j}',alpha=.7)
ax.set(xlabel='PC1',ylabel='PC2'); ax.legend(); fig.tight_layout(); fig.savefig(W/'figures/pca_clusters.png'); plt.close(fig)
st=[]
for seed in [1,10,21,42,100]:
    t=fit(Z,k,seed); st.append([seed,t.inertia_,silhouette_score(Z,t.labels_),adjusted_rand_score(l,t.labels_)])
st=pd.DataFrame(st,columns=['seed','inertia','silhouette','ARI_vs_final']); st.to_csv(R/'stability.csv',index=False)
bundle=dict(features=F,preprocessor=p,model=m,selected_k=k,units='annual spending in source monetary units',sklearn_version=sklearn.__version__); path=W/'models/wholesale_segments.joblib'; joblib.dump(bundle,path); b=joblib.load(path); assert np.array_equal(b['model'].predict(b['preprocessor'].transform(X[F])),l)
new=pd.DataFrame([[12000,5000,8000,2500,1800,1500]],columns=F); assert set(new)==set(F) and np.isfinite(new.to_numpy()).all() and new.ge(0).all().all(); assigned=int(b['model'].predict(b['preprocessor'].transform(new[F]))[0]); outside=[f for f in F if not X[f].min()<=new[f].iloc[0]<=X[f].max()]
print(rep.to_string(index=False),c.to_string(index=False),s,med,st, 'PCA',pca.explained_variance_ratio_, 'Assigned',assigned,'Outside',outside,'Reload verified')
