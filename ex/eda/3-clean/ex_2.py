"""
Work with missing data in a Python notebook
df.merge() demonstration

Based on EDA using basic data functions with Python
https://www.coursera.org/learn/go-beyond-the-numbers-translate-data-into-insight/ungradedLab/E5TwS/annotated-follow-along-guide-work-with-missing-data-in-a-python-notebook
"""
import pandas as pd

data = {
    'planet': ['Mercury', 'Venus', 'Earth', 'Mars', 'Jupiter', 'Saturn', 'Uranus', 'Neptune'],
    'radius_km': [2440, 6052, 6371, 3390, 69911, 58232, 25362, 24622],
    'moons': [0, 0, 1, 2, 80, 83, 27, 14]
}

df1 = pd.DataFrame(data)
print(df1)

data = {
    'planet': ['Mercury', 'Venus', 'Earth', 'Meztli', 'Janssen'],
    'radius_km': [2440, 6052, 6371, 48654, 11959],
    'life?': ['no', 'no', 'yes', 'no', 'yes'],
}

df2 = pd.DataFrame(data)
print(df2)

m_left = df1.merge(df2, how='left', on=['planet', 'radius_km'])
print(m_left)

m_inner = df1.merge(df2, how='inner', on=['planet', 'radius_km'])
print(m_inner)

m_right = df1.merge(df2, how='right', on=['planet', 'radius_km'])
print(m_right)
