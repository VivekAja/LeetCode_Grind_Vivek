import pandas as pd

def project_employees_i(project: pd.DataFrame, employee: pd.DataFrame) -> pd.DataFrame:
    merged = project.merge(employee, on="employee_id",how="inner")
    temp = merged.groupby("project_id", as_index=False).agg(total_experience=("experience_years", "sum"),employee_count = ("employee_id", "count")).assign(average_years=lambda x: (x["total_experience"]/x["employee_count"])).round(2)
    return temp[["project_id","average_years"]]