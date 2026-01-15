import pandas as pd

# Data simulasi lowongan Data Analyst Astra Daihatsu
data = {
    "Company": ["Astra Daihatsu Motor"] * 5,
    "Position": [
        "Data Analyst",
        "Junior Data Analyst",
        "Business Data Analyst",
        "Data Reporting Analyst",
        "IT Data Analyst"
    ],
    "Department": [
        "IT & Digital",
        "IT & Digital",
        "Business Intelligence",
        "Finance",
        "Manufacturing IT"
    ],
    "Location": [
        "Jakarta",
        "Jakarta",
        "Karawang",
        "Jakarta",
        "Karawang"
    ],
    "Required Skills": [
        "SQL, Python, Power BI",
        "Excel, SQL",
        "SQL, Power BI, Business Analysis",
        "Excel, Power BI",
        "SQL, Python, Manufacturing Data"
    ],
    "Experience (Years)": [2, 0, 3, 1, 2],
    "Estimated Salary (IDR/month)": [
        12000000,
        8000000,
        15000000,
        10000000,
        13000000
    ]
}

df = pd.DataFrame(data)
jakarta_data_analyst = df[
    (df["Location"] == "Karawang") &
    (df["Position"].str.contains("Data Analyst"))
]

print(jakarta_data_analyst)

average_salary = df["Estimated Salary (IDR/month)"].mean()
print(f"Rata-rata estimasi gaji: Rp {average_salary:,.0f}")

import matplotlib.pyplot as plt

plt.figure()
plt.bar(df["Position"], df["Estimated Salary (IDR/month)"])
plt.xticks(rotation=45, ha="right")
plt.title("Estimasi Gaji Data Analyst - Astra Daihatsu")
plt.ylabel("Gaji per Bulan (IDR)")
plt.tight_layout()
plt.show()

jakarta_data_analyst.to_csv(
    "data_analyst_jakarta_astra.csv",
    index=False
)


print(df)
