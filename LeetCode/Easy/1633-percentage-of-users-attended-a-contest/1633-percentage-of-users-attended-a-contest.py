import pandas as pd

def users_percentage(users: pd.DataFrame, register: pd.DataFrame) -> pd.DataFrame:
    temp = register.groupby('contest_id', as_index=False).agg(user_count = ('user_id','nunique'))
    temp['percentage'] = (temp['user_count']/len(users)*100).round(2)
    return temp[['contest_id', 'percentage']].sort_values(
        by=['percentage', 'contest_id'],
        ascending=[False, True]
    )

