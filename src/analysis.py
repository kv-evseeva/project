import numpy as np
import matplotlib.pyplot as plt

from load_data import load_data

def average(numbers):
    return sum(numbers) / len(numbers)


def group_by(movies, field):
    groups = {}
    for movie in movies:
        key = movie[field]
        if key not in groups:
            groups[key] = []
        groups[key].append(movie["duration"])
    return groups


def group_averages(groups):
    result = {}
    for key in groups:
        result[key] = average(groups[key])
    return result


movies = load_data()
durations = []

for movie in movies:
    durations.append(movie["duration"])

countries = group_by(movies, "country")
years = group_by(movies, "year")
country_averages = group_averages(countries)
year_averages = group_averages(years)

count = len(movies)

avg_duration = average(durations)

best_country = max(country_averages, key=country_averages.get)

print("Средняя продолжительность по годам:")
for year in sorted(year_averages):
    print(year, round(year_averages[year], 2))

country1 = "United States"
country2 = "India"
if country1 in country_averages and country2 in country_averages:
    difference = country_averages[country1] - country_averages[country2]
else:
    difference = None

avg_hours = avg_duration / 60  # перевод средней продолжительности из минут в часы

with open("../results/answers.txt", "w", encoding="utf-8") as file:
    file.write(f"Количество фильмов: {count}\n")
    file.write(f"Средняя продолжительность: {avg_duration:.2f} мин.\n")
    file.write(
        f"Страна с самой большой средней продолжительностью: "
        f"{best_country}\n"
    )
    file.write("\nСредняя продолжительность по годам:\n")
    for year in sorted(year_averages):
        file.write(f"{year}: {year_averages[year]:.2f} мин.\n")
    if difference is not None:
        file.write(
            f"\nРазница между США и Индией: {difference:.2f} мин.\n"
        )
    file.write(f"Средняя продолжительность: {avg_hours:.2f} ч.\n")

values = np.array(durations)

print("Форма массива:", values.shape)
print("Среднее:", values.mean())
print("Максимум:", values.max())

above_average = values[values > values.mean()]

print("Фильмов длиннее среднего:", len(above_average))

table = []

for movie in movies:
    table.append([movie["year"], movie["duration"]])

table = np.array(table)

print("Форма таблицы:", table.shape)
print("Первые три строки:")
print(table[:3, :2])

# Линейный график по годам
years_list = sorted(year_averages)
year_values = []

for year in years_list:
    year_values.append(year_averages[year])

fig, ax = plt.subplots()

ax.plot(years_list, year_values)
ax.set_title("Average movie duration by year")
ax.set_xlabel("Year")
ax.set_ylabel("Duration (minutes)")

fig.savefig("../charts/by_year.png")
plt.close(fig)


# Столбчатый график по странам
country_names = list(country_averages.keys())
country_values = list(country_averages.values())

fig, ax = plt.subplots()

ax.bar(country_names, country_values)
ax.set_title("Average movie duration by country")
ax.set_xlabel("Country")
ax.set_ylabel("Duration (minutes)")
ax.set_ylim(bottom=0)
ax.tick_params(axis="x", rotation=90)

fig.savefig("../charts/by_country.png", bbox_inches="tight")
plt.close(fig)


# Гистограмма
fig, ax = plt.subplots()

ax.hist(durations, bins=10)
ax.set_title("Movie duration distribution")
ax.set_xlabel("Duration (minutes)")
ax.set_ylabel("Number of movies")

fig.savefig("../charts/histogram.png")
plt.close(fig)


# Диаграмма рассеяния
movie_years = []

for movie in movies:
    movie_years.append(movie["year"])

fig, ax = plt.subplots()

ax.scatter(movie_years, durations)
ax.set_title("Movie duration and release year")
ax.set_xlabel("Year")
ax.set_ylabel("Duration (minutes)")

fig.savefig("../charts/scatter.png")
plt.close(fig)
