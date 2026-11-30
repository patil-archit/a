import numpy as np
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import train_test_split

from titanic_utils import load_titanic_data, prepare_features

X, y = load_titanic_data()
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
X_train, X_test = prepare_features(X_train, X_test)

classes = np.unique(y_train)
epsilon = 1e-9
means = np.array(
    [X_train[y_train.to_numpy() == label].mean(axis=0) for label in classes]
)
variances = np.array(
    [X_train[y_train.to_numpy() == label].var(axis=0) + epsilon for label in classes]
)
log_priors = np.array(
    [np.log(np.mean(y_train.to_numpy() == label)) for label in classes]
)

y_pred = []
for passenger in X_test:
    log_probabilities = log_priors - 0.5 * np.sum(
        np.log(2 * np.pi * variances)
        + ((passenger - means) ** 2) / variances,
        axis=1,
    )
    y_pred.append(classes[np.argmax(log_probabilities)])
y_pred = np.array(y_pred)

print("Accuracy:", accuracy_score(y_test, y_pred))
print("Classification report:")
print(classification_report(y_test, y_pred, zero_division=0))
print("Confusion matrix:")
print(confusion_matrix(y_test, y_pred))
