import math
import random

def prob_accept(delta_e, temp):
    """
    delta_e: change in energy (current - next). We want to minimize.
    If next is worse, current < next, so delta_e is negative.
    """
    if temp == 0: return 0
    return math.exp(delta_e / temp)

def demonstrate_sa_effect():
    delta_e = -10 # The "worse" node is 10 units worse
    temperatures = [100, 50, 20, 10, 5, 2, 1, 0.1]
    
    print(f"Demonstrating effect of Temperature on choosing an inferior node (Delta E = {delta_e}):")
    print("-" * 60)
    print(f"{'Temperature':<15} | {'Probability of Acceptance':<25}")
    print("-" * 60)
    
    for t in temperatures:
        p = prob_accept(delta_e, t)
        print(f"{t:<15} | {p:<25.6f}")

    print("-" * 60)
    print("Conclusion: As Temperature (T) decreases, the probability of accepting a worse node also decreases.")

if __name__ == "__main__":
    demonstrate_sa_effect()
