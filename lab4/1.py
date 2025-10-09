import pandas as pd
from matplotlib import pyplot as plt
import seaborn as sb
import numpy as np
#1
print(sb.get_dataset_names())

#2
#a
data = sb.load_dataset('iris')
print(data.head())
#b
df = sb.load_dataset('tips')
print(df.head())

#3
def sinplot(flip = 1):
    x = np.linspace(0, 14, 100)
    for i in range(1, 5):
        plt.plot(x, np.sin(x + i * .5) * (7 - i) * flip)

sinplot()
plt.show()

#4
def sinplot(flip=1):
    x = np.linspace(0, 14, 100)
    for i in range(1, 5):
        plt.plot(x, np.sin(x + i * .5) * (7 - i) * flip)

sb.set()
sinplot()
plt.show()

#5
def sinplot(flip=1):
    x = np.linspace(0, 14, 100)
    for i in range(1, 5):
        plt.plot(x, np.sin(x + i * .5) * (7 - i) * flip)

sb.set_style("whitegrid")
sinplot()
plt.show()

#6
def sinplot(flip=1):
    x = np.linspace(0, 14, 100)
    for i in range(1, 5):
        plt.plot(x, np.sin(x + i * .5) * (7 - i) * flip)


sb.set_style("white")
sinplot()
sb.despine()
plt.show()

#7
print(sb.axes_style())

#8
def sinplot(flip=1):
    x = np.linspace(0, 14, 100)
    for i in range(1, 5):
        plt.plot(x, np.sin(x + i * .5) * (7 - i) * flip)


sb.set_style("darkgrid", {'axes.axisbelow': False})
sinplot()
sb.despine()
plt.show()

#9

def sinplot(flip=1):
    x = np.linspace(0, 14, 100)
    for i in range(1, 5):
        plt.plot(x, np.sin(x + i * .5) * (7 - i) * flip)


sb.set_style("darkgrid", {'axes.axisbelow': True})
sinplot()
sb.despine()
plt.show()

#10
current_palette = sb.color_palette()
sb.palplot(current_palette)
plt.show()

#11
#a
current_palette = sb.color_palette()
sb.palplot(sb.color_palette("Greens"))
plt.show()
#b
current_palette = sb.color_palette()
sb.palplot(sb.color_palette("Reds"))
plt.show()

#12
current_palette = sb.color_palette()
sb.palplot(sb.color_palette("BrBG", 7))
plt.show()

#13
def sinplot(flip=1):
    x = np.linspace(0, 14, 100)
    for i in range(1, 5):
        plt.plot(x, np.sin(x + i * .5) * (7 - i) * flip)


sb.set_style("white")
sb.set_palette("husl")
sinplot()
plt.show()


#14
sb.set()
tips = sb.load_dataset('tips')
ax = sb.scatterplot(x = 'total_bill', y='tip', data = tips)
plt.show()

#15
df = sb.load_dataset('iris')
sb.distplot(df['petal_length'],kde = False)
plt.show()

#16
df = sb.load_dataset('iris')
sb.distplot(df['petal_length'], hist=False)
plt.show()

#17
df = sb.load_dataset('iris')
sb.distplot(df['petal_length'])
plt.show()

df = sb.load_dataset('iris')
sb.distplot(df['petal_length'], hist_kws = {"alpha": 1})
plt.show()

#18
df = sb.load_dataset('iris')
sb.jointplot(x = 'petal_length', y = 'petal_width', data = df)
plt.show()

#19
df = sb.load_dataset('iris')
sb.set_style("ticks")
sb.pairplot(df, hue = 'species', diag_kind = "kde", kind = "scatter", palette = "husl")
plt.show()

#20
iris = sb.load_dataset("iris")
ax = sb.pairplot(iris)
plt.show()

#21
df = sb.load_dataset('iris')
sb.stripplot(x = "species", y = "petal_length", data = df, jitter = False)
plt.show()

#22
df = sb.load_dataset('iris')
sb.stripplot(x = "species", y = "petal_length", data = df, jitter = True)
plt.show()

#23
df = sb.load_dataset('iris')
sb.swarmplot(x = "species", y = "petal_length", data = df)
plt.show()

#24
df = sb.load_dataset('iris')
sb. barplot(x = "species", y = "petal_length", data = df)
plt.show()

#25
df = sb.load_dataset('iris')
sb. boxplot(x = "species", y = "petal_length", data = df)
plt.show()

df = sb.load_dataset('iris')
sb.boxplot(data = df, orient = "h")
plt.show()

#26
df = sb.load_dataset('tips')
sb.violinplot(x = "day", y = "total_bill", data=df)
plt.show()

#27
df = sb.load_dataset('tips')
sb.violinplot(x = "day", y = "total_bill", hue = 'sex', data = df)
plt.show()

#28
df = sb.load_dataset('titanic')
sb.barplot(x = "sex", y = "survived", hue = "class", data = df)
plt.show()

#29
df = sb.load_dataset('titanic')
sb.countplot(x = "class", data = df, palette = "Blues")
plt.show()

#30
df = sb.load_dataset('titanic')
sb.pointplot(x = "sex", y = "survived", hue = "class", data = df)
plt.show()

#31
df = sb.load_dataset('tips')
sb.regplot(x = "total_bill", y = "tip", data = df)
sb.lmplot(x = "total_bill", y = "tip", data = df)
plt.show()

#32
df = sb.load_dataset('tips')
sb.lmplot(x = "size", y = "tip", data = df)
plt.show()

#33
df = sb.load_dataset('anscombe')
sb.lmplot(x="x", y="y", data=df.query("dataset == 'I'"))
plt.show()

#34
df = sb.load_dataset('anscombe')
sb.lmplot(x = "x", y = "y", data = df.query("dataset == 'II'"))
plt.show()
