# %%
# # print("heloo")

# # # %%
# # # Add more code here
# # print ("helllooo")

# # import numpy as np
# # a=np.array([1,2,3])
# # a.ndim

# # b= np.array([4,5,6])
# # print(a+b)

# # c=np.array([[1,3,2],[4,5,6]])
# # c.ndim
# # c.shape
# # c.dtype
# # a.dtype
# # a.nbytes
# # a = np.array([[1, 2, 3],
# #               [4, 5, 6]])

# # print(a[0,:,1])
# # print (np.zeros((3,3)))
# # print(np.ones((2,2)))
# # print(np.full((2,2),9))
# # print(np.full_like(a,4))
# # np.random.rand(2, 10)   
# # np.random.randint(0,11,size=(3,3))
# # %%

# import numpy as np
# m=[1,2,34,5,6]

# a=np.array([1,2,3,4,5])
# b=np.array([1,2,3,4,5])
# c=np.array([m])
# print(a+b)
# print(a+b)
# print(c)
# k=np.array([[1,2,3,4],
#             [2,3,4,5]])
# print(k)
# print(str((k.ndim))+"hellooo")
# print(str((k.shape))+"hellooo")
# print(str((k.nbytes))+"hellooo")
# print(str((k.dtype))+"hellooo")
# print(str((k.itemsize))+"hellooo")

# print(k[:])
# print(k[0,3])
# print(k[:,3])
# print(k[:1])
# print(k[1:2])
# print(k[1:2])


# print(k[:2])

import numpy as np

a=np.array([1,2,3,4,5,67,8,9,30,60,45,6])
print(np.sin(a))
print(np.sqrt(a))
print(a.size)
a.reshape(2,6)


print(a*2)
print(a.min())
b=np.array([45, 78, 23, 90, 56, 34])
print(a.sum())
print(a.max())
print(a.min())
print(a.std())
print(a.mean())

c=np.array(b)
c+=4
print(c)
print(c+b)
print(b.size)
z=np.concatenate([c,b])
print(z)
print(z.reshape(3,4))
print(z.sum())

# boolian acessing 
salaries = np.array([25000, 45000, 67000, 32000, 89000, 54000, 21000, 76000])
print(salaries[salaries>50000].mean())
print(salaries[salaries>50000].size)




# pandas 
import pandas as pd
print(pd.__version__)

import pandas as pd

data = {
    "Player":  ["Virat", "Rohit", "Dhoni", "Bumrah", "Sachin"],
    "Matches": [250, 230, 350, 120, 463],
    "Runs":    [12000, 9500, 10500, 500, 18000],
    "Average": [59.3, 45.2, 50.1, 8.2, 53.4]
}

df = pd.DataFrame(data)
print(df)
 
data = [[1, "Raj", 25],
        [2, "Priya", 30],
        [3, "Arjun", 22]]

df = pd.DataFrame(data, columns=["ID", "Name", "Age"])
print(df)

import kagglehub

# Download latest version
path = kagglehub.dataset_download("nowke9/ipldata")

print("Path to dataset files:", path)

import os
print(os.listdir(r"C:\Users\Jaspreet Singh\.cache\kagglehub\datasets\nowke9\ipldata\versions\2"))

a=pd.read_csv(r"C:\Users\Jaspreet Singh\.cache\kagglehub\datasets\nowke9\ipldata\versions\2"+"/matches.csv")
print(a.head())
print(a.shape)
print(a.size)
print(a.columns)
print(a.info)
print(a.describe())
print(a["winner"]=="")

print(a[a["winner"]=="Mumbai Indians"].value_counts())
print(len(a[a["winner"] == "Mumbai Indians"]))
mi_wins = a[a["winner"] == "Mumbai Indians"]
print(mi_wins["city"].value_counts())
print(a["venue"].value_counts().max())
print(len(a[a["winner"]=="Mumbai Indians"]))
print(a["winner"].value_counts().index[0])
print(a.columns)
print(a.season.unique())
print(a.toss_decision.unique())
print(a.season.value_counts())
print(a.player_of_match.value_counts().index[0])
k=a[a["toss_decision"]=="bat"]
print(k["winner"].value_counts().sum())
l=a[a["toss_decision"]=="field"]
print(l["winner"].value_counts().sum())
print(a["city"].value_counts().index[0])



# Teams with most wins
top_teams = a["winner"].value_counts().head(8)
import matplotlib.pyplot as plt
plt.figure(figsize=(10, 5))
plt.bar(top_teams.index, top_teams.values, color="blue")
plt.title("IPL Teams by Total Wins")
plt.xlabel("Team")
plt.ylabel("Wins")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

plt.figure(figsize=[10,5])
plt.bar(a["winner"].value_counts().head(5),[1,2,3,4,5],color="pink")
print(a["winner"].value_counts().index[:5])


