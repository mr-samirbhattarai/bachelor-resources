# # import math

# # data1 = (2,4)
# # data2 = (3,9)

# # value = ((data2[0] - data1[0]) * (data2[0] - data1[0])) + ((data2[1] - data1[1]) * (data2[1] - data1[1]))

# # knn = math.sqrt(value)

# # print(knn)

from sklearn.datasets import load_wine
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score

# 1. Load the Wine dataset
wine = load_wine()

# print(wine)

X = wine.data
y = wine.target
print("wine data:", X)
print("wine target:", y)
print("wine target names:", wine.target_names)
# 2. Split into train and test sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# print("X_train shape:", X_train.shape)
# print("X_train :", X_train)
print("X_train :", X_train)
print("test :", X_test)
print("X_train :", X_train)

# 3. Build KNN model
knn = KNeighborsClassifier(n_neighbors=50)
knn.fit(X_train, y_train)

# 4. Predict
y_pred = knn.predict(X_test)

# 5. Evaluate
accuracy = accuracy_score(y_test, y_pred)
print("Accuracy:", accuracy)

# 6. Predict on a new wine sample
sample = [X_test[0]]  # just reusing a real point for demo
prediction = knn.predict(sample)
print("Sample to predict:", sample)
print("Sample features:", prediction)
print("Predicted class:", wine.target_names[prediction][0])




from sklearn.neighbors import KNeighborsClassifier

# 1. Hardcoded dataset
X = [
    [1, 1], [2, 1], [1, 2], [2, 2],   # Class 0
    [6, 6], [7, 7], [6, 7], [7, 6]    # Class 1
]

y = [
    0, 0, 0, 0,   # First 4 points are class 0
    1, 1, 1, 1    # Next 4 points are class 1
]

# 2. Create KNN model
knn = KNeighborsClassifier(n_neighbors=3)
knn.fit(X, y)

# 3. Hardcoded sample to classify
sample = [[3, 9]]

# 4. Prediction
prediction = knn.predict(sample)
print("Prediction:", prediction[0])
