# Exploratory Data Analysis (EDA) Report

## 1. Dataset Overview
The dataset contains student-related variables:
- Hours Studied
- Sleep Hours
- Attendance
- Marks

## 2. Statistical Summary
- Average marks: 58.75
- Study hours range: 1 to 8
- Attendance range: 60% to 95%

## 3. Missing Values
No missing values found in the dataset.

## 4. Correlation Analysis
- Strong positive correlation between:
  - Hours Studied and Marks (0.99)
  - Attendance and Marks (0.99)
- Sleep Hours shows weak correlation with marks (~0.35)

⚠️ Note:
Hours studied and attendance have perfect correlation (1.0), which indicates the dataset is highly linear and may not reflect real-world randomness.

## 5. Visual Insights
- Heatmap confirms strong relationships
- Scatter plot shows linear increase in marks with study hours
- Distribution plots show balanced data spread

## 6. Key Findings
- Study hours is the most influential factor
- Attendance significantly affects performance
- Sleep has moderate impact

## 7. Conclusion
Student performance is mainly driven by study time and attendance. However, the dataset is highly idealized and lacks variability.