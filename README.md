# Demographic Data Analyzer

Answers questions about the 1994 Census database with pandas: race distribution, average age of men, share of bachelor's degrees, income split by education level, minimum weekly hours, and the country with the highest share of high earners.

This is project 1 of the four freeCodeCamp **Data Analysis with Python** certification projects. The notebook holds the solution and the official freeCodeCamp unit tests that grade it.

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
| `2-Demographic-Data-Analyzer.ipynb` | The notebook: solution cells plus the official freeCodeCamp test suite |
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

- The tests in the last cell are the ones freeCodeCamp ships with the project, unmodified.
- The data is the freeCodeCamp boilerplate data set, not personal data.
