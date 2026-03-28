import random
import matplotlib.pyplot as plt

# Materias y dificultad
subjects = {
    "mate": 5,
    "fisica": 4,
    "historia": 2,
    "ingles": 3
}

total_hours = 10  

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

best_scores = []


for gen in range(50):
    population.sort(key=fitness, reverse=True)
    best = population[:5]
    
    # Guardar mejor 
    best_scores.append(fitness(best[0]))
    
    new_pop = best[:]
    for ind in best:
        new_pop.append(mutate(ind))
    
    population = new_pop

# Mejor resultado
best = max(population, key=fitness)

print("Mejor horario:")
for s in best:
    print(s, ":", best[s], "horas")

#  Gráfica
plt.plot(best_scores, marker='o')
plt.title("Evolución del fitness")
plt.xlabel("Generación")
plt.ylabel("Fitness")
plt.grid()

plt.show()