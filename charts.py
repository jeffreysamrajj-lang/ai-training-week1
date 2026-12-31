
import pandas as pd
import matplotlib.pyplot as plt
import os


df = pd.read_csv("employees.csv")


os.makedirs("charts", exist_ok=True)


avg_salary = df.groupby("department")["salary"].mean()

plt.figure(figsize=(8, 5))
bars = plt.bar(avg_salary.index, avg_salary.values, color="skyblue")
plt.bar_label(bars, fmt="%.2f")

plt.title("Average Salary per Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")

plt.tight_layout()
plt.savefig("charts/bar_chart.png")
plt.show()



plt.figure(figsize=(8, 5))

plt.hist(df["salary"], bins=5, color="orange", edgecolor="black")

plt.title("Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Number of Employees")

plt.tight_layout()
plt.savefig("charts/histogram.png")
plt.show()



plt.figure(figsize=(8, 5))

for dept in df["department"].unique():
    data = df[df["department"] == dept]
    plt.scatter(data["id"], data["salary"], label=dept)

plt.title("Employee ID vs Salary")
plt.xlabel("Employee ID")
plt.ylabel("Salary")
plt.legend(title="Department")

plt.tight_layout()
plt.savefig("charts/scatter_plot.png")
plt.show()



months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [12, 15, 14, 18, 22, 25]

plt.figure(figsize=(8, 5))

plt.plot(months, sales, marker="o", color="green")

plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")

plt.tight_layout()
plt.savefig("charts/line_chart.png")
plt.show()

print("All four charts created successfully!")