import numpy as np
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

def sigmoid(x):
    return 1/(1+np.exp(-x))
iris = load_iris()
X = iris.data[:100]
Y = iris.target[:100]
X_train, X_test, y_train, y_test = train_test_split(
  X, Y, test_size = 0.2, random_state = 42
)
w = np.zeros(X_train.shape[1])
b = 0
alpha = 0.01
iterations = 1000
for i in range(iterations):
    z = np.dot(X_train, w)+b
    y_pred = sigmoid(z)
    nw = np.dot(X_train.T, (y_pred - y_train))/len(X_train)
    nb = np.mean(y_pred -y_train)
    w = w-alpha*nw
    b = b-alpha*nb
z = np.dot(X_test, w)+b
prob = sigmoid(z)
y_pred = (prob >= 0.5).astype(int)
print("predictions:", y_pred)
print("Actual Value:", y_test)
print("Accuracy:", accuracy_score(y_test, y_pred))
print("Confusion Matrix:", confusion_matrix(y_test, y_pred))
print("classification report:", classification_report(y_test, y_pred))
