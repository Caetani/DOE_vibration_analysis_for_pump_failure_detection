import pandas as pd
import random

def random_latin_square(n):
    base = [[(i + j) % n for j in range(n)] for i in range(n)]
    random.shuffle(base)                       # permuta linhas
    cols = list(range(n))
    random.shuffle(cols)                       # permuta colunas
    base = [[row[c] for c in cols] for row in base]
    symbols = list(range(n))
    random.shuffle(symbols)                    # permuta rótulos (máquinas)
    return [[symbols[v] for v in row] for row in base]

if __name__ == '__main__':
    conditions = [
        'Normal',
        'Desbalanço (6 g.cm)',
        'Desbalanço (27 g.cm)',
        'Desalinhamento',
        'Defeito no rolamento'
    ]
    machines = ['Máquina ' + str(i) for i in range(1, 6)]
    sessions = ['Sessão ' + str(i + 1) for i in range(len(machines))]

    square = random_latin_square(len(machines))
    data = [[machines[v] for v in row] for row in square]

    experimental_matrix = pd.DataFrame(data=data, columns=conditions)
    experimental_matrix.insert(0, 'Sessão', sessions)

    print(experimental_matrix)
    experimental_matrix.to_excel('experimental_matrix.xlsx', index=False)