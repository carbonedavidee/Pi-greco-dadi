import numpy as np

def leggi_file(file_name):
    with open(file_name , "r") as file_in:
        riga = file_in.readline()
        return riga.split(sep=",")



def calcola_sequenza_simulata():
    teste = 0
    lanci = 0
    while lanci != 2*teste - 1:
        p_h = 5015 / (5015 + 4971)
        r = np.random.random()
        if r < p_h:
            teste += 1
        lanci += 1
    return teste / lanci


def main():
    data = leggi_file("data.txt")
    s = 0
    N = len(data)
    n = 300_000_0
    for i in range(n):
        if i % 10_000 == 0:
            print(f"Checkpoint i: {i}")
        s += calcola_sequenza_simulata()
    pi = 4 * (s / n )
    print(pi) # 3.1458704075156083




main()