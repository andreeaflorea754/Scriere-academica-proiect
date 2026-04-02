#Se uita la toată lista, cauta cel mai mic numar si dupa ce l-a gasit, il pune direct pe prima poziție
#Apoi cauta urmatorul cel mai mic numar din restul listei si il pune pe a doua poziție si tot asa
import time
import random
import sys

def selection_sort(lista):
    for i in range(len(lista)):
        min_indicex = i
        for j in range(i + 1, len(lista)):
            if lista[j] < lista[min_indicex]:
                min_indicex = j
        lista[i], lista[min_indicex] = lista[min_indicex], lista[i]

#TEST
dimensiuni = [1000, 5000, 10000, 20000] 
for N in dimensiuni:
    print(f"\n")
    print(f" EXPERIMENT ALGORITM SELECTIE PENTRU N = {N} ")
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
        selection_sort(date_copie) 
        final = time.time()
    
        print(f"{nume_test:25}: {final - start:.6f} secunde")
 