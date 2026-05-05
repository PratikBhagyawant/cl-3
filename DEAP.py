# Install first:
# pip install deap


from deap import base, creator, tools, algorithms
import random

# Step 1: Define Fitness and Individual
creator.create("FitnessMax", base.Fitness, weights=(1.0,))
creator.create("Individual", list, fitness=creator.FitnessMax)

# Step 2: Toolbox setup
toolbox = base.Toolbox()
toolbox.register("attr_bool", random.randint, 0, 1)
toolbox.register("individual", tools.initRepeat, creator.Individual, toolbox.attr_bool, n=20)
toolbox.register("population", tools.initRepeat, list, toolbox.individual)

# Step 3: Fitness function (maximize number of 1s)
def evalOneMax(individual):
    return (sum(individual),)  # must be tuple

# Step 4: Register operations
toolbox.register("evaluate", evalOneMax)
toolbox.register("mate", tools.cxTwoPoint)
toolbox.register("mutate", tools.mutFlipBit, indpb=0.1)
toolbox.register("select", tools.selTournament, tournsize=3)

# Step 5: Run the algorithm
def main():
    pop = toolbox.population(n=100)

    # Statistics
    stats = tools.Statistics(lambda ind: ind.fitness.values)
    stats.register("avg", lambda x: sum(i[0] for i in x) / len(x))
    stats.register("max", lambda x: max(i[0] for i in x))

    # Run GA
    pop, log = algorithms.eaSimple(
        pop,
        toolbox,
        cxpb=0.5,
        mutpb=0.2,
        ngen=10,
        stats=stats,
        verbose=True
    )

    # Best solution
    best = tools.selBest(pop, k=1)[0]
    print("\nBest Individual:", best)
    print("Fitness:", best.fitness.values[0])

    return pop, log

if __name__ == "__main__":
    main()