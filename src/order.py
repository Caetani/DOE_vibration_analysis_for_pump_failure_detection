import pandas as pd
import random



if __name__ == '__main__':
    sessions = ['Sessão ' + str(i) for i in range(1, 5+1)]
    machines = ['Máquina ' + str(i) for i in range(1, 6, 1)]
    ensaios = ['Grupo de ensaios ' + str(i) for i in range(1, 6, 1)]

    orders = []
    for i, session in enumerate(sessions):
        random.shuffle(machines)
        print(machines)
        orders.append(machines.copy())

    df_orders = pd.DataFrame(data=orders, columns=ensaios)
    df_orders['Sessão'] = sessions
    print(df_orders)
    df_orders.to_excel('orders.xlsx', index=False)