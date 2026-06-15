# ==============================
# AI Coursework – Air Quality & Health Impact
# BIT Undergraduate – Machine Learning Application
# Algorithms Used:
# Linear Regression, Logistic Regression, KNN,
# Decision Tree, Random Forest, Naive Bayes, K-Means
# ==============================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, classification_report, mean_squared_error, r2_score

# Algorithms
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.naive_bayes import GaussianNB
from sklearn.cluster import KMeans

# ==============================
# 1. Load Dataset
# ==============================

data = pd.read_csv("air_quality_health.csv")

print("\nDataset Shape:", data.shape)
print("\nColumns:\n", data.columns)

# ==============================
# 2. Feature Selection
# ==============================

features = [
    "AQI", "PM10", "PM2_5", "NO2", "SO2", "O3",
    "Temperature", "Humidity", "WindSpeed",
    "RespiratoryCases", "CardiovascularCases"
]

X = data[features]

# Targets
y_regression = data["HospitalAdmissions"]      # For Regression
y_classification = data["HealthImpactClass"]   # For Classification

# ==============================
# 3. Train-Test Split
# ==============================

X_train, X_test, y_train_reg, y_test_reg = train_test_split(
    X, y_regression, test_size=0.2, random_state=42
)

_, _, y_train_cls, y_test_cls = train_test_split(
    X, y_classification, test_size=0.2, random_state=42
)

# ==============================
# 4. Feature Scaling
# ==============================

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# ==============================
# 5. REGRESSION – Linear Regression
# ==============================

print("\n====== Linear Regression (Predict Hospital Admissions) ======")

lin_reg = LinearRegression()
lin_reg.fit(X_train_scaled, y_train_reg)

y_pred_reg = lin_reg.predict(X_test_scaled)

mse = mean_squared_error(y_test_reg, y_pred_reg)
r2 = r2_score(y_test_reg, y_pred_reg)

print("Mean Squared Error:", mse)
print("R² Score:", r2)

# Plot: Actual vs Predicted
plt.figure(figsize=(6, 4))
plt.scatter(y_test_reg, y_pred_reg)
plt.xlabel("Actual Hospital Admissions")
plt.ylabel("Predicted Hospital Admissions")
plt.title("Linear Regression: Actual vs Predicted")
plt.show()

# ==============================
# 6. CLASSIFICATION MODELS
# ==============================

results = {}

# ---- Logistic Regression ----
log_reg = LogisticRegression(max_iter=1000)
log_reg.fit(X_train_scaled, y_train_cls)
y_pred = log_reg.predict(X_test_scaled)
results["Logistic Regression"] = accuracy_score(y_test_cls, y_pred)

# ---- KNN ----
knn = KNeighborsClassifier(n_neighbors=5)
knn.fit(X_train_scaled, y_train_cls)
y_pred = knn.predict(X_test_scaled)
results["KNN"] = accuracy_score(y_test_cls, y_pred)

# ---- Decision Tree ----
dt = DecisionTreeClassifier(random_state=42)
dt.fit(X_train, y_train_cls)
y_pred = dt.predict(X_test)
results["Decision Tree"] = accuracy_score(y_test_cls, y_pred)

# ---- Random Forest ----
rf = RandomForestClassifier(n_estimators=100, random_state=42)
rf.fit(X_train, y_train_cls)
y_pred = rf.predict(X_test)
results["Random Forest"] = accuracy_score(y_test_cls, y_pred)

# ---- Naive Bayes ----
nb = GaussianNB()
nb.fit(X_train_scaled, y_train_cls)
y_pred = nb.predict(X_test_scaled)
results["Naive Bayes"] = accuracy_score(y_test_cls, y_pred)

# ==============================
# 7. Classification Results
# ==============================

print("\n====== Classification Accuracy (Health Impact Class) ======")

for model, acc in results.items():
    print(f"{model}: {acc:.4f}")

# Best Model Report
best_model_name = max(results, key=results.get)
print("\nBest Model:", best_model_name)

# Detailed Report using Random Forest
print("\nClassification Report (Random Forest):")
print(classification_report(y_test_cls, rf.predict(X_test)))

# ==============================
# 8. UNSUPERVISED LEARNING – K-Means Clustering
# ==============================

print("\n====== K-Means Clustering (Air Quality Patterns) ======")

kmeans = KMeans(n_clusters=3, random_state=42)
clusters = kmeans.fit_predict(X_train_scaled)

# Add cluster labels
data["Cluster"] = kmeans.predict(scaler.transform(X))

print("Cluster distribution:\n", data["Cluster"].value_counts())

# Plot clustering (using AQI vs PM2.5 for visualization)
plt.figure(figsize=(6, 4))
plt.scatter(data["AQI"], data["PM2_5"], c=data["Cluster"])
plt.xlabel("AQI")
plt.ylabel("PM2.5")
plt.title("K-Means Clustering of Air Quality Data")
plt.show()

# ==============================
# 9. Feature Importance (Random Forest)
# ==============================

importances = rf.feature_importances_

plt.figure(figsize=(8, 5))
plt.barh(features, importances)
plt.xlabel("Importance")
plt.title("Feature Importance – Random Forest")
plt.show()

# ==============================
# 10. Prediction for New User Input
# ==============================

print("\n====== Predict Health Impact for New Input ======")

sample_input = np.array([[150, 80, 60, 40, 20, 30, 25, 60, 3, 10, 5]])
sample_scaled = scaler.transform(sample_input)

predicted_class = rf.predict(sample_input)
predicted_admission = lin_reg.predict(sample_scaled)

print("Predicted Health Impact Class:", predicted_class[0])
print("Predicted Hospital Admissions:", int(predicted_admission[0]))

print("\n--- Application Finished Successfully ---")
