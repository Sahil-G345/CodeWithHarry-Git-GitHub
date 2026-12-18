import numpy as np
import pandas as pd
import os

print(os.getcwd())
print(os.get_blocking())

data = pd.read_csv('sales.csv')
print(data.dtypes)

