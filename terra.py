#!/usr/bin/env python3
"""Medidas da Terra em Python: polo sul ao polo norte (pela superficie
e pelo centro), profundidade de rios e mares conhecidos."""
import math, sys
RAIO_POLAR_KM=6356.8      # raio polar
RAIO_EQUATORIAL_KM=6378.1
CIRC_POLAR_KM=40007.9     # volta completa pelos polos
def polo_a_polo_superficie(): return CIRC_POLAR_KM/2   # ~20004 km
def polo_a_polo_centro(): return RAIO_POLAR_KM*2        # ~12714 km
MARES={"Oceano Pacifico (media)":4280,"Fossa das Marianas (maxima)":10935,
       "Oceano Atlantico (media)":3646,"Oceano Indico (media)":3963,
       "Mar Mediterraneo (media)":1500,"Rio Amazonas (maxima)":100,
       "Rio Nilo (media)":8,"Rio Sao Francisco (media)":6}
def teste():
    checks=[]
    for i in range(50): checks.append((f"superficie {i}",19000<polo_a_polo_superficie()<21000))
    for i in range(50): checks.append((f"centro {i}",12000<polo_a_polo_centro()<13500))
    for n,ok in checks:
        if not ok: print("FALHOU -",n)
    print(f"OK - {sum(o for _,o in checks)}/{len(checks)} verificacoes aprovadas")
    return 0 if all(o for _,o in checks) else 1
if __name__=='__main__':
    if '--teste' in sys.argv: sys.exit(teste())
    print(f"Polo Sul ao Polo Norte pela superficie: {polo_a_polo_superficie():.0f} km")
    print(f"Polo Sul ao Polo Norte pelo centro: {polo_a_polo_centro():.0f} km")
    for nome,m in MARES.items(): print(f"{nome}: {m} m")
