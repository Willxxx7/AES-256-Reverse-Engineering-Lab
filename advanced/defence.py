"""Synthetic risk forecasting and receding-horizon control."""
import itertools
import numpy as np
from sklearn.linear_model import LinearRegression
def simulate():
    rng=np.random.default_rng(42)
    x=rng.uniform(0,100,(300,2))
    y=np.maximum(0,.8*x[:,0]+.3*x[:,1]+rng.normal(0,2,300))
    model=LinearRegression().fit(x[:240],y[:240])
    error=float(np.mean(abs(model.predict(x[240:])-y[240:])))
    risk=20.; rows=[]
    for load in [30,50,80,90,70,40,20]:
        def predict(s,u): return max(0,float(model.predict([[s,load]])[0])-15*u)
        def cost(plan):
            s=risk; total=0
            for u in plan:
                s=predict(s,u);total+=s*s+150*u*u
            return total
        plan=min(itertools.product(range(3),repeat=3),key=cost)
        risk=predict(risk,plan[0])
        rows.append(dict(load=load,action=plan[0],predicted_risk=risk))
    return dict(held_out_mae=error,simulation=rows)
if __name__=="__main__":
    import json
    print(json.dumps(simulate(),indent=2))
