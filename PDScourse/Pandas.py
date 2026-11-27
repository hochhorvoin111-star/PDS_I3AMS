"""import pandas as pd
 
ages = pd.Series([21, 22, 20], index=["Sokha", "Dara", "Lina"]) 

print(ages) 
print(ages["Dara"])                
print(ages + 1)                    # by label # vectorized: no loop 
print(ages.mean(), ages.max(), ages.idxmax())"""

import pandas as pd 
data = {
     "name": ["Sokha", "Dara", "Lina"], 
     "age":  [21, 22, 20], 
     "gpa":  [3.8, 3.5, 3.9], 
} 
df = pd.DataFrame(data) 
print(df)