import pandas as pd
import re


def add_virtual_column(df: pd.DataFrame, role: str, new_column: str) -> pd.DataFrame:
    # new column name
    if not re.match(r'^[a-zA-Z_]+$', new_column):
        return pd.DataFrame([])
    
    # existing column names
    for col in df.columns:
        if not re.match(r'^[a-zA-Z_]+$', col):
            return pd.DataFrame([])
    
    role = role.strip()
    
    # valid characters only
    if not re.match(r'^[a-zA-Z_\s+\-*]+$', role):
        return pd.DataFrame([])
    
    column_names = re.findall(r'[a-zA-Z_]+', role)
    
    for col in column_names:
        if col not in df.columns:
            return pd.DataFrame([])
    
    result = df.copy()
    
    try:
        operator = None
        if '+' in role:
            operator = '+'
        elif '*' in role:
            operator = '*'
        elif '-' in role:
            operator = '-'
        else:
            return pd.DataFrame([])
        
        parts = role.split(operator)
        if len(parts) != 2:
            return pd.DataFrame([])
        
        col1 = parts[0].strip()
        col2 = parts[1].strip()
        
        if operator == '+':
            result[new_column] = df[col1] + df[col2]
        elif operator == '-':
            result[new_column] = df[col1] - df[col2]
        elif operator == '*':
            result[new_column] = df[col1] * df[col2]
        
        return result
        
    except:
        return pd.DataFrame([])