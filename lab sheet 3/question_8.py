import numpy as np

class BAM:
    def __init__(self, size_a, size_b):
        self.W = np.zeros((size_a, size_b))

    def train(self, patterns_a, patterns_b):
        for a, b in zip(patterns_a, patterns_b):
            self.W += np.outer(a, b)

    def activate(self, x):
        # Bipolar threshold activation
        return np.where(x >= 0, 1, -1)

    def recall_b(self, a):
        return self.activate(np.dot(a, self.W))

    def recall_a(self, b):
        return self.activate(np.dot(b, self.W.T))

if __name__ == "__main__":
    # Representing ID and Phone as bipolar vectors (-1 and 1)
    # Simple 4-bit representation for demo
    id1 = np.array([1, -1, 1, -1])
    phone1 = np.array([1, 1, -1, -1])
    
    id2 = np.array([-1, 1, -1, 1])
    phone2 = np.array([-1, -1, 1, 1])
    
    bam = BAM(4, 4)
    bam.train([id1, id2], [phone1, phone2])
    
    print("BAM Recall:")
    print("Input ID1 -> Phone:", bam.recall_b(id1))
    print("Input ID2 -> Phone:", bam.recall_b(id2))
    print("Input Phone1 -> ID:", bam.recall_a(phone1))
