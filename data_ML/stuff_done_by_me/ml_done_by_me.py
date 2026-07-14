#%%
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler


a=pd.read_csv(r"C:\Users\Jaspreet Singh\.cache\kagglehub\datasets\maso0dahmed\football-players-data\versions\1\fifa_players.csv")
print(a.columns)


# Step 1 - choose input stats
features = ['crossing', 'finishing', 'heading_accuracy', 'short_passing', 
       'volleys', 'dribbling', 'curve', 'freekick_accuracy', 'long_passing',
       'ball_control', 'acceleration', 'sprint_speed', 'agility', 'reactions',
       'balance', 'shot_power', 'jumping', 'stamina', 'strength', 'long_shots',
       'aggression', 'interceptions', 'positioning', 'vision', 'penalties',
       'composure', 'marking', 'standing_tackle', 'sliding_tackle',
       'international_reputation(1-5)', 'weak_foot(1-5)', 'skill_moves(1-5)']

# Step 2 - separate inputs and output
X = a[features].dropna()

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)
y = a.loc[X.index, "overall_rating"]

# messi_index = a[a["name"] == "L. Messi"].index[0]

# Step 3 - split data into training and testing
X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.2)

# print("Messi in training set:", messi_index in X_train.index())

# Step 4 - train the model
model = LinearRegression()
model.fit(X_train, y_train)

# Step 5 - test it
print("Model accuracy:", model.score(X_test, y_test))
print("the socre wit train:", model.score(X_train,y_train))

weights = pd.Series(model.coef_, index=features)
print(weights.sort_values(ascending=False))

# Predict rating for a custom player
# Format: same order as your features list
test_player = scaler.transform( pd.DataFrame([{
    'crossing': 85, 'finishing': 95, 'heading_accuracy': 70,
    'short_passing': 90, 'volleys': 86, 'dribbling': 96,
    'curve': 93, 'freekick_accuracy': 94, 'long_passing': 87,
    'ball_control': 96, 'acceleration': 91, 'sprint_speed': 86,
    'agility': 91, 'reactions': 95, 'balance': 95,
    'shot_power': 85, 'jumping': 68, 'stamina': 72,
    'strength': 69, 'long_shots': 94, 'aggression': 48,
    'interceptions': 22, 'positioning': 94, 'vision': 94,
    'penalties': 75, 'composure': 96, 'marking': 33,
    'standing_tackle': 35, 'sliding_tackle': 24,
    'international_reputation(1-5)': 5,
'weak_foot(1-5)': 4,
'skill_moves(1-5)': 4
}]))

print("Predicted rating:", model.predict(test_player)[0])

from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split

x=a[features].dropna()
scaler=StandardScaler()

y=a.loc[x.index,"overall_rating"]
x=scaler.fit_transform(x)
X_train,X_test,y_train,y_test=train_test_split(x,y)

model=RandomForestRegressor(n_estimators=100, max_depth=10, random_state=42)
model=model.fit(X_train,y_train)
print("the socre wit train:", model.score(X_train,y_train))
print("the socre wit test:", model.score(X_test,y_test))

from sklearn.linear_model import Ridge 
from sklearn.model_selection import train_test_split

x=a[features].dropna()
scaler=StandardScaler()

y=a.loc[x.index,"overall_rating"]
x=scaler.fit_transform(x)
X_train,X_test,y_train,y_test=train_test_split(x,y)

model = XGBRegressor(n_estimators=100, max_depth=4, random_state=42)
model=model.fit(X_train,y_train)
print("the socre wit train:", model.score(X_train,y_train))
print("the socre wit test:", model.score(X_test,y_test))