import random


def fitness(x):
    return x**2


population = [random.randint(0, 10) for _ in range(6)]

for generation in range(5):
    population = sorted(population, key=fitness, reverse=True)

    print("Generation", generation)
    print("Population:", population)

    parents = population[:2]

    child = (parents[0] + parents[1]) // 2

    mutation = random.randint(-1, 1)
    child += mutation

    population[-1] = child

print("Best Solution:", population[0])
