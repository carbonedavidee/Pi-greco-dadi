def leggi_file(file_name):
    with open(file_name , "r") as file_in:
        riga = file_in.readline()
        return riga.split(sep=",")


def calcola_sequenza(i , data):
    teste = 0
    lanci = 0
    while lanci != 2*teste -1 and (i < len(data)):
        if data[i] == "h":
            teste += 1
        if data[i] != "e":
            lanci += 1
        i += 1
    return teste / lanci



def main():
    data = leggi_file("data.txt")
    s = 0
    N = len(data)
    for i in range(N):
        s += calcola_sequenza(i , data)
    pi = 4 * (s / N )
    print(pi) # 3.1426396876621077




main()