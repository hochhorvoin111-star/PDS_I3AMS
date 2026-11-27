# DataFrame

"""
First Look: head, tail, shape, dtypes
"""

import pandas as pd

df = pd.DataFrame({
    "name": ["Sokha", "Dara", "Srey", "Vannak", "Chantha", "Rith", "Mony"],
    "age": [25, 31, 28, 40, 35, 22, 29],
    "city": ["Phnom Penh", "Siem Reap", "Phnom Penh", "Battambang", "Kampot", "Phnom Penh", "Siem Reap"],
    "salary": [500.5, 720.0, 610.0, 980.0, 850.0, 450.0, 700.0]
})

# head() : first rows
"""
 print(df.head())    # output is first 5 rows (default)

 print(df.head(3))    output is first 3 rows
 """

# tail() : last rows
"""
print(df.tail())     # last 5 rows

print(df.tail(2))    lest 2 rows
"""
# shape : size of the data
"""
print(df.shape)     # output is (7,4) cuz 7 rows 4 colums 

print(df.shape[0])   # output is 7 cuz it has 7 rows
print(df.shape[1])   # output is 4 cuz it has 4columns
"""

# dtypes : data type of each coluumn
"""
print(df.dtypes)
# output is 
name          str
age         int64
city          str
salary    float64
dtype: object
"""