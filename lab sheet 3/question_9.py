import numpy as np

class HopfieldNet:
    def __init__(self, size):
        self.size = size
        self.W = np.zeros((size, size))

    def train(self, patterns):
        for p in patterns:
            self.W += np.outer(p, p)
        np.fill_diagonal(self.W, 0)
        self.W /= self.size

    def predict(self, pattern, steps=5):
        curr = np.array(pattern)
        for _ in range(steps):
            for i in range(self.size):
                curr[i] = 1 if np.dot(self.W[i], curr) >= 0 else -1
        return curr

if __name__ == "__main__":
    # Bipolar pattern
    p1 = np.array([1, 1, -1, -1])
    p2 = np.array([-1, -1, 1, 1])
    
    net = HopfieldNet(4)
    net.train([p1, p2])
    
    noisy_p1 = np.array([1, 1, 1, -1]) # One bit flipped
    recovered = net.predict(noisy_p1)
    
    print("Hopfield Net Results:")
    print(f"Original P1: {p1}")
    print(f"Noisy P1:    {noisy_p1}")
    print(f"Recovered:   {recovered}")
