def leggi_file(file_name):
    with open(file_name , "r") as file_in:
        riga = file_in.readline()
        return riga.split(sep=",")
    


def main():
    data = leggi_file("data.txt")
    s = 0
    n_sequenze = 0
    N = len(data)
    teste = 0
    lanci = 0
    for i in range(N):
        if data[i] == "h":
            teste += 1
        if data[i] != "e":
            lanci += 1
        if lanci == 2*teste -1:
            s += teste / lanci
            n_sequenze +=1
            teste = 0
            lanci = 0
    s += teste / lanci
    n_sequenze +=1
    pi = 4 * (s / n_sequenze )
    print(pi) #3.204236985256191
        


main()