"""The questions the freeCodeCamp demographic-data-analyzer project asks, in one function."""

import pandas as pd

COLUMNS = ["age", "workclass", "fnlwgt", "education", "education-num",
           "marital-status", "occupation", "relationship", "race", "sex",
           "capital-gain", "capital-loss", "hours-per-week", "native-country", "salary"]


def load(path="adult.data.csv"):
    frame = pd.read_csv(path, header=0, names=COLUMNS, skipinitialspace=True)
    return frame.dropna()


def calculate_demographic_data(print_data=True, path="adult.data.csv"):
    df = load(path)

    race_count = df["race"].value_counts()

    average_age_men = round(float(df[df["sex"] == "Male"]["age"].mean()), 1)

    bachelors = df["education"] == "Bachelors"
    percentage_bachelors = round(float(bachelors.mean() * 100), 1)

    rich = df["salary"] == ">50K"
    higher_education = df["education"].isin(["Bachelors", "Masters", "Doctorate"])
    higher_education_rich = round(float((rich & higher_education).sum() / higher_education.sum() * 100), 1)
    lower_education_rich = round(float((rich & ~higher_education).sum() / (~higher_education).sum() * 100), 1)

    min_work_hours = int(df["hours-per-week"].min())
    at_minimum = df["hours-per-week"] == min_work_hours
    rich_percentage = round(float((rich & at_minimum).sum() / at_minimum.sum() * 100), 1)

    rich_by_country = df[rich]["native-country"].value_counts() / df["native-country"].value_counts()
    highest_earning_country = str(rich_by_country.idxmax())
    highest_earning_country_percentage = round(float(rich_by_country.max() * 100), 1)

    india_rich = df[rich & (df["native-country"] == "India")]
    top_IN_occupation = str(india_rich["occupation"].value_counts().idxmax())

    result = {
        "race_count": race_count,
        "average_age_men": average_age_men,
        "percentage_bachelors": percentage_bachelors,
        "higher_education_rich": higher_education_rich,
        "lower_education_rich": lower_education_rich,
        "min_work_hours": min_work_hours,
        "rich_percentage": rich_percentage,
        "highest_earning_country": highest_earning_country,
        "highest_earning_country_percentage": highest_earning_country_percentage,
        "top_IN_occupation": top_IN_occupation,
    }

    if print_data:
        print("Number of each race:\n", race_count)
        print("Average age of men:", average_age_men)
        print(f"Percentage with Bachelors degrees: {percentage_bachelors}%")
        print(f"Percentage with higher education that earn >50K: {higher_education_rich}%")
        print(f"Percentage without higher education that earn >50K: {lower_education_rich}%")
        print(f"Min work time: {min_work_hours} hours/week")
        print(f"Percentage of rich among those who work fewest hours: {rich_percentage}%")
        print("Country with highest percentage of rich:", highest_earning_country)
        print(f"Highest percentage of rich people in country: {highest_earning_country_percentage}%")
        print("Top occupations in India:", top_IN_occupation)

    return result


if __name__ == "__main__":
    calculate_demographic_data()
