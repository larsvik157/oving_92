# -*- coding: utf-8 -*-
"""
Created on Wed Oct 29 17:31:10 2025

@author: larsv
"""

def land_med_flest_innbyggere(land1, land2):
    if land1.befolkning is None:
        return land2
    if land2.befolkning is None:
        return land1
    return land1 if land1.befolkning > land2.befolkning else land2

def finn_hoyest_tetthet(land_dict):
    maks_tetthet = -1
    land_med_maks = None
    for land in land_dict.values():
        tetthet = land.befolkningstetthet()
        if tetthet is not None and tetthet > maks_tetthet:
            maks_tetthet = tetthet
            land_med_maks = land
    return land_med_maks
