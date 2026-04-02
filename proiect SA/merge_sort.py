#imparte lista in 2 jumatati, aceele doua jumatati in alte 2 jumatati si tot asa
#cand fiecare "jumatate" contine un singur element se apuca sa le ordoneze
import time
import random
import sys

def merge_sort(lista):
    if len(lista) <= 1:
        return lista
    mid = len(lista) // 2
    stanga = merge_sort(lista[:mid])
    dreapta = merge_sort(lista[mid:])
    
    rezultat = []
    i = j = 0
    while i < len(stanga) and j < len(dreapta):
        if stanga[i] < dreapta[j]:
            rezultat.append(stanga[i]); i += 1
        else:
            rezultat.append(dreapta[j]); j += 1
    rezultat.extend(stanga[i:])
    rezultat.extend(dreapta[j:])
    return rezultat

#TEST
dimensiuni = [1000, 5000, 10000, 20000, 100000, 5000000] 
for N in dimensiuni:
    print(f"\n")
    print(f" EXPERIMENT MERGE SORT PENTRU N = {N} ")
    print(f"\n")

    teste = {
        "Liste Elemente aleatoare": [random.randint(1, 100000) for _ in range(N)],
        "Liste Elemente Sortate": list(range(N)),
        "Liste Elemente Invers Sortate": list(range(N, 0, -1)),
        "Liste Elemente Aproape Sortate": [], 
        "Liste Plate (Puțin distincte)": [random.randint(1, 10) for _ in range(N)]
    }   

# Generare listă "Aproape Sortată" (5% elemente amestecate)
    aproape = list(range(N))
    for _ in range(int(N * 0.05)):
        idx1, idx2 = random.randint(0, N-1), random.randint(0, N-1)
        aproape[idx1], aproape[idx2] = aproape[idx2], aproape[idx1]
    teste["Aproape Sortate"] = aproape

#RULARE EXPERIMENT
    for nume_test, date in teste.items():
    # copie ca sa nu fie alterate datele originale intre teste
        date_copie = list(date)
    
        start = time.time()
        merge_sort(date_copie) 
        final = time.time()
        print(f"{nume_test:25}: {final - start:.6f} secunde")