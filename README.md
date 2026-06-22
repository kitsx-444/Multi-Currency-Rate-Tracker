# Multi-Currency-Rate-Tracker

## What does this program do:
This program uses real live data from the Frankfurter API. From the data the program pairs against the USD, multiple currencies. It also prints out the strongest currency against the dollar and the weakest currency against the dollar at the bottom. 

## Libraries used:
1. requests
2. pandas

## Concepts demonstrated:
1. Adding multiple keys within a URL
2. converting API's into JSONs
3. Creating headers and the data that will be beneath them using dictionaries.
4. Dataframes
5. Accessing max values in a column using .idxmax()
6. Accessing minimum values in a column using .idxmin()
7. Accessing single rows in a row using .loc[index_number]

## Sample Output:
  Currency      Rates
0      AUD    1.42570
1      CAD    1.41520
2      CHF    0.80649
3      EUR    0.87207
4      GBP    0.75567
5      JPY  161.23000
6      ZAR   16.47400
The strongest rates against the USD is JPY at 161.23
The weakest rates against the USD is GBP at 0.75567
