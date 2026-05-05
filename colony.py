import numpy as np
import random
import matplotlib.pyplot as plt


# --- Step 1: Define the optimization function (Rastrigin function) ---
def rastrigin(x):
    A = 10
    return A * len(x) + sum((xi**2 - A * np.cos(2 * np.pi * xi)) for xi in x)

# --- Parameters ---
population_size = 20
num_generations = 50
clone_factor = 5
mutation_rate = 0.1
dimension = 2
bound = (-5.12, 5.12)

# --- Step 2: Initialize population ---
def generate_population(size, dim, bound):
    return [np.random.uniform(bound[0], bound[1], dim) for _ in range(size)]

# --- Step 3: Evaluate affinity (higher is better) ---
def evaluate_affinity(pop):
    return [1 / (1 + rastrigin(ind)) for ind in pop]

# --- Step 4: Select top individuals ---
def select_top(pop, affinity, num):
    indices = np.argsort(affinity)[-num:]
    return [pop[i] for i in indices]

# --- Step 5 & 6: Clone and Mutate ---
def clone_and_mutate(selected, clone_factor, mutation_rate, bound):
    clones = []
    for ind in selected:
        for _ in range(clone_factor):
            clone = ind + mutation_rate * np.random.uniform(-1, 1, len(ind))
            clone = np.clip(clone, bound[0], bound[1])  # keep in range
            clones.append(clone)
    return clones

# --- Step 7: Select survivors ---
def select_survivors(pop, clones, num):
    combined = pop + clones
    affinities = evaluate_affinity(combined)
    indices = np.argsort(affinities)[-num:]
    return [combined[i] for i in indices], max(affinities)

# --- Main Execution ---
def main():
    population = generate_population(population_size, dimension, bound)
    best_affinities = []

    for generation in range(num_generations):
        affinity = evaluate_affinity(population)

        selected = select_top(population, affinity, population_size // 2)
        clones = clone_and_mutate(selected, clone_factor, mutation_rate, bound)
        population, best = select_survivors(population, clones, population_size)

        best_affinities.append(best)
        print(f"Generation {generation + 1}: Best Affinity = {best:.4f}")

    # --- Plotting ---
    plt.plot(best_affinities)
    plt.title("Clonal Selection Algorithm - Best Affinity Over Generations")
    plt.xlabel("Generation")
    plt.ylabel("Best Affinity (1 / (1 + f(x)))")
    plt.grid()
    plt.show()

if __name__ == "__main__":
    main()