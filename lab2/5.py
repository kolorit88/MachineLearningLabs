import matplotlib.pyplot as plt
import numpy as np
# 1
languages = ['Java', 'Python', 'PHP', 'JavaScript', 'C#', 'C++']
popularity = [22, 17.6, 8.8, 8, 7.7, 6.7]

plt.figure(figsize=(8, 10))

x_positions = [2, 7, 12, 17, 22, 27]

plt.bar(x_positions, popularity, color="blue",
        edgecolor='black', linewidth=1, width=4)

plt.xlabel('Languages')
plt.ylabel('Popularity')
plt.title('Popularity of Programming Language Worldwide, Oct 2017 compared to a year ago')

plt.grid(which='major', color="red", linestyle='-', linewidth=1, alpha=0.7)
plt.grid(which='minor', linestyle='--', linewidth=0.5, alpha=0.4)

plt.yticks(np.arange(0, 26, 5))
plt.gca().set_yticks(np.arange(0, 26, 1), minor=True)

plt.gca().set_xticks(np.arange(0, 31, 5))
plt.gca().set_xticks(np.arange(0, 31, 1), minor=True)

plt.gca().tick_params(which='minor', length=0)

plt.xticks(np.linspace(0, 25, 6), languages)

plt.ylim(0, 25)
plt.xlim(0, 30)

plt.show()

# 2
languages = ['Java', 'Python', 'PHP', 'JavaScript', 'C#', 'C++']
popularity = [22, 17.6, 8.8, 8, 7.7, 6.7]

plt.figure(figsize=(10, 8))

y_positions = [2, 7, 12, 17, 22, 27]

plt.barh(y_positions, popularity, color="green",
         edgecolor='black', linewidth=1, height=4)

plt.ylabel('Languages', labelpad=10)
plt.xlabel('Popularity', labelpad=10)
plt.title('Popularity of Programming Language Worldwide, Oct 2017 compared to a year ago',
         pad=20)

plt.grid(which='major', color="red", linestyle='-', linewidth=1, alpha=0.7)
plt.grid(which='minor', linestyle='--', linewidth=0.5, alpha=0.4)

plt.xticks(np.arange(0, 26, 5))
plt.gca().set_xticks(np.arange(0, 26, 1), minor=True)

plt.gca().set_yticks(np.arange(0, 31, 5))
plt.gca().set_yticks(np.arange(0, 31, 1), minor=True)

plt.yticks(np.linspace(0, 25, 6), languages)

plt.gca().tick_params(which='minor', length=0)

plt.xlim(0, 25)
plt.ylim(0, 30)

plt.show()

# 3
languages = ['Java', 'Python', 'PHP', 'JavaScript', 'C#', 'C++']
popularity = [22, 17.6, 8.8, 8, 7.7, 6.7]

plt.figure(figsize=(10, 8))

x_positions = [2, 7, 12, 17, 22, 27]
colors = ['red', 'black', 'green', 'blue', 'yellow', 'cyan']

plt.bar(x_positions, popularity, color=colors,
        edgecolor='black', linewidth=1, width=4)

plt.xlabel('Languages', labelpad=10)
plt.ylabel('Popularity', labelpad=10)
plt.title('Popularity of Programming Language Worldwide, Oct 2017 compared to a year ago',
         pad=20)

plt.grid(which='major', color="red", linestyle='-', linewidth=1, alpha=0.7)
plt.grid(which='minor', linestyle='--', linewidth=0.5, alpha=0.4)

plt.yticks(np.arange(0, 26, 5))
plt.gca().set_yticks(np.arange(0, 26, 1), minor=True)

plt.gca().set_xticks(np.arange(0, 31, 5))
plt.gca().set_xticks(np.arange(0, 31, 1), minor=True)

plt.gca().tick_params(which='minor', length=0)

plt.xticks(np.linspace(0, 25, 6), languages)

plt.ylim(0, 25)
plt.xlim(0, 30)

plt.show()

# 4
languages = ['Java', 'Python', 'PHP', 'JavaScript', 'C#', 'C++']
popularity = [22, 17.6, 8.8, 8, 7.7, 6.7]

plt.figure(figsize=(10, 8))

x_positions = [2, 7, 12, 17, 22, 27]

bars = plt.bar(x_positions, popularity, color="blue",
               edgecolor='black', linewidth=1, width=4)

plt.xlabel('Languages', labelpad=10)
plt.ylabel('Popularity', labelpad=10)
plt.title('Popularity of Programming Language Worldwide, Oct 2017 compared to a year ago',
         pad=20)

plt.grid(which='major', color="red", linestyle='-', linewidth=1, alpha=0.7)
plt.grid(which='minor', linestyle='--', linewidth=0.5, alpha=0.4)

plt.yticks(np.arange(0, 26, 5))
plt.gca().set_yticks(np.arange(0, 26, 1), minor=True)

