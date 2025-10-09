import pandas as pd
import seaborn as sb
import matplotlib.pyplot as plt
import numpy as np

#1
df = pd.read_csv('howpop_train.csv')
df.drop(
 filter(lambda c: c.endswith("_lognorm"), df.columns),
 axis=1,
 inplace=True,
)

df["published"] = pd.to_datetime(df.published, yearfirst=True)
df["year"] = [d.year for d in df.published]
df["month"] = [d.month for d in df.published]
df["dayofweek"] = [d.isoweekday() for d in df.published]
df["hour"] = [d.hour for d in df.published]

#5
monthly_posts = df.groupby(['year', 'month']).size().reset_index(name='count')
monthly_posts['year_month'] = monthly_posts['year'].astype(str) + '-' + monthly_posts['month'].astype(str).str.zfill(2)
monthly_posts = monthly_posts.sort_values(['year', 'month'])

plt.figure(figsize=(20, 6))
sb.barplot(data=monthly_posts, x='year_month', y='count', palette='viridis')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# Находим месяц с максимальным количеством публикаций
max_month = monthly_posts.loc[monthly_posts['count'].idxmax()]

print(f"{max_month['year']}.{max_month['month']}: {max_month['count']}")


#6
day_week_data = df.groupby(['dayofweek', 'year']).size().reset_index(name='count')

plt.figure(figsize=(10, 6))
sb.barplot(data=day_week_data, x='dayofweek', y='count', hue='year', palette='Set2')
plt.title('Зависимость числа публикаций от дня недели по годам')
plt.xlabel('День недели')
plt.ylabel('Количество публикаций')
plt.legend(title='Год', bbox_to_anchor=(1.05, 1), loc='upper left')
plt.tight_layout()
plt.show()


#7

# Преобразуем числовые столбцы из строкового формата в числовой
def convert_to_float(value):
    if isinstance(value, str):
        value = value.replace(',', '.').replace('"', '').replace("'", "").strip()
        try:
            return float(value)
        except ValueError:
            return np.nan
    return value

# Применяем преобразование к числовым столбцам
numeric_columns = ['views', 'comments', 'favs', 'votes_plus', 'votes_minus']
for col in numeric_columns:
    if col in df.columns:
        df[col] = df[col].apply(convert_to_float)

plt.figure(figsize=(15, 10))

# График 1: Среднее количество просмотров по часам
plt.subplot(2, 2, 1)
views_by_hour = df.groupby('hour')['views'].mean().reset_index()
sb.barplot(data=views_by_hour, x='hour', y='views', palette='viridis')
plt.title('Среднее количество просмотров по часам публикации')
plt.xlabel('Час публикации')
plt.ylabel('Среднее количество просмотров')
# Неверно!!!!!!!!!!!!!!!!

# График 2: Среднее количество комментариев по часам
plt.subplot(2, 2, 2)
comments_by_hour = df.groupby('hour')['comments'].mean().reset_index()
sb.barplot(data=comments_by_hour, x='hour', y='comments', palette='coolwarm')
plt.title('Среднее количество комментариев по часам публикации')
plt.xlabel('Час публикации')
plt.ylabel('Среднее количество комментариев')
# Неверно!!!!!!!!!!!!!!!!

# График 3: Анализ по доменам

plt.subplot(2, 2, 3)
# Определяем домены
domain_analysis = df.groupby(['hour', 'domain'])['comments'].mean().reset_index()

top_domains = df['domain'].value_counts().head(3).index
domain_filtered = domain_analysis[domain_analysis['domain'].isin(top_domains)]

sb.lineplot(data=domain_filtered, x='hour', y='comments', hue='domain', marker='o')
plt.title('Средние комментарии по часам и доменам')
plt.xlabel('Час публикации')
plt.ylabel('Среднее количество комментариев')
plt.legend(title='Домен')
# Неверно!!!!!!!!!!!!!!!!


# График 4: Максимальные значения по часам
plt.subplot(2, 2, 4)
max_views_by_hour = df.groupby('hour')['views'].max().reset_index()
max_comments_by_hour = df.groupby('hour')['comments'].max().reset_index()

sb.lineplot(data=max_views_by_hour, x='hour', y='views', label='Макс просмотры', marker='o')
sb.lineplot(data=max_comments_by_hour, x='hour', y='comments', label='Макс комментарии', marker='s')
plt.title('Максимальные значения по часам публикации')
plt.xlabel('Час публикации')
plt.ylabel('Максимальное значение')
plt.legend()

plt.tight_layout()
plt.show()
# Верно!!!!!!!!!!!!!!!!

#8

if 'votes_minus' in df.columns:
    df['votes_minus'] = df['votes_minus'].apply(convert_to_float)
if 'votes_plus' in df.columns:
    df['votes_plus'] = df['votes_plus'].apply(convert_to_float)

author_stats = df.groupby('author').agg({
    'votes_minus': ['sum', 'mean', 'count'],
    'votes_plus': 'sum',
    'post_id': 'count'
}).round(2)

author_stats.columns = ['votes_minus_sum', 'votes_minus_mean', 'votes_minus_count', 'votes_plus_sum', 'post_count']
author_stats = author_stats.reset_index()

top_20_minused = author_stats.nlargest(20, 'votes_minus_sum')

plt.figure(figsize=(14, 10))
plt.subplot(2, 1, 1)
sb.barplot(data=top_20_minused, y='author', x='votes_minus_sum', palette='Reds_r')
plt.title('ТОП-20 авторов по общему количеству минусов', fontsize=14, fontweight='bold')
plt.xlabel('Общее количество минусов')
plt.ylabel('Автор')
plt.grid(axis='x', alpha=0.3)
plt.show()

#9
day_names = {
    1: 'Понедельник',
    2: 'Вторник',
    3: 'Среда',
    4: 'Четверг',
    5: 'Пятница',
    6: 'Суббота',
    7: 'Воскресенье'
}
df['day_name'] = df['dayofweek'].map(day_names)
weekday_data = df[df['day_name'].isin(['Понедельник', 'Суббота'])].copy()

def get_time_of_day(hour):
    if 5 <= hour <= 11:
        return 'Утро (5-11)'
    elif 12 <= hour <= 17:
        return 'День (12-17)'
    elif 18 <= hour <= 23:
        return 'Вечер (18-23)'
    else:
        return 'Ночь (0-4)'

weekday_data['time_of_day'] = weekday_data['hour'].apply(get_time_of_day)

plt.figure(figsize=(15, 10))
plt.subplot(2, 2, 1)
time_order = ['Утро (5-11)', 'День (12-17)', 'Вечер (18-23)', 'Ночь (0-4)']
sb.countplot(data=weekday_data, x='day_name', hue='time_of_day', hue_order=time_order,
              palette=['#FF9999', '#66B2FF', '#FFD700', '#999999'])
plt.title('Распределение количества публикаций по времени суток')
plt.xlabel('День недели')
plt.ylabel('Количество публикаций')
plt.legend(title='Время суток', bbox_to_anchor=(1.05, 1), loc='upper left')
plt.show()

#Чаще всего пишут днем