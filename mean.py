import pandas as pd
import seaborn as sbt
import matplotlib.pyplot as pyp
import numpy as np

data = pd.read_csv("penguins_size.csv")
print(data.head())

print(data.info())

print(data.columns)

print(data.shape)

print(data.tail())

print(data.isnull().sum())

print(data.describe())

print(data.dtypes)

print(data.describe(include="all"))

print(data.corr(numeric_only= True))

sbt.heatmap(data.corr(numeric_only = True), annot = True)
pyp.show()

data.select_dtypes(include = [np.number]).hist(figsize = (12,8))
pyp.show()

data.select_dtypes(include = [np.number]).plot(kind = "box", subplots = True, layout=(3,2),sharex = False, sharey = False, figsize=(8,12))
pyp.show()

print(data.island.value_counts())
print(data.species.value_counts())
print(data.sex.value_counts())

sbt.countplot(data=data, x="island")
pyp.show()

sbt.countplot(data=data, x="species")
pyp.show()

sbt.countplot(data=data, x="sex")
pyp.show()

sbt.countplot(data=data, x="island", hue="species")
pyp.show()

sbt.countplot(data=data, x="sex", hue = "species")
pyp.show()

sbt.countplot(data=data, x="island", hue = "sex")
pyp.show()

sbt.pairplot(data= data, hue="species")
pyp.show()
