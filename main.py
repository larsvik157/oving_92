# -*- coding: utf-8 -*-
"""
Created on Wed Oct 29 17:31:36 2025

@author: larsv
"""

from les_filer import les_befolkning, les_areal
from funksjoner import land_med_flest_innbyggere, finn_hoyest_tetthet

# e) og f)
land_dict = les_befolkning("befolkning_tabell_csv.txt")
les_areal("areal_tabell_csv.txt", land_dict)

# Eksempel på bruk av oppgave d i main.py
land1 = land_dict["Norge"]
land2 = land_dict["Sverige"]

vinner = land_med_flest_innbyggere(land1, land2)
print(f"\nLand med flest innbyggere: {vinner.navn}")

# g) Utskrift
for land in land_dict.values():
    if land.befolkning is not None and land.areal is not None:
        print(f"{land} – Tetthet: {land.befolkningstetthet():.2f}")
    else:
        print(f"{land.navn} mangler areal eller befolkning.")

# h) Høyest befolkningstetthet
tettest = finn_hoyest_tetthet(land_dict)
if tettest:
    print(f"\nLand med høyest befolkningstetthet: {tettest.navn} ({tettest.befolkningstetthet():.2f} per km²)")


