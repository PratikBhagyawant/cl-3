import numpy as np
import random
import matplotlib.pyplot as plt

# ----- Step 1: Define the TSP Problem -----
cities = np.array([
    [2, 3], [5, 7], [1, 8], [6, 2], [8, 9],
    [3, 6], [7, 4], [9, 1], [4, 5], [0, 0]
])

num_cities = len(cities)


# Distance matrix
distance_matrix = np.linalg.norm(
    cities[:, np.newaxis] - cities[np.newaxis, :], axis=2
)

# ----- Step 2: Initialize Parameters -----
num_ants = 10
alpha = 1  # pheromone importance
beta = 5   # distance importance
evaporation_rate = 0.5
pheromone_deposit = 100
pheromone_init = 1
max_iter = 100

pheromone_matrix = np.ones((num_cities, num_cities)) * pheromone_init

best_length = float('inf')
best_path = []

# ----- Step 3–7: Main ACO Loop -----
for iteration in range(max_iter):
    all_paths = []
    all_lengths = []

    for ant in range(num_ants):
        visited = [random.randint(0, num_cities - 1)]
        unvisited = list(set(range(num_cities)) - set(visited))

        while unvisited:
            current = visited[-1]
            probabilities = []

            for city in unvisited:
                pheromone = pheromone_matrix[current][city] ** alpha
                visibility = (1 / distance_matrix[current][city]) ** beta
                probabilities.append(pheromone * visibility)

            probabilities = np.array(probabilities)
            probabilities = probabilities / probabilities.sum()

            next_city = random.choices(unvisited, weights=probabilities)[0]
            visited.append(next_city)
            unvisited.remove(next_city)

        # return to start
        visited.append(visited[0])

        # calculate path length
        length = 0
        for i in range(num_cities):
            length += distance_matrix[visited[i]][visited[i + 1]]

        all_paths.append(visited)
        all_lengths.append(length)

        # update best
        if length < best_length:
            best_length = length
            best_path = visited

    # ----- Step 4–6: Update Pheromones -----
    pheromone_matrix *= (1 - evaporation_rate)

    for path, length in zip(all_paths, all_lengths):
        for i in range(num_cities):
            a, b = path[i], path[i + 1]
            pheromone_matrix[a][b] += pheromone_deposit / length
            pheromone_matrix[b][a] += pheromone_deposit / length

    print(f"Iteration {iteration + 1}: Best Length = {best_length:.2f}")

# ----- Step 8: Show Results -----
print("\nBest path:", best_path)
print("Shortest path length:", round(best_length, 2))

# Visualization
x = [cities[i][0] for i in best_path]
y = [cities[i][1] for i in best_path]

plt.figure(figsize=(8, 5))
plt.plot(x, y, marker='o')

for i in range(len(best_path)):
    city = best_path[i]
    plt.text(cities[city][0], cities[city][1], str(city), fontsize=12)

plt.title("Best Path Found Using ACO")
plt.xlabel("X")
plt.ylabel("Y")
plt.grid(True)
plt.show()