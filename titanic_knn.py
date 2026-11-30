import numpy as np
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import train_test_split

from titanic_utils import load_titanic_data, prepare_features

X, y = load_titanic_data()
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
X_train, X_test = prepare_features(X_train, X_test)

k = min(5, len(X_train))
y_pred = []
for passenger in X_test:
    distances = np.linalg.norm(X_train - passenger, axis=1)
    nearest_indices = np.argsort(distances)[:k]
    votes = np.bincount(y_train.to_numpy()[nearest_indices], minlength=2)
    y_pred.append(votes.argmax())
y_pred = np.array(y_pred)

print("Accuracy:", accuracy_score(y_test, y_pred))
print("Classification report:")
print(classification_report(y_test, y_pred, zero_division=0))
print("Confusion matrix:")
print(confusion_matrix(y_test, y_pred))
