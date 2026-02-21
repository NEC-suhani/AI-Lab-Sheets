import numpy as np

class KMeans:
    def __init__(self, k=3, max_iters=100):
        self.k = k
        self.max_iters = max_iters

    def fit(self, X):
        # Randomly initialize centroids
        self.centroids = X[np.random.choice(X.shape[0], self.k, replace=False)]
        
        for _ in range(self.max_iters):
            # Assign clusters
            clusters = [[] for _ in range(self.k)]
            for i, x in enumerate(X):
                distances = [np.sqrt(np.sum((x - c)**2)) for c in self.centroids]
                cluster_idx = np.argmin(distances)
                clusters[cluster_idx].append(x)
            
            # Update centroids
            new_centroids = []
            for i in range(self.k):
                if clusters[i]:
                    new_centroids.append(np.mean(clusters[i], axis=0))
                else:
                    new_centroids.append(self.centroids[i])
            
            if np.all(np.array(new_centroids) == self.centroids):
                break
            self.centroids = np.array(new_centroids)

    def predict(self, X):
        distances = [np.sqrt(np.sum((X - c)**2, axis=1)) for c in self.centroids]
        return np.argmin(distances, axis=0)

if __name__ == "__main__":
    X = np.array([[1,1], [1,2], [2,2], [10,10], [10,11], [11,11]])
    
    km = KMeans(k=2)
    km.fit(X)
    
    print("k-Means Centroids:")
    print(km.centroids)
    
    test_pts = np.array([[1.5, 1.5], [10.5, 10.5]])
    preds = km.predict(test_pts)
    print("\nk-Means Predictions:")
    for pt, p in zip(test_pts, preds):
        print(f"Point: {pt}, Cluster: {p}")
