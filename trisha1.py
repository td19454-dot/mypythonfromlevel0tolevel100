import pandas as pd 
import numpy as np
print("hellow")
dict1 = {"name" :  ["harry","rohan","shubhamm"],"marks" : [12,34,56]}
df = pd.DataFrame(dict1)
print(df)
df.to_csv("my.csv")
                
        
    


