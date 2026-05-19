import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# -------------------------------
# 🔹 Create Output Folder
# -------------------------------
output_folder = "outputs"
os.makedirs(output_folder, exist_ok=True)

# -------------------------------
# 🔹 Load Dataset
# -------------------------------
df = pd.read_csv("data.csv")

print("\n📊 Dataset Preview:\n", df.head())

# -------------------------------
# 🔹 Statistical Summary
# -------------------------------
print("\n📈 Statistical Summary:\n", df.describe())

# -------------------------------
# 🔹 Missing Values
# -------------------------------
print("\n❌ Missing Values:\n", df.isnull().sum())

# -------------------------------
# 🔹 Correlation Matrix
# -------------------------------
correlation = df.corr()
print("\n🔗 Correlation Matrix:\n", correlation)

# -------------------------------
# 🔹 Heatmap
# -------------------------------
plt.figure(figsize=(6, 4))
sns.heatmap(correlation, annot=True, cmap='coolwarm')
plt.title("Correlation Heatmap")
plt.savefig(f"{output_folder}/correlation_heatmap.png")
plt.close()

# -------------------------------
# 🔹 Pairplot
# -------------------------------
sns.pairplot(df)
plt.savefig(f"{output_folder}/pairplot.png")
plt.close()

# -------------------------------
# 🔹 Distribution Plots
# -------------------------------
df.hist(figsize=(10, 8))
plt.savefig(f"{output_folder}/distribution.png")
plt.close()

# -------------------------------
# 🔹 Scatter Plot
# -------------------------------
plt.figure()
plt.scatter(df['hours_studied'], df['marks'])
plt.xlabel("Hours Studied")
plt.ylabel("Marks")
plt.title("Study vs Marks")
plt.savefig(f"{output_folder}/study_vs_marks.png")
plt.close()

# -------------------------------
# 🔹 Boxplot
# -------------------------------
plt.figure()
sns.boxplot(data=df)
plt.title("Boxplot")
plt.savefig(f"{output_folder}/boxplot.png")
plt.close()

# -------------------------------
# 🔥 Advanced Visualizations
# -------------------------------

# Regression Plot
plt.figure()
sns.regplot(x='hours_studied', y='marks', data=df)
plt.title("Regression: Study vs Marks")
plt.savefig(f"{output_folder}/regression_plot.png")
plt.close()

# KDE Plot
plt.figure()
sns.kdeplot(df['marks'], fill=True)
plt.title("Marks Density")
plt.savefig(f"{output_folder}/kde_marks.png")
plt.close()

# -------------------------------
# 🔹 Key Insights
# -------------------------------
print("\n🧠 Key Insights:")

insights = []

if correlation['marks']['hours_studied'] > 0.8:
    msg = "✔ Strong relationship between study hours and marks"
    print(msg)
    insights.append(msg)

if correlation['marks']['attendance'] > 0.8:
    msg = "✔ Attendance significantly impacts marks"
    print(msg)
    insights.append(msg)

if correlation['marks']['sleep_hours'] < 0.5:
    msg = "✔ Sleep has moderate/low impact on marks"
    print(msg)
    insights.append(msg)

# -------------------------------
# 🔹 Save Report (FIXED UTF-8)
# -------------------------------
with open(f"{output_folder}/report.txt", "w", encoding="utf-8") as f:
    f.write("EXPLORATORY DATA ANALYSIS REPORT\n\n")

    f.write("1. Dataset Summary:\n")
    f.write(str(df.describe()))
    f.write("\n\n")

    f.write("2. Missing Values:\n")
    f.write(str(df.isnull().sum()))
    f.write("\n\n")

    f.write("3. Correlation Matrix:\n")
    f.write(str(correlation))
    f.write("\n\n")

    f.write("4. Key Insights:\n")
    for i in insights:
        f.write(i + "\n")

# -------------------------------
# ✅ Done
# -------------------------------
print(f"\n✅ All outputs saved inside '{output_folder}' folder!")