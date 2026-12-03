import pandas as pd

def valid_emails(users: pd.DataFrame) -> pd.DataFrame:
    mask = users['mail'].str.fullmatch(r'[A-Za-z][A-Za-z0-9._-]*@leetcode\.com')
    return users[mask]