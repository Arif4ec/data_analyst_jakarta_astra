import pandas as pd
import matplotlib.pyplot as plt

# ==========================================
# 1. Data simulasi lowongan Astra Daihatsu
# ==========================================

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

# Membuat DataFrame
df = pd.DataFrame(data)


# ==========================================
# 2. Filter Data Analyst di Karawang
# ==========================================

karawang_data_analyst = df[
    (df["Location"] == "Karawang") &
    (df["Position"].str.contains("Data Analyst"))
]

print("=== Data Analyst di Karawang ===")
print(karawang_data_analyst)


# ==========================================
# 3. Menghitung rata-rata estimasi gaji
# ==========================================

average_salary = df["Estimated Salary (IDR/month)"].mean()

print("\n=== Rata-rata Estimasi Gaji ===")
print(f"Rp {average_salary:,.0f}")


# ==========================================
# 4. Membuat grafik estimasi gaji
# ==========================================

plt.figure()

plt.bar(
    df["Position"],
    df["Estimated Salary (IDR/month)"]
)

plt.xticks(rotation=45, ha="right")

plt.title("Estimasi Gaji Data Analyst - Astra Daihatsu")
plt.ylabel("Gaji per Bulan (IDR)")

plt.tight_layout()
plt.show()


# ==========================================
# 5. Menyimpan hasil filter ke CSV
# ==========================================

karawang_data_analyst.to_csv(
    "data_analyst_karawang_astra.csv",
    index=False
)

print("\nFile CSV berhasil disimpan:")
print("data_analyst_karawang_astra.csv")


# ==========================================
# 6. Menampilkan seluruh data
# ==========================================

print("\n=== Seluruh Data ===")
print(df)
