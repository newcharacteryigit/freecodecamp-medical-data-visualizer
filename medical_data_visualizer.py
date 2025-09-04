import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# 1
df = pd.read_csv("medical_examination.csv")


overweight_list = []

for i in df["weight"] / (df["height"]/100)**2:
    if i > 25:
        overweight_list.append(1)
    else:
        overweight_list.append(0)
# 2
df['overweight'] = overweight_list

# 3
df.loc[df["cholesterol"] == 1, "cholesterol"] = 0
df.loc[df["cholesterol"] > 1, "cholesterol"] = 1
df.loc[df["gluc"] == 1, "gluc"] = 0
df.loc[df["gluc"] > 1, "gluc"] = 1
# 4
def draw_cat_plot():
    # 5
    df_cat = pd.melt(
        df,
        id_vars=["cardio"],
        value_vars=["cholesterol", "gluc","smoke","alco","active","overweight"]
    )

    

    # 6
    df_cat = (
        df_cat
        .groupby(['cardio', 'variable', 'value'])
        .size()
        .reset_index(name='total')
    )
    # 7
    exercise = sns.load_dataset("exercise")

    g = sns.catplot(
        x="variable",
        y="total",  
        hue="value",
        col="cardio",  
        data=df_cat,    
        kind="bar"   
    )

    # 8
    fig = g.fig


    # 9
    fig.savefig('catplot.png')
    return fig


# 10
def draw_heat_map():
    # 11
    df_heat = df
    for x in df_heat.index:
        if df_heat.loc[x, "ap_lo"] > df_heat.loc[x, "ap_hi"]:
            df_heat.drop(x, inplace = True)

    for x in df_heat.index:
        if df_heat.loc[x, "height"] < df_heat["height"].quantile(0.025):
            df_heat.drop(x, inplace = True)
    for x in df_heat.index:
        if df_heat.loc[x, "height"] > df_heat["height"].quantile(0.975):
            df_heat.drop(x, inplace = True)

    for x in df_heat.index:
        if df_heat.loc[x, "weight"] < df_heat["weight"].quantile(0.025):
            df_heat.drop(x, inplace = True)
    for x in df_heat.index:
        if df_heat.loc[x, "weight"] > df_heat["weight"].quantile(0.975):
            df_heat.drop(x, inplace = True)
    # 12
    corr = round(df_heat.corr(),1)

    # 13
    mask = np.triu(np.ones_like(corr, dtype=bool))



    # 14
    fig, ax = plt.subplots()

    # 15
    sns.heatmap(corr, mask=mask, annot=True, cmap='coolwarm', linewidths=0.5)


    # 16
    fig.savefig('heatmap.png')
    return fig
