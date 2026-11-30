#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Nov  1 10:12:14 2023

@author: ryan
"""
import numpy as np

measurement_selector = {0: 'Water',
                        1: 'Sky',
                        2: 'Spec',}

site_selector = {0: 'A',
                 1: 'B',
                 2: 'C',
                 3: 'D',
                 4: 'E',
                 5: 'E',}

def Merge(dict1, dict2):
    res = {**dict1, **dict2}
    return res

assigned_sites = { 
                'Theewaterskloof 10-29-23': {1 : 'Erroneous Data',
                                                2 : 'TW2C_1 Water',
                                                3 : 'TW2C_2 Water',
                                                4 : 'TW2C_3 Water',
                                                5 : 'TW2C_4 Water',
                                                6 : 'TW2C_5 Water',
                                                7 : 'TW2C_1 Sky',
                                                8 : 'TW2C_2 Sky',
                                                9 : 'TW2C_3 Sky',
                                                10: 'TW2C_4 Sky',
                                                11: 'TW2C_5 Sky',
                                                12: 'TW2C_1 Spec',
                                                13: 'TW2C_2 Spec',
                                                14: 'TW2C_3 Spec',
                                                15: 'TW2C_4 Spec',
                                                16: 'TW2C_5 Spec',  
                                                17: 'TW2D_1 Water',
                                                18: 'TW2D_2 Water',
                                                19: 'TW2D_3 Water',
                                                20: 'TW2D_4 Water',
                                                21: 'TW2D_5 Water',
                                                22: 'TW2D_1 Sky',
                                                23: 'TW2D_2 Sky',
                                                24: 'TW2D_3 Sky',
                                                25: 'TW2D_4 Sky',
                                                26: 'TW2D_5 Sky',
                                                27: 'TW2D_1 Spec',
                                                28: 'TW2D_2 Spec',
                                                29: 'TW2D_3 Spec',
                                                30: 'TW2D_4 Spec',
                                                31: 'TW2D_5 Spec',  
                                                                  },
                  'Zeekoevlei 10-17-2023':    {i+1: f'ZK1{site_selector[int(np.floor((i/15)))]}_{(i)%5+1} {measurement_selector[int(np.floor((i%15)/5))]}' for i in range(75)},

                  'Zeekoevlei 10-26-2023':    {i+1: f'ZK3{site_selector[int(np.floor((i/15)))]}_{(i)%5+1} {measurement_selector[int(np.floor((i%15)/5))]}' for i in range(75)},

                  'Zeekoevlei 10-23-2023':    {i+1: f'ZK2{site_selector[int(np.floor((i/15)))]}_{(i)%5+1} {measurement_selector[int(np.floor((i%15)/5))]}' for i in range(75)},

                  'Rietvlei 11-05-2023':      {i+1: f'RV2{site_selector[int(np.floor((i/15)))]}_{(i)%5+1} {measurement_selector[int(np.floor((i%15)/5))]}' for i in range(76)},

                  'KleinRiverLagoon 11-08-2023':      {i+1: f'KR1{site_selector[int(np.floor((i/15)))]}_{(i)%5+1} {measurement_selector[int(np.floor((i%15)/5))]}' for i in range(75)},

                  'Rietvlei 11-09-2023':      {i+76: f'RV3{site_selector[int(np.floor((i/15)))]}_{(i)%5+1} {measurement_selector[int(np.floor((i%15)/5))]}' for i in range(46)},

                  }


def remove_bad_data(assigned_sites,site_name,index,offset=0):
    assigned_sites_copy = dict(assigned_sites)
    max_len             = len(assigned_sites[site_name])
    print(index+1,offset+max_len)
    for i in reversed(range(index+1,offset+max_len)):
        print(i,"Assigning",assigned_sites[site_name][i-1], "to",assigned_sites_copy[site_name][i])
        assigned_sites_copy[site_name][i] = assigned_sites[site_name][i-1]
    assigned_sites[site_name][index] = 'Erroneous Data'
    
remove_bad_data(assigned_sites,site_name='Rietvlei 11-05-2023',index=51) 
remove_bad_data(assigned_sites,site_name='Rietvlei 11-09-2023',index=116,offset = 76) 
