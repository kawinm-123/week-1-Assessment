import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
marks = np.array([[78, 85, 90], [88, 92, 84], [55, 60, 68]])
print("Shape:", marks.shape)
print("Student averages:", np.round(marks.mean(axis=1),2))
sub_avg = marks.mean(axis=0)
print("Student averages:", np.round(sub_avg, 2))
print("Weighted:", np.round(np.dot(marks + 5, [0.3, 0.4, 0.3]), 2))
df = pd.read_csv("employees.csv")
df.info()
print(df.describe(), df.loc[0:1, ["name", "salary"]], df.iloc[0:2, 0:2], df[df["department"] == "IT"])
dirty = pd.concat([df, df.iloc[[0]]], ignore_index=True)
dirty.loc[[1, 5], "salary"] = np.nan
clean = dirty.drop_duplicates().copy()
clean["salary"] = clean["salary"].fillna(clean["salary"].median()).astype(int)
summary = df.groupby("department").agg(headcount=('id', "count"), avg_salary=("salary", "mean"), max_salary=("salary", "max")).reset_index()
c = dict(zip(summary["department"], summary["headcount"]))
print(f"Headcount: Sales {c['Sales']} | HR {c['HR']} | IT {c['IT']} | Finance {c['Finance']}")
depts = pd.read_csv("departments.csv")
inner_m = pd.merge(df, depts, on="department", how="inner")
left_m = pd.merge(df, depts, on="department", how="left")
outer_m = pd.merge(df, depts, on="department", how="outer")
print("Outer join: department with no employees listed ->", outer_m[outer_m["id"].isna()]["department"].tolist())
charts = [
    ("bar_chart.png", "Avg Salary", "Department", "Salary", "Finance has the highest average salary.", lambda: plt.bar(summary["department"], summary["avg_salary"], label="Avg")),
    ("histogram.png", "Salary Distribution", "Salary", "count", "Most salaries fall between 45k and 70k.", lambda: plt.hist(df["salary"], bins=4, label="salaries")),
    ("scatter_chart.png", "ID vs Salary", "ID", "Salary", "Salary does not strictly increase with ID.", lambda:plt.scatter(df["id"], df["salary"], label="Employees")),
    ("line_chart.png", "Subject Averages", "Subject", "Marks", "Subject 2 has the highest average score.", lambda: plt.plot(["S1", "S2", "S3"], sub_avg, marker="o", label="Avg"))
]
for file, title, xl, yl, insight, plot_fn in charts:
    plot_fn()
    plt.title(title); plt.xlabel(xl); plt.ylabel(yl); plt.legend()
    plt.savefig(file); plt.close()
    print(f"{file}: {insight}")