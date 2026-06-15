import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.neighbors import KNeighborsRegressor
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.cluster import KMeans
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
from sklearn.preprocessing import StandardScaler

# Load dataset
data = pd.read_csv("/Users/samirbhattarai/Desktop/College/5th Semester/Artifical Intelligence/Tutorial/Coursework/air_quality_health_impact_data.csv")

# Input features
features = [
   "AQI", "PM10", "PM2_5", "NO2", "SO2", "O3",
    "Temperature", "Humidity", "WindSpeed",
    "RespiratoryCases", "CardiovascularCases"
]
X = data[features]
# print("features: ", X)

# Target variable
y_cls = data["HealthImpactClass"]     # target for classification
y_reg = data["HospitalAdmissions"]    # target for regression


# Train-test Split

# train test split for regression
X_train_reg, X_test_reg, y_train_reg, y_test_reg = train_test_split(
    X, y_reg, test_size=0.2, random_state=42
)

# train test split for classification
X_train_cls, X_test_cls, y_train_cls, y_test_cls = train_test_split(
    X, y_cls, test_size=0.2, random_state=42
)

# Feature Scaling (Standarization of features)

# For regression
scaler_reg = StandardScaler()
X_train_scaled_reg = scaler_reg.fit_transform(X_train_reg)
X_test_scaled_reg  = scaler_reg.transform(X_test_reg)

# For classification
scaler_cls = StandardScaler()
X_train_scaled_cls = scaler_cls.fit_transform(X_train_cls)
X_test_scaled_cls  = scaler_cls.transform(X_test_cls)


# Regression Models
# Fit models

# Linear Regression
lr_model = LinearRegression()
lr_model.fit(X_train_scaled_reg, y_train_reg)

# KNN Regressor
knn_reg = KNeighborsRegressor(n_neighbors=5)
knn_reg.fit(X_train_scaled_reg, y_train_reg)

# Random Forest Regressor
rf_reg = RandomForestRegressor(n_estimators=500, max_depth=10, random_state=42)
rf_reg.fit(X_train_reg, y_train_reg)

# Evaluate Regression
def evaluate_regression(y_true, y_pred, model_name):
    print(f"\n{model_name} Performance:")
    print("MAE :", mean_absolute_error(y_true, y_pred))
    print("RMSE:", np.sqrt(mean_squared_error(y_true, y_pred)))
    print("R2  :", r2_score(y_true, y_pred))

y_pred_lr  = lr_model.predict(X_test_scaled_reg)
y_pred_knn = knn_reg.predict(X_test_scaled_reg)
y_pred_rf  = rf_reg.predict(X_test_reg)

evaluate_regression(y_test_reg, y_pred_lr,  "Linear Regression")
evaluate_regression(y_test_reg, y_pred_knn, "KNN Regression")
evaluate_regression(y_test_reg, y_pred_rf,  "Random Forest Regression")

# Classification Models
# Logistic Regression
log_model = LogisticRegression(max_iter=1000)
log_model.fit(X_train_scaled_cls, y_train_cls)

# KNN Classifier
knn_model = KNeighborsClassifier(n_neighbors=5)
knn_model.fit(X_train_scaled_cls, y_train_cls)

# Random Forest Classifier
rf_model = RandomForestClassifier(n_estimators=500, max_depth=10, random_state=42)
rf_model.fit(X_train_cls, y_train_cls)

# predict for evaluation
y_pred_log = log_model.predict(X_test_scaled_cls)
y_pred_knn_cls = knn_model.predict(X_test_scaled_cls)
y_pred_rf_cls = rf_model.predict(X_test_cls)

# Clustering (K-means)
X_aqi = data[["AQI"]]

scaler = StandardScaler()
X_aqi_scaled = scaler.fit_transform(X_aqi)

kmeans = KMeans(n_clusters=3, random_state=42)
data["AQI_Cluster"] = kmeans.fit_predict(X_aqi_scaled)


# Prepare for input

# Use only environmental features
X_env = data[["AQI", "PM10", "PM2_5", "NO2", "SO2", "O3", "Temperature", "Humidity", "WindSpeed"]]

y_resp = data["RespiratoryCases"]
y_card = data["CardiovascularCases"]


rf_resp = RandomForestRegressor(n_estimators=200, max_depth=10, random_state=42)
rf_resp.fit(X_env, y_resp)