import matplotlib.pyplot as plt

long_names = ["Mumbai Indians", "Chennai Super Kings", 
              "Kolkata Knight Riders", "Royal Challengers Bangalore"]
values = [109, 95, 92, 85]
plt.figure(figsize=(10, 10))

plt.subplot(2, 2, 1)
color=["pink","red","green"]
plt.bar(long_names,values,color=color)
plt.title("jassi da graph")
plt.xlabel("names")
plt.ylabel("nums")
plt.xticks(rotation=40)

plt.subplot(2,2,4)
color=["pink","red","blue"]
plt.bar(long_names,values,color=color)
plt.title("jassi da graph")
plt.xlabel("names")
plt.ylabel("nums")
plt.xticks(rotation=40)




 
print(a.columns)
print()
top_city=a["city"].value_counts().head(8)
top_city_cnt=top_city.values
print(top_city)
print(top_city_cnt)
plt.figure(figsize=[10,5])
color=["pink","green","red"]
plt.bar(top_city.index,top_city,color=color)
plt.title("top city hosted")
plt.xlabel("city")
plt.ylabel("match-histed")
plt.xticks(rotation=45)
plt.show()
print(top_city.shape)

# 1. Find total wins per team across all seasons
a.groupby("winner")["id"].count()
print(a["winner"].value_counts())

# 2. Find average win margin (by runs) per team
a.groupby("winner")["win_by_runs"].mean()

# 3. Which team won the most in each season?
a.groupby("season")["winner"].value_counts()

print(a.columns)
print(a.columns)
print(a.head())

import kagglehub
import pandas as pd
import math as m

# Download latest version
path = kagglehub.dataset_download("maso0dahmed/football-players-data")

print("Path to dataset files:", path)

a=pd.read_csv(r"C:\Users\Jaspreet Singh\.cache\kagglehub\datasets\maso0dahmed\football-players-data\versions\1\fifa_players.csv")
print(a.info())
print(a.head())
print(a.columns)
print(a.nationality.unique())
print(a[a["nationality"]=="Argentina"].overall_rating>85)

a[(a["nationality"]=="Argentina") & (a["overall_rating"] > 81)]
print(a.groupby("nationality").agg({
    "overall_rating":["mean","count", "max"]
}).sort_values(("overall_rating", "mean"), ascending=False))



ovr_mean=a.groupby("nationality")["overall_rating"].mean()
coun=a.groupby("nationality")["overall_rating"].count()
result=ovr_mean*(coun**1/2)
ovr_mean=a.groupby("nationality")["overall_rating"].mean()
coun=a.groupby("nationality")["overall_rating"].count()
sco=ovr_mean*(coun**0.5)
result=pd.DataFrame({
    "countruy": ovr_mean,
    "count":coun,
    "score":sco
})
print(result.sort_values("score",ascending=False).head(20))
print(result.sort_values("countruy",ascending=False).head(15))
print(a.groupby("nationality")["overall_rating"].count())

print(a.describe())
print(a.columns)


print(4**1/2)
import matplotlib.pyplot as plt

plt.figure(figsize=(12, 7))

plt.scatter(result["count"], 
            result["countruy"], 
            alpha=0.6,
            color="blue")

# Highlight the interesting countries
for country in ["Brazil", "England", "Spain", "Argentina", "Portugal"]:
    row = result.loc[country]
    plt.annotate(country, 
                xy=(row["count"], row["countruy"]),
                fontsize=9,
                color="red")

plt.xlabel("Number of Players")
plt.ylabel("Average Rating")
plt.title("Countries: Player Count vs Average Rating")
plt.tight_layout()
plt.show()


# data cleaning 
import numpy as np
print(a[a["value_euro"].isnull()])
print(a["value_euro"].head(20))
print(a["value_euro"].mean())
print(a["value_euro"].median())
print(a["value_euro"].max())
print(a["value_euro"].min())
print(a[a["value_euro"]==110500000.0])
print(a["value_euro"].value_counts())
a["value_euro"].fillna(a["value_euro"].median(),inplace=True)
print(a[a["value_euro"].isnull()])
print(a.columns)
l=a["overall_rating"]
m=a["value_euro"]
vfm=np.log(m)*l
value_for_money=pd.DataFrame({
    "rating":l,
    "price":m,
    "score":vfm
})

 print(a.columns)
 Which nationality has the highest average potential?
 print(a["nationality"].unique())
 print(a["potential"])
 print(a["value_euro"].sort_values(ascending=False).dropna().head(1))
 print(a.groupby("nationality")["potential"].mean().sort_values(ascending=False))
 print(a[a["dribbling"]>85].sprint_speed<)
 a[(a["dribbling"] > 85) & (a["sprint_speed"] > 85)]
 a["pot_gap"]=a["potential"]-a["overall_rating"]
 print(a["pot_gap"].sort_values(ascending=False))
  print(a.groupby("nationality")["overall_rating"].mean().sort_values(ascending=False).head())  

