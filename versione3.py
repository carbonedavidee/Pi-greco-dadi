import numpy as np

def leggi_file(file_name):
    with open(file_name , "r") as file_in:
        riga = file_in.readline()
        return riga.split(sep=",")


def calcola_sequenza(N , data):
    teste = 0
    lanci = 0
    i = np.random.randint(0 , N)
    while lanci != 2*teste -1:
        if data[i] == "h":
            teste += 1
        if data[i] != "e":
            lanci += 1
        i = np.random.randint(0 , N)
    return teste / lanci




def main():
    data = leggi_file("data.txt")
    s = 0
    N = len(data)
    n = 300_000
    for _ in range(n):
        s += calcola_sequenza(N , data)
    pi = 4 * (s / n )
    print(pi) # 3.148553031004921




main()