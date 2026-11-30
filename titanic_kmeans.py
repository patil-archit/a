import numpy as np
import pandas as pd

from titanic_utils import load_titanic_data, prepare_features

X, y = load_titanic_data()
values, _ = prepare_features(X, X.iloc[0:0])

number_of_clusters = 2
random = np.random.default_rng(42)
centroids = values[random.choice(len(values), number_of_clusters, replace=False)]

for _ in range(100):
    distances = np.linalg.norm(values[:, None, :] - centroids[None, :, :], axis=2)
    clusters = np.argmin(distances, axis=1)
    updated_centroids = centroids.copy()
    for cluster in range(number_of_clusters):
        members = values[clusters == cluster]
        if len(members) > 0:
            updated_centroids[cluster] = members.mean(axis=0)
    if np.allclose(centroids, updated_centroids):
        break
    centroids = updated_centroids

summary = (
    pd.DataFrame({"cluster": clusters, "survived": y.to_numpy()})
    .groupby("cluster")["survived"]
    .agg(passengers="count", survival_rate="mean")
)
summary["survival_rate"] *= 100
print("K-means passenger clusters (survival rate is descriptive, not a prediction):")
print(summary.round(2))
