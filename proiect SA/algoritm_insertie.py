#incepe de la al doilea element, il compara cu primul 
#daca primul element e mai mare ca al doilea il muta la dreapta pentru a face loc sa insereze
import time
import random
import sys

def insertion_sort(lista):
    for i in range(1, len(lista)):
        key = lista[i]
        j = i - 1
        while j >= 0 and key < lista[j]:
            lista[j + 1] = lista[j]
            j -= 1
        lista[j + 1] = key
#GENERARE DATE DE TEST
dimensiuni = [1000, 5000, 10000, 20000] 

for N in dimensiuni:
    print(f"\n")
    print(f" EXPERIMENT ALGORITM INSERTIE PENTRU N = {N} ")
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
        insertion_sort(date_copie) 
        final = time.time()
    
        print(f"{nume_test:25}: {final - start:.6f} secunde")
 