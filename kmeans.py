import numpy as np
from sklearn.datasets import load_iris
import matplotlib.pyplot as plt

iris = load_iris()
X = iris.data

def kmeans(X, k):
    centroids = X[np.random.choice(X.shape[0], k, replace = False)]
    for _ in range(100):
        distances = np.linalg.norm(X[:, None] - centroids, axis = 2)
        labels = np.argmin(distances, axis = 1)
        centroids = np.array([
          X[labels == i].mean(axis = 0) for i in range(k)
        ])
    return centroids, labels
k = 3
centroids, labels = kmeans(X, k)
colors = ['r', 'g', 'b']
for i in range(k):
    plt.scatter(X[labels == i, 0], X[labels == i, 1],
               c = colors[i], label = f'Cluster {i+1}')
plt.scatter(centroids[:, 0], centroids[:, 1], marker = 'x', c = 'black', label = 'Centroids')
plt.title('K-means')
plt.xlabel('Sepal width')
plt.ylabel('Sepal Length')
plt.legend()
plt.show()
    