#stabiim un pivot si mutam cele mai mici elemente in stanga pivotului si cele mai mari in dreapta; 
#actiunea se repeta pana cand lista e complet sortata
import time
import random
import sys

def quick_sort(lista):
    if len(lista) <= 1:
        return lista
    pivot = lista[len(lista) // 2]
    stanga = [x for x in lista if x < pivot]
    mijloc = [x for x in lista if x == pivot]
    dreapta = [x for x in lista if x > pivot]
    return quick_sort(stanga) + mijloc + quick_sort(dreapta)
#TEST
dimensiuni = [1000, 5000, 10000, 20000, 2000000, 7000000, 10000000] 
for N in dimensiuni:
    print(f"\n")
    print(f" EXPERIMENT QUICK SORT PENTRU N = {N} ")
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
        quick_sort(date_copie) 
        final = time.time()
        print(f"{nume_test:25}: {final - start:.6f} secunde")