❤️ Heart Disease Prediction System (KNN | Machine Learning)
📌 Overview

This project is a Heart Disease Prediction System built using Machine Learning to predict whether a person is at risk of heart disease based on personal and clinical health parameters.
The application demonstrates an end-to-end ML workflow, from data preprocessing and model training to deployment using Streamlit.

The goal of this project is to highlight how data-driven approaches can support early risk assessment in healthcare.

🧠 Model & Approach
Algorithm: K-Nearest Neighbors (KNN)
Problem Type: Binary Classification
0 → No Heart Disease
1 → Heart Disease
Accuracy Achieved: ~ 86%

Why KNN?
KNN was chosen because:
It is simple and intuitive
Works well for medical classification tasks
Makes predictions based on similarity with known patient data

📊 Dataset & Features
The dataset contains real-world inspired clinical and demographic attributes, including:
Age
Sex
Chest Pain Type
Resting Blood Pressure
Cholesterol
Fasting Blood Sugar
Resting ECG
Maximum Heart Rate
Exercise-Induced Angina
Oldpeak (ST Depression)
ST Slope

Data Preprocessing
Categorical variables encoded using One-Hot Encoding
Numerical features standardized using StandardScaler
Feature alignment ensured during prediction to avoid mismatch

🖥️ Web Application (Streamlit)
The trained KNN model is integrated into a Streamlit web application that allows users to:
Enter health details using sliders and dropdowns
Get instant prediction results
Clearly understand risk status (High / Low)

Key UI Highlights
Clean and professional interface
Real-time predictions
User-friendly layout suitable for non-technical users

🧪 Sample Predictions
🔴 High Risk Profile
Age: 65
Cholesterol: 320
Max Heart Rate: 95
Exercise-Induced Angina: Yes
Oldpeak: 3.5
Prediction: High Risk of Heart Disease

🟢 Low Risk Profile
Age: 30
Cholesterol: 180
Max Heart Rate: 175
Exercise-Induced Angina: No
Oldpeak: 0.2
Prediction: Low Risk of Heart Disease

📈 Future Enhancements
Add probability-based predictions
Compare performance with other ML models (Logistic Regression, SVM)
Integrate model explainability tools (SHAP / LIME)
Improve UI with charts and risk indicators

🎯 Conclusion
This project demonstrates the practical application of machine learning in healthcare, focusing on early disease risk prediction. With an accuracy of approximately 86%, the system delivers reliable results while maintaining simplicity and usability.
“Early prediction enables timely prevention — data-driven insights can help save lives.”
