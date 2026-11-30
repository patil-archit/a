import numpy as np
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

k = 5
iris = load_iris()
X = iris.data
Y = iris.target

X_train, X_test, y_train, y_test = train_test_split(
  X, Y, test_size = 0.2, random_state = 1
)

classes = np.unique(y_train)

y_pred = []

for x in X_test:
    distances = []
    for i in range(len(X_train)):
        distance = np.sqrt(np.sum((x-X_train[i])**2))
        distances.append((distance, y_train[i]))
    distances.sort()
    k_nearest = distances[:k]
    predictions = np.zeros(len(classes))
    for distance, predict in k_nearest:
        predictions[predict]+=1
    y_pred.append(np.argmax(predictions))
y_pred = np.array(y_pred)
print("Predicted values: \n", y_pred)
print("Accuracy: ", accuracy_score(y_test, y_pred))
print("Classification report: \n", classification_report(y_test, y_pred))
print("Confusion Matrix: \n", confusion_matrix(y_test, y_pred))