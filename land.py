# -*- coding: utf-8 -*-
"""
Created on Wed Oct 29 17:30:32 2025

@author: larsv
"""

class Land:
    def __init__(self, navn, befolkning=None, areal=None):
        self.navn = navn
        self.befolkning = befolkning
        self.areal = areal

    def __str__(self):
        return f"{self.navn}: Befolkning={self.befolkning}, Areal={self.areal}"
    def befolkningstetthet(self):
        if self.befolkning is not None and self.areal not in (None, 0):
            return self.befolkning / self.areal
        return None
