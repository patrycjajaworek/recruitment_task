# Virtual Column Function

## Description

This function adds a calculated column to a pandas DataFrame based on mathematical operations between existing columns.

## Function 

```python
def add_virtual_column(df: pd.DataFrame, role: str, new_column: str) -> pd.DataFrame
```

**Parameters:**
- df: Input DataFrame
- role: Mathematical expression (e.g., "col1 + col2")
- new_column: Name for the new column

**Returns:**
- DataFrame with the new column, or empty DataFrame if validation fails

## Supported Operations

- Addition: `+`
- Subtraction: `-`
- Multiplication: `*`

## Validation Rules

Column names must contain only letters (a-z, A-Z) and underscores (_). Any other characters will cause the function to return an empty DataFrame.

The role expression is parsed and validated before execution. If any column referenced in the expression doesn't exist in the DataFrame, or if invalid operators are used, an empty DataFrame is returned.

## Error Handling

The function returns an empty DataFrame in these cases:
- Invalid column name (contains numbers or special characters)
- Column referenced in expression doesn't exist
- Invalid operator used
- Malformed expression
