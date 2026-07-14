#%%
import numpy as np
from sklearn.linear_model import LinearRegression

x=np.array([1,2,3,4,5,6,7,8,9,10])
x=x.reshape(-1, 1)
y=np.array([2,4,6,8,10,12,14,16,19,20])
y=y.reshape(-1, 1)
model=LinearRegression()
model.fit(x,y)
model.predict([[0]])


import pandas as pd
from sklearn.linear_model import LogisticRegression

df = pd.DataFrame({
    "study_hours": [7, 5, 1, 2, 2, 0, 9, 3, 5, 1],
    "attendance": [90, 80, 41, 50, 92, 90, 70, 77, 53, 33],
    "assignment": [4, 3, 2, 2, 2, 3, 4, 1, 5, 5],
    "pass": [1, 1, 0, 1, 1, 1, 1, 0, 1, 1]
})

X = df[["study_hours", "attendance", "assignment"]]

y = df["pass"]
model=LogisticRegression()
model.fit(X,y)
# m=np.array()
# m=m.reshape(3,1)
model.predict([[-500,0,60]])





from sklearn.tree import DecisionTreeClassifier 
from sklearn.tree import export_text
from sklearn.tree import plot_tree
import matplotlib.pyplot as plt

x=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]
x=np.array(x).reshape(20,1)
print(x.shape)

y=[0,0,0,0,0,0,0,0,0,0,1,1,1,1,1,1,1,1,1,1]
y=[0,1,0,1,0,1,0,1,0,1,0,1,0,1,0,1,0,1,0,1]
print(len(y))
model=DecisionTreeClassifier()
model.fit(x,y)
model.predict([[3]])
model.predict_proba([[10000001]])

plt.figure(figsize=(40,20))

plot_tree(
    model,
    max_depth=20,
    feature_names=["numbers"],
    class_names=["odd","even"]
)

import pandas as pd
df = pd.DataFrame({
    "experience":      [1,2,3,4,5,6,7,8,2,4,6,8,3,5,7,9,0,4,6,8],
    "coding_score":    [45,50,55,65,70,80,85,95,60,68,78,90,52,72,88,98,66,66,82,94],
    "communication":   [40,45,50,55,60,65,70,75,80,40,85,60,45,55,75,80,75,70,65,90],
    "degree":          [0,0,0,1,1,1,1,1,0,1,1,1,0,1,1,1,0,1,1,1],
    "hired":           [0,0,0,1,1,1,1,1,0,1,1,1,0,1,1,1,1,1,1,1]
})

X = df.drop("hired", axis=1)
y = df["hired"]

model = DecisionTreeClassifier(random_state=42)

model.fit(X, y)
plt.figure(figsize=(12,8))
plot_tree(
    model,
    feature_names=X.columns,
    class_names=["Not Hired", "Hired"],
    filled=True,
    rounded=True,
    fontsize=10
)

from sklearn.ensemble import RandomForestClassifier
df = pd.DataFrame({
    "experience":      [1,2,3,4,5,6,7,8,2,4,6,8,3,5,7,9,0,4,6,8],
    "coding_score":    [45,50,55,65,70,80,85,95,60,68,78,90,52,72,88,98,66,66,82,94],
    "communication":   [40,45,50,55,60,65,70,75,80,40,85,60,45,55,75,80,75,70,65,90],
    "degree":          [0,0,0,1,1,1,1,1,0,1,1,1,0,1,1,1,0,1,1,1],
    "hired":           [0,0,0,1,1,1,1,1,0,1,1,1,0,1,1,1,1,1,1,1]
})

X = df.drop("hired", axis=1)
y = df["hired"]

model = RandomForestClassifier(n_estimators = 100,random_state=42)
model.fit(X,y)
model.predict([[1,60,78,0]])
plot_tree(
    model.estimators_[4],
    feature_names=X.columns,
    class_names=["Not Hired", "Hired"],
    filled=True,
    rounded=True
)








