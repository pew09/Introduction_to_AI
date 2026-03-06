import random


def fitness(x):
    return x * 2


population = [random.randint(1, 15) for _ in range(6)]

for generation in range(5):

    population = sorted(population, key=fitness, reverse=True)

    print("Generation", generation)
    print("Population:", population)

    parent1 = population[0]
    parent2 = population[1]

    child = (parent1 + parent2) // 2

    mutation = random.randint(-2, 2)
    child += mutation

    population[-1] = child

print("Best Individual:", population[0])
