import numpy as np
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score, confusion_matrix

iris = load_iris()
X = iris.data
Y = iris.target
X_train, X_test, y_train, y_test = train_test_split(
  X, Y, test_size = 0.2, random_state = 1
)
classes = np.unique(y_train)

means = np.array([X_train[y_train == c].mean(axis = 0) for c in classes])
vars = np.array([X_train[y_train == c].var(axis = 0) for c in classes])
prior = np.array([np.mean(y_train == c) for c in classes])

y_pred = []

for x in X_test:
    posterior = []
    for i in range(len(classes)):
        pdf = np.exp(-(x - means[i])**2/ (2* vars[i]))
        pdf = pdf/np.sqrt(2*np.pi*vars[i])
        probability = np.log(prior[i])+np.sum(np.log(pdf))
        posterior.append(probability)
    y_pred.append(classes[np.argmax(posterior)])
y_pred = np.array(y_pred)
print("Output:", classes[y_pred])
print("Accuracy:", accuracy_score(y_test, y_pred))
print("Classification matrix: \n", classification_report(y_test, y_pred))
print("Confusion Matric: \n", confusion_matrix(y_test, y_pred))