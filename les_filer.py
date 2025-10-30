# -*- coding: utf-8 -*-
"""
Created on Wed Oct 29 17:31:17 2025

@author: larsv
"""

from land import Land

def les_befolkning(filnavn):
    land_dict = {}
    with open(filnavn, encoding="utf-8") as fil:
        for linje in fil:
            navn, befolkning = linje.strip().split(";")
            land_dict[navn] = Land(navn, int(befolkning))
    return land_dict

def les_areal(filnavn, land_dict):
    with open(filnavn, encoding="utf-8") as fil:
        for linje in fil:
            navn, areal = linje.strip().split(";")
            if navn in land_dict:
                land_dict[navn].areal = float(areal)
            else:
                print(f"Fant ikke {navn} i befolkningsdata.")
