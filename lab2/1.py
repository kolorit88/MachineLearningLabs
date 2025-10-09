import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from datetime import datetime
# 1

x = [0, 10, 20, 30, 40, 50]
y = [0, 32, 64, 96, 128, 160]

plt.figure(figsize=(8, 6))
plt.plot(x, y, 'b-', linewidth=2)
plt.title('DRAW LINE')
plt.xlabel('x-axis')
plt.ylabel('y-axis')
plt.grid(True, alpha=0.3)
plt.axis((0, 50, 0, 160))
plt.show()

# 2
def two_three_tasks(**kwargs):
    x = [10, 20, 30]
    y1 = [20, 40, 10]
    y2 = [40, 10, 30]

    line_style_1 = kwargs.get("line_style_1", "-")
    line_style_2 = kwargs.get("line_style_2", "-")

    plt.figure(figsize=(6, 4))
    plt.plot(x, y1, linewidth=3, color='blue', markersize=3, label='Линия 1',
             linestyle=line_style_1)
    plt.plot(x, y2, linewidth=5, color='red', markersize=5, label='Линия 2',
             linestyle=line_style_2)

    plt.xlabel('Ось X')
    plt.ylabel('Ось Y')
    plt.title('График с линиями разной ширины и цвета')
    plt.xlim(10, 30)
    plt.xticks(list(range(10, 30 + 5, 5)))
    plt.axis((10, 30, 10, 40))
    plt.legend()
    plt.show()


two_three_tasks()

# 3
two_three_tasks(line_style_1=(0, (0.5, 0.5)), line_style_2=(0, (0.8, 0.8)))

# 4
x = [1, 4, 5, 6, 7]
y = [2, 6, 3, 6, 3]

plt.figure(figsize=(8, 6))
plt.plot(x, y, linewidth=5, color='red',
         label='Линия 1', linestyle=(0, (0.5, 0.5, 1, 0.5)))
plt.plot(x, y, 'o', markersize=15, color='blue')
plt.axis((1, 8, 1, 8))
plt.show()

# 5
x_stars = [2, 3, 4.5, 6, 8]
y_stars = [1, 5, 10, 18, 20]
x_dots = [3, 4, 6, 7, 9]
y_dots = [2, 5.5, 10.2, 20, 22]

plt.figure(figsize=(8, 6))
plt.axis((0, 10, 0, 30))
plt.xticks(list(range(0, 10 + 2, 2)))

plt.scatter(x_stars, y_stars, marker='*', s=30, color='blue')
plt.scatter(x_dots, y_dots, marker='o', s=40, color='red')

plt.show()

# 6

# x = [0, 10, 20, 30, 40, 50]
# y = [0, 32, 64, 96, 128, 160]
#
# plt.figure(figsize=(8, 6))
# plt.plot(x, y, 'b-', linewidth=2)
# plt.title('DRAW LINE')
# plt.xlabel('')
# plt.ylabel('date')
# plt.title("closing stock value of alphabet inc.")
# plt.grid(True, alpha=0.3)
# plt.axis((0, 50, 0, 160))
# plt.show()

fig, ax = plt.subplots(figsize=(10, 8))
ax.set_ylim(772.5, 777.0)
ax.set_yticks([772.5 + i*0.5 for i in range(10)])
ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d'))
ax.xaxis.set_major_locator(mdates.DayLocator())

start_date = datetime(2016, 10, 3)
end_date = datetime(2016, 10, 7)
ax.set_xlim(start_date, end_date)

ax.grid(True, which='major', color='red', linestyle='-', linewidth=1)
ax.grid(True, which='minor', color='gray', linestyle=':', linewidth=0.5)
ax.xaxis.set_minor_locator(mdates.HourLocator(interval=5))
ax.yaxis.set_minor_locator(plt.MultipleLocator(0.1))

plt.xticks(rotation=45)
y = [772.5, 776.4, 776.5, 776.8, 775.2]
x = [datetime(2016, 10, i) for i in range(3, 8)]
plt.plot(x, y, 'o-', markersize=5, color='red')
plt.tight_layout()
plt.show()