import secrets
import matplotlib.pyplot as plt
import numpy as np

def jogar_bolinha():
    # topo da pirâmide
    pino_atual = 1
    pote_atual = 1 

    for linha in range(1, 12):
        opcoes = [0, 1] # 0 = Esquerda, 1 = Direita
        escolha = secrets.choice(opcoes)
        
        if escolha == 0: # Esquerda
            pino_atual = pino_atual + linha
            
        else: # Direita
            pino_atual = pino_atual + linha + 1
            pote_atual += 1

    return f"P{pote_atual}"

# Os 12 potes
potes = {f"P{i}": 0 for i in range(1, 13)}

for _ in range(1_000_000):
    resultado = jogar_bolinha()
    potes[resultado] += 1

# ========    Parte do Grafico    =========

labels = list(potes.keys())
sizes = list(potes.values())
x = np.arange(len(labels))

plt.figure(figsize=(10, 6)) 
plt.bar(x, sizes, tick_label=labels, color='skyblue')
plt.xlabel('Potes P1-P12')
plt.ylabel('Número de Bolinhas')
plt.title('Distribuição Normal (Curva de Gauss)')
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.show()