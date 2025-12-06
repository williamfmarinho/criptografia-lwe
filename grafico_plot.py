import matplotlib.pyplot as plt
import numpy as np

# Vetores base
v1 = np.array([5, 1])
v2 = np.array([2, 4])

# Combinações escolhidas (k1, k2)
combinacoes = [
    (1, 0),
    (0, 1),
    (1, 1),
    (1, -1),
    (-1, 1),
    (2, -1)
]

# Calcular pontos e distâncias
pontos = []
distancias = []

for k1, k2 in combinacoes:
    p = k1 * v1 + k2 * v2
    d = np.linalg.norm(p)
    pontos.append(p)
    distancias.append(d)

# Plotagem
plt.figure(figsize=(8, 8))
plt.axhline(0, color='black', linewidth=0.5)
plt.axvline(0, color='black', linewidth=0.5)

# Plotar vetores base
plt.quiver(0, 0, v1[0], v1[1], angles='xy', scale_units='xy', scale=1, color='blue', label='v1 = (5,1)')
plt.quiver(0, 0, v2[0], v2[1], angles='xy', scale_units='xy', scale=1, color='green', label='v2 = (2,4)')

# Plotar pontos
for i, p in enumerate(pontos):
    x, y = p
    d = distancias[i]
    plt.scatter(x, y, color='red')
    plt.text(x + 0.2, y + 0.2, f"{p}  |d|={d:.2f}", fontsize=9)

plt.title("Exemplo de Pontos em um Lattice e Suas Distâncias")
plt.xlabel("Eixo X")
plt.ylabel("Eixo Y")
plt.grid(True)
plt.legend()
plt.axis('equal')

plt.show()
