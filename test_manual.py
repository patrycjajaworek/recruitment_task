import pandas as pd
from solution import add_virtual_column

# multiplication test
print("Test 1: Multiplication")
df = pd.DataFrame({
    'quantity': [10, 3],
    'price': [10, 1]
})
print(df)
result = add_virtual_column(df, "quantity * price", "total")
print(result)
print()

# addition test
print("Test 2: Addition")
df = pd.DataFrame({'a': [1, 2, 3], 'b': [4, 5, 6]})
result = add_virtual_column(df, "a + b", "sum")
print(result)
print()

# subtraction test
print("Test 3: Subtraction")
df = pd.DataFrame({'x': [10, 20, 30], 'y': [5, 8, 12]})
result = add_virtual_column(df, "x - y", "diff")
print(result)
print()

# invalid column name 
print("Test 4: Invalid column name (should return empty)")
df = pd.DataFrame({'a': [1, 2], 'b': [3, 4]})
result = add_virtual_column(df, "a + b", "result3") 
print("Empty:", result.empty)
print()

# valid column name
print("Test 5: Valid column name")
result = add_virtual_column(df, "a + b", "result")  # no numbers - valid
print(result)