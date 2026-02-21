import numpy as np

class NumberPerceptron:
    def __init__(self, learning_rate=0.1, epochs=1000):
        self.weights = np.zeros(2) # [bias, value]
        self.lr = learning_rate
        self.epochs = epochs

    def activation(self, x):
        return 1 if x >= 0 else 0 # 1 for Even, 0 for Odd (or vice-versa)

    def train(self, numbers, labels):
        for _ in range(self.epochs):
            for x, y in zip(numbers, labels):
                x_vec = np.array([1, x])
                y_pred = self.activation(np.dot(self.weights, x_vec))
                error = y - y_pred
                self.weights += self.lr * error * x_vec

    def predict(self, x):
        return self.activation(np.dot(self.weights, np.array([1, x])))

if __name__ == "__main__":
    # 1 for Even, 0 for Odd
    numbers = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    labels = np.array([0, 1, 0, 1, 0, 1, 0, 1, 0, 1])
    
    p = NumberPerceptron()
    p.train(numbers, labels)
    
    test_nums = [11, 12, 100, 101]
    print("Odd/Even Perceptron Results (1=Even, 0=Odd):")
    for n in test_nums:
        print(f"Number: {n}, Predicted: {'Even' if p.predict(n) == 1 else 'Odd'}")