plt.gca().set_xticks(np.arange(0, 31, 5))
plt.gca().set_xticks(np.arange(0, 31, 1), minor=True)

plt.gca().tick_params(which='minor', length=0)

plt.xticks(np.linspace(0, 25, 6), languages)

plt.ylim(0, 25)
plt.xlim(0, 30)

for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width() / 2., height + 0.1,
             f'{height:.6f}', ha='center', va='bottom')
plt.show()


# 5
languages = ['Java', 'Python', 'PHP', 'JavaScript', 'C#', 'C++']
popularity = [22, 17.8, 8.85, 7.9, 7.8, 6.8]

plt.figure(figsize=(10, 8))

x_positions = [0.25, 5.5, 11, 17.25, 20.5, 25.75]
widths = [0.5, 1, 2, 4.5, 1, 1.5]

plt.bar(x_positions, popularity, color="blue",
        edgecolor='black', linewidth=1, width=widths)

plt.xlabel('Languages', labelpad=10)
plt.ylabel('Popularity', labelpad=10)
plt.title('Popularity of Programming Language Worldwide, Oct 2017 compared to a year ago',
         pad=20)

plt.grid(which='major', color="red", linestyle='-', linewidth=1, alpha=0.7)
plt.grid(which='minor', linestyle='--', linewidth=0.5, alpha=0.7)

plt.yticks(np.arange(0, 26, 5))
plt.gca().set_yticks(np.arange(0, 26, 1), minor=True)

plt.gca().set_xticks(np.arange(0, 31, 5))
plt.gca().set_xticks(np.arange(0, 31, 1), minor=True)

plt.gca().tick_params(which='minor', length=0)

plt.xticks(np.linspace(0, 25, 6), languages)

plt.ylim(0, 25)
plt.xlim(0, 30)

plt.show()

# 6
persons = ['G1', 'G2', 'G3', 'G4', 'G5']
men_scores = [22, 30, 33, 30, 26]
women_scores = [25, 32, 30, 35, 29]

plt.figure(figsize=(10, 8))

x_positions = np.array([2, 7, 12, 17, 22])
bar_width = 1.5

plt.bar(x_positions - bar_width / 2, men_scores,
        color='green', edgecolor='black', linewidth=1,
        width=bar_width, label='Men')

plt.bar(x_positions + bar_width / 2, women_scores,
        color='red', edgecolor='black', linewidth=1,
        width=bar_width, label='Women')

plt.xlabel('Person', labelpad=10)
plt.ylabel('Score', labelpad=10)
plt.title('Scores by person', pad=20)

plt.yticks(np.arange(0, 36, 5))
plt.gca().set_yticks(np.arange(0, 36, 1), minor=True)

plt.gca().set_xticks(np.arange(0, 26, 5))
plt.gca().set_xticks(np.arange(0, 26, 1), minor=True)

plt.gca().tick_params(which='minor', length=0)
plt.gca().tick_params(axis='y', direction='in', which='both',
                      left=True, right=True, labelleft=True, labelright=False)

plt.gca().tick_params(axis='x', direction='in', which='major',
                      bottom=False, top=True, labelbottom=True, labeltop=False)

plt.xticks(x_positions, persons)

plt.ylim(0, 35)
plt.xlim(0, 25)

plt.legend()

plt.show()

# 7
languages = ['Java', 'Python', 'PHP', 'JavaScript', 'C#', 'C++']
percentages = [31.3, 24.8, 12.4, 11.3, 10.8, 9.4]
colors = ["#5C8FDB", "#F39548", "#60C265", "#DA4646", "#BD73BD", "#8F695A"]

plt.figure(figsize=(10, 8))

java_explode = (0.1, 0, 0, 0, 0, 0)
contour = {'edgecolor': 'black'}

plt.pie(
    percentages, labels=languages, colors=colors,
    autopct='%1.1f%%', startangle=140, explode=java_explode,
    shadow=True, wedgeprops=contour)

plt.show()


# 8
languages = ['Java', 'Python', 'PHP', 'JavaScript', 'C#', 'C++']
percentages = [31.3, 24.8, 12.4, 11.3, 10.8, 9.4]
colors = ["#5C8FDB", "#F39548", "#60C265", "#DA4646", "#BD73BD", "#8F695A"]

plt.figure(figsize=(10, 8))

java_explode = (0.1, 0, 0, 0, 0, 0.1)
contour = {'edgecolor': 'black'}

plt.pie(
    percentages, labels=languages, colors=colors,
    autopct='%1.1f%%', startangle=140, explode=java_explode,
    shadow=True, wedgeprops=contour)

plt.title('Popularity of Programming Language Worldwide, Oct 2017 compared to a year ago',
          pad=10,
          bbox=dict(facecolor="#ADADAD", edgecolor='black', boxstyle='round,pad=0.5'))
plt.show()