#  NOTE MY WORK I KNOW NOTHING
# import plotly.express as px

# value_for_money["name"] = a["name"].values

# fig = px.scatter(value_for_money, 
#                 x="rating", 
#                 y="price",
#                 hover_data=["name", "score"],
#                 title="Player Rating vs Price (Hover for details)",
#                 labels={"rating": "Overall Rating", "price": "Price (€)"},
#                 opacity=0.6)
# fig.show(renderer="browser")

# PROJECT WORK CORELATION WIN THE NUMERIC STATS AND FIND WHIC MATTHER MOST AND TOP 11 PLAYERS WOT VLUE AND MONEY 

import pandas as pd 
import matplotlib.pyplot as plt 
import seaborn as sns
a=pd.read_csv(r"C:\Users\Jaspreet Singh\.cache\kagglehub\datasets\maso0dahmed\football-players-data\versions\1\fifa_players.csv")
print(a.columns)
k=a.corr(numeric_only=True)
print(k["overall_rating"].sort_values(ascending=False))
j=k["overall_rating"].sort_values(ascending=False).values
i=k["overall_rating"].sort_values(ascending=False).index
k=pd.DataFrame({
    "attribute":i,
    "corr":j
})
print(k)

plt.figure(figsize=[10,8])
sns.heatmap(k,annot=True,fmt='.2f', cmap='coolwarm', center=0)
plt.show()


j = k["overall_rating"].sort_values(ascending=False).values
i = k["overall_rating"].sort_values(ascending=False).index
corr_df = pd.DataFrame({"attribute": i, "corr": j})

# Bar chart (better for this!)
plt.figure(figsize=(10, 8))
plt.barh(k["attribute"],k["corr"])
plt.xlabel("Correlation")
plt.title("Correlation with Overall Rating")
plt.tight_layout()
plt.show()


# Reshape so it's ONE row with multiple columns (better visual)
corr_matrix = k.set_index("attribute").T  # Transpose

plt.figure(figsize=(14, 2))
sns.heatmap(corr_matrix, annot=True, fmt='.2f', cmap='coolwarm', center=0)
plt.title("Correlation with Overall Rating")
plt.tight_layout()
plt.show()


plt.figure(figsize=(14, 14))
plt.scatter(a["overall_rating"],a["value_euro"])
plt.xlabel(ovr)
plt.ylabel()

# so below 100 mill best top 11 players dor 4-3-3 formmation
print(a[a["positions"]=="GK"])
only_gk= a[a["positions"]=="GK"]
print(only_gk.corr(numeric_only=True))
l=only_gk.corr(numeric_only=True).sort_values(by="overall_rating",ascending=False)
print(l["overall_rating"])
print(l["age"])
print(only_gk["value_euro"].mean())
print(only_gk["value_euro"].max())
print(only_gk[only_gk["value_euro"]==72000000.0])
print(72000000.0/91)
print(only_gk["overall_rating"].mean())
print(1626963.9328063242/64.49394673123487)
import numpy as np

# Use log to normalize price (expensive players don't dominate)
value_for_money = only_gk["overall_rating"] / np.log(only_gk["value_euro"]+1)
print(value_for_money.sort_values(ascending=True))
print(value_for_money.max())

# Higher score = better value
# Filter goalkeepers
only_gk = a[a["positions"] == "GK"]
only_gk=only_gk.drop(only_gk[only_gk["value_euro"].isnull()].index)
# Create value for money score
only_gk["price_per_rating"] = only_gk["value_euro"] / only_gk["overall_rating"]

best_value = only_gk.sort_values("price_per_rating")[["name", "overall_rating", "value_euro", "price_per_rating"]].head(10)
print(best_value)

import numpy as np


# Only consider decent players (rating > 70)
decent_gk = only_gk[only_gk["overall_rating"] >= 80]

# Then find best value among them
decent_gk["price_per_rating"] = decent_gk["value_euro"] / decent_gk["overall_rating"]
best_value = decent_gk.sort_values("price_per_rating")

print(best_value[["name", "overall_rating", "value_euro", "price_per_rating"]].head(10))


# Only consider decent players (rating > 70)
decent_gk = only_gk[only_gk["overall_rating"] >= 70]

# Then find best value among them
decent_gk["price_per_rating"] = decent_gk["value_euro"] / decent_gk["overall_rating"]
best_value = decent_gk.sort_values("price_per_rating")

print(best_value[["name", "overall_rating", "value_euro", "price_per_rating"]].head(10))





























