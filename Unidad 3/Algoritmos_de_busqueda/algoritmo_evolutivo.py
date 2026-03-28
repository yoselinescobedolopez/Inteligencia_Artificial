import random

# Materias y dificultad más alto es más difícil
subjects = {
    "mate": 5,
    "fisica": 4,
    "historia": 2,
    "ingles": 3
}

total_hours = 10  

# Crea un horario
def create_individual():
    return {s: random.randint(0, total_hours) for s in subjects}


def fitness(ind):
    total = sum(ind.values())
    
    if total > total_hours:
        return -100
    
    score = sum(ind[s] * subjects[s] for s in subjects)
    return score

def mutate(ind):
    new = ind.copy()
    s = random.choice(list(subjects.keys()))
    new[s] = max(0, new[s] + random.randint(-2, 2))
    return new

population = [create_individual() for _ in range(20)]

# Evolución
for gen in range(50):
    population.sort(key=fitness, reverse=True)
    best = population[:5]
    
    new_pop = best[:]
    for ind in best:
        new_pop.append(mutate(ind))
    
    population = new_pop

# Mejor horario para estudiar
best = max(population, key=fitness)
print("Mejor horario:")
for s in best:
    print(s, ":", best[s], "horas")