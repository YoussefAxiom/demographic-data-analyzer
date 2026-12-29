# Demographic Data Analyzer

Answers questions about the 1994 Census database with pandas: race distribution, average age of men, share of bachelor's degrees, income split by education level, minimum weekly hours, and the country with the highest share of high earners.

This is project 2 of the five freeCodeCamp **Data Analysis with Python** certification projects. The notebook holds the solution and freeCodeCamp's grading values, packed into two test methods instead of the ten freeCodeCamp ships.

## What it does

- Race distribution across the census sample
- Average age of men
- Percentage of people with a Bachelor's degree
- Percentage of people with higher education (Bachelors, Masters, Doctorate) earning more than 50K, and the same for the rest
- Minimum number of weekly work hours
- Percentage of people with minimum hours who earn more than 50K
- Country with the highest percentage of people earning more than 50K
- Most popular occupation for people earning more than 50K in India

## Data

adult.data.csv, loaded straight from the freeCodeCamp boilerplate repository

## Files

| File | What it is |
| --- | --- |
| `2-Demographic-Data-Analyzer.ipynb` | The notebook: solution cells plus a two-test version of freeCodeCamp's grading tests |
| `requirements.txt` | The packages the notebook imports |

## Run it

```bash
pip install -r requirements.txt
jupyter notebook 2-Demographic-Data-Analyzer.ipynb
```

The notebook reads its data over HTTP from the freeCodeCamp boilerplate repository, so the first run needs an internet connection. After that the data is cached by pandas in the kernel only; nothing is written to disk.

## Notebook

The same notebook is also on Google Colab: https://colab.research.google.com/drive/1qgQpwfPHagTFmNZdj346mbp_Q6rzwRec

## Notes

- The tests in the last cell check the same expected values as freeCodeCamp's ten grading tests, packed into two methods. They are a shortened version, not the boilerplate file unmodified. The CI job runs this repository's own suite in `test_demographic_data.py`, not freeCodeCamp's.
- The data is the freeCodeCamp boilerplate data set, not personal data.

## The working module

The notebook is the answer as freeCodeCamp wants it. `demographic_data.py` answers the same ten questions as a module, with the real census extract committed beside it (`adult.data.csv`, 32,561 rows):

```bash
python demographic_data.py      # prints the ten answers
python -m unittest -v           # 9 tests over the ten questions
```

Real values from this data: race counts 27816 / 3124 / 1039 / 311 / 271, average age of men **39.4**, bachelor's degrees **16.4%**, higher education earning over 50K **46.5%** against **17.4%** without, minimum weekly hours **1**, of whom **10.0%** earn over 50K, highest-earning country **Iran at 41.9%**, and the top occupation for high earners in India is **Prof-specialty**. The tests assert these numbers, so a change in the data or the logic fails the build instead of quietly changing an answer.

## Interview question

**Why is the percentage of high earners among the fewest-hours workers computed over people at exactly the minimum, not over "low hours" people?**

Because a threshold turns a continuous column into a group with a boundary, and every boundary choice is a claim. Taking everyone below some cutoff would mix people working 1 hour with people working 20 and call it one group; taking exactly the minimum is a well-defined set (17 people here) that the question literally asks about. The honest caveat is that 17 people is a tiny sample, which is why the number is reported with its denominator in mind rather than as a law.
