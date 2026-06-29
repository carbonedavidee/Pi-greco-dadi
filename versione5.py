import os
from concurrent.futures import ProcessPoolExecutor, as_completed

import numpy as np


N_SIMULAZIONI = 10_000_000


def leggi_file(file_name):
    with open(file_name, "r") as file_in:
        riga = file_in.readline()
        return riga.split(sep=",")


def stima_probabilita_testa(data):
    teste = data.count("h")
    croci = data.count("t")
    return teste / (teste + croci)


def calcola_sequenza_simulata(p_h, rng):
    teste = 0
    lanci = 0

    while lanci != 2 * teste - 1:
        if rng.random() < p_h:
            teste += 1
        lanci += 1

    return teste / lanci


def somma_parziale(args):
    n, p_h, seed = args
    rng = np.random.default_rng(seed)
    somma = 0.0

    for _ in range(n):
        somma += calcola_sequenza_simulata(p_h, rng)

    return n, somma


def dividi_lavoro(n, n_processi):
    base = n // n_processi
    resto = n % n_processi
    return [base + (1 if i < resto else 0) for i in range(n_processi)]


def main():
    data = leggi_file("data.txt")
    p_h = stima_probabilita_testa(data)

    n_processi = os.cpu_count() or 1
    blocchi = dividi_lavoro(N_SIMULAZIONI, n_processi)
    seeds = np.random.SeedSequence().spawn(len(blocchi))
    lavori = [(n, p_h, seed) for n, seed in zip(blocchi, seeds) if n > 0]

    completati = 0
    somma_totale = 0.0

    print(f"Processi: {len(lavori)}")
    print(f"Simulazioni: {N_SIMULAZIONI}")
    print(f"Probabilita testa stimata: {p_h}")

    with ProcessPoolExecutor(max_workers=len(lavori)) as executor:
        futures = [executor.submit(somma_parziale, lavoro) for lavoro in lavori]

        for future in as_completed(futures):
            n, somma = future.result()
            completati += n
            somma_totale += somma

    pi = 4 * (somma_totale / N_SIMULAZIONI)
    print(pi) # 3.146906115028046


if __name__ == "__main__":
    main()
