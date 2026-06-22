import pandas as pd
import requests

request = requests.get('https://api.frankfurter.app/latest?from=USD&to=EUR,GBP,JPY,ZAR,AUD,CAD,CHF')

request_convert = request.json()

data = {'Currency': request_convert['rates'].keys(), 'Rates': request_convert['rates'].values()}
df = pd.DataFrame(data)
print(df)

max_index = df["Rates"].idxmax() #This is the syntax for accessing the max in a column.
min_index = df["Rates"].idxmin()

row_max = df.loc[max_index] #This is how to access a single row using its index number.
row_min = df.loc[min_index]

print(f'The strongest rates against the USD is {row_max["Currency"]} at {row_max["Rates"]}')
print(f'The weakest rates against the USD is {row_min["Currency"]} at {row_min["Rates"]}')
