import pandas as pd
import matplotlib.pyplot as plt
import os


df = pd.read_csv("employees.csv")


if not all(col in df.columns for col in ["id", "salary", "department"]):
    print("Required columns are missing!")
    exit()


os.makedirs("charts", exist_ok=True)


avg = df.groupby("department")["salary"].mean()

plt.bar(avg.index, avg.values)
plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Salary")
plt.tight_layout()
plt.savefig("charts/average_salary.png")
plt.show()
plt.close()


plt.hist(df["salary"].dropna(), bins=5, edgecolor="black")
plt.title("Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Employees")
plt.tight_layout()
plt.savefig("charts/salary_histogram.png")
plt.show()
plt.close()


for dept in df["department"].dropna().unique():
    data = df[df["department"] == dept]
    plt.scatter(data["id"], data["salary"], label=dept)

plt.title("ID vs Salary")
plt.xlabel("Employee ID")
plt.ylabel("Salary")
plt.legend()
plt.tight_layout()
plt.savefig("charts/id_vs_salary.png")
plt.show()
plt.close()


months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [12, 15, 14, 18, 22, 25]

plt.plot(months, sales, marker="o")
plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.grid()
plt.tight_layout()
plt.savefig("charts/monthly_sales.png")
plt.show()
plt.close()

print("All 4 charts created successfully!")