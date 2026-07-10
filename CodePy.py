import numpy as np
import pandas as pd
from matplotlib import pyplot as plt
from matplotlib.animation import FuncAnimation

df = pd.read_excel("Countries_Data.xls",sheet_name="Data")
df.columns = df.iloc[2].values
df = df[3:]
columns = ["Country Name","Country Code"]+list(df.columns[-25:])
countries = df[(df["Country Name"]=="United States")|(df["Country Name"]=="China")|(df["Country Name"]=="Germany")|
               (df["Country Name"]=="Japan")|(df["Country Name"]=="India")|(df["Country Name"]=="United Kingdom")|(df["Country Name"]=="France")]
dff = countries[columns]
dff.index = range(1,len(dff["Country Name"])+1)

years  = list(dff.columns[-25:])
names  = list(dff["Country Name"])
colors = ["darkorange","gold","lawngreen","aqua","deepskyblue","magenta","hotpink"]
fig,ax = plt.subplots(figsize=(8,6))
bars = plt.bar(names,dff[years[0]],color=colors,edgecolor="black",linewidth=1,width=0.7)
ax.set_xlabel("Countries",fontsize=12,color="blue")
ax.set_ylabel("GDP in USD (1e13 = 10Trillion)",fontsize=12,color="blue")
ax.set_title(f"GDP in {years[0]}",fontsize=16,color="orangered")
ax.set_ylim(0,3e13)

def update(year):
    for bar, new_height in zip(bars,dff[year]):
        bar.set_height(new_height)
    ax.set_title(f"GDP in {year}")
anim = FuncAnimation(fig, update, frames=years, repeat=True)
plt.tight_layout()
plt.show()