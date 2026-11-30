import numpy as np
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import train_test_split

from titanic_utils import load_titanic_data, prepare_features

X, y = load_titanic_data()
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
X_train, X_test = prepare_features(X_train, X_test)

def sigmoid(values):
    return 1 / (1 + np.exp(-np.clip(values, -500, 500)))


weights = np.zeros(X_train.shape[1])
bias = 0.0
learning_rate = 0.1
iterations = 2000
y_train_values = y_train.to_numpy()

for _ in range(iterations):
    probabilities = sigmoid(X_train @ weights + bias)
    error = probabilities - y_train_values
    weights -= learning_rate * (X_train.T @ error) / len(X_train)
    bias -= learning_rate * error.mean()

y_pred = (sigmoid(X_test @ weights + bias) >= 0.5).astype(int)

print("Accuracy:", accuracy_score(y_test, y_pred))
print("Classification report:")
print(classification_report(y_test, y_pred, zero_division=0))
print("Confusion matrix:")
print(confusion_matrix(y_test, y_pred))
