"""Classify synthetic diffusion statistics, not real-world ciphertext or keys."""
import random
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report,confusion_matrix
from aes_lab import avalanche
rng=random.Random(42)
X=[];y=[]
for i in range(80):
    block=rng.randbytes(16);key=rng.randbytes(32)
    for label,counts in [(1,avalanche(block,key)["counts"]),(0,[1]*128)]:
        X.append([sum(counts)/len(counts),min(counts),max(counts)])
        y.append(label)
a,b,c,d=train_test_split(X,y,test_size=.3,random_state=42,stratify=y)
model=RandomForestClassifier(n_estimators=50,random_state=42).fit(a,c)
pred=model.predict(b)
print(confusion_matrix(d,pred))
print(classification_report(d,pred))
print("Toy dataset: AES versus identity/XOR-like diffusion. This does not identify keys or establish cryptographic security.")