rf_card = RandomForestRegressor(n_estimators=200, max_depth=10, random_state=42)
rf_card.fit(X_env, y_card)

print("Enter values for environmental features:")

AQI = float(input("Enter AQI (0-500): "))
PM10 = float(input("Enter PM10 (0-300): "))
PM25 = float(input("Enter PM2.5 (0-200): "))
NO2 = float(input("Enter NO2 (0-200): "))
SO2 = float(input("Enter SO2 (0-200): "))
O3 = float(input("Enter O3 (0-200): "))
Temperature = float(input("Enter Temperature (°C, 0-50): "))
Humidity = float(input("Enter Humidity (% , 0-100): "))
WindSpeed = float(input("Enter Wind Speed (0-20): "))

user_input_env = np.array([[AQI, PM10, PM25, NO2, SO2, O3, Temperature, Humidity, WindSpeed]])

#  Predict Health Features
RespiratoryCases = rf_resp.predict(user_input_env)[0]
CardiovascularCases = rf_card.predict(user_input_env)[0]

# Combine into full input for main models
user_input_full = np.array([[AQI, PM10, PM25, NO2, SO2, O3, Temperature, Humidity, WindSpeed,
                             RespiratoryCases, CardiovascularCases]])

# Scale for scaled models
user_input_scaled_reg = scaler_reg.transform(user_input_full)
user_input_scaled_cls = scaler_cls.transform(user_input_full)

# 3 Predict Hospital Admissions
pred_admission = rf_reg.predict(user_input_scaled_reg)[0]

# Predict Health Impact Class
pred_class = rf_model.predict(user_input_scaled_cls)[0]

# Health class labels
class_labels = {
    0: "Very Low Impact",
    1: "Low Impact",
    2: "Moderate Impact",
    3: "High Impact",
    4: "Very High Impact"
}

# ====== Step 7: Display Results ======
print("\n===== PREDICTION RESULTS =====")
print(f"Predicted Hospital Admissions: {round(pred_admission,2)}")
print(f"Predicted Health Impact Class: {int(pred_class)}")
print(f"Health Impact Interpretation: {class_labels.get(int(pred_class))}")












#-----------------------------------------------END OF CODE---------------------------------#
# =========================
# MODEL ACCURACY SUMMARY
# =========================

print("\n===== MODEL RELIABILITY (FROM TEST DATA) =====")

# Regression reliability (Hospital Admissions)
print("\n--- Regression Models (Hospital Admissions) ---")
print("Linear Regression R2 :", r2_score(y_test_reg, y_pred_lr))
print("KNN Regression R2    :", r2_score(y_test_reg, y_pred_knn))
print("Random Forest R2     :", r2_score(y_test_reg, y_pred_rf))

# Classification reliability (Health Impact Class)
print("\n--- Classification Models (Health Impact Class) ---")
print("Logistic Regression Accuracy :", accuracy_score(y_test_cls, y_pred_log))
print("KNN Classifier Accuracy      :", accuracy_score(y_test_cls, y_pred_knn_cls))
print("Random Forest Accuracy       :", accuracy_score(y_test_cls, y_pred_rf_cls))

print("\n===== PREDICTION CONFIDENCE =====")
print("This prediction is generated using Random Forest models.")
print("Model performance on test data:")
print(f"→ Random Forest Regression R2 Score     : {r2_score(y_test_reg, y_pred_rf):.4f}")
print(f"→ Random Forest Classification Accuracy: {accuracy_score(y_test_cls, y_pred_rf_cls):.4f}")

print("\nDo you know the actual values for this case? (y/n)")
choice = input().lower()

if choice == "y":
    actual_admission = float(input("Enter ACTUAL Hospital Admissions: "))
    actual_class = int(input("Enter ACTUAL Health Impact Class (0–4): "))

    # Regression error
    abs_error = abs(actual_admission - pred_admission)
    sq_error = (actual_admission - pred_admission) ** 2

    # Classification correctness
    correct_class = (actual_class == int(pred_class))

    print("\n===== USER INPUT PREDICTION ACCURACY =====")
    print(f"Absolute Error (Hospital Admissions): {round(abs_error,2)}")
    print(f"Squared Error  (Hospital Admissions): {round(sq_error,2)}")
    print(f"Correct Health Impact Class?        : {correct_class}")

else:
    print("\nActual values not provided — cannot compute true accuracy for this case.")
