#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Nov  1 10:20:37 2023

@author: ryan
"""
import os
import matplotlib.pyplot as plt
import numpy as np

site_ymax = {'TW': 0.035,
              'ZK': 0.02,
              'RV': 0.0075,
              'KR': 0.0075, }


def plot_Rrs(output_folder,Rrs_dictionary, median_Rrs_dictionary, wavelengths,sites,n,r_factor=0.028,rho_plaque=0.98,plot_individiual_Rrs=True,sensor=''):    
    for site in sites:
        for i in range(0,n):
            
            if plot_individiual_Rrs:
                Rrs = Rrs_dictionary[site][i]
                plt.plot(wavelengths,Rrs)
                plt.xlim(400,800)
                plt.ylim(bottom=0)
                plt.ylim(top=0.1)

                plt.xlabel('Wavelength [nm]')
                plt.ylabel('Rrs')
                
                plt.title(f'{site} {i+1} {sensor}')
                os.makedirs(output_folder+'Rrs/',exist_ok=True)

                plt.savefig(output_folder + f'Rrs/{site} {i+1} {sensor}' + '.png',dpi=300)
                plt.close()
            

        Rrs = median_Rrs_dictionary[site] #Lw/spec
        plt.plot(wavelengths,Rrs)
        plt.xlim(400,800)
        plt.ylim(bottom=0)
        plt.ylim(top=site_ymax[site[0:2]])

        plt.xlabel('Wavelength $[nm]$')
        plt.ylabel('Median $R_{rs}$ $[sr^{-1}]$')
        
        plt.title(f'{site} {sensor}')

        plt.savefig(output_folder + f'median_{site}_{sensor}' + '.png',dpi=300)
        median_Rrs_output_folder = '/'.join(output_folder.split('/')[:-2]) + '/median_Rrs/' 
        os.makedirs(median_Rrs_output_folder,exist_ok=True)

        plt.savefig(median_Rrs_output_folder + f'median_{site}_{sensor}' + '.png',dpi=600)
        
        median_Rrs_output_folder ='plots/median_Rrs/'
        os.makedirs(median_Rrs_output_folder,exist_ok=True)

        plt.savefig( median_Rrs_output_folder + f'median_{site}_{sensor}' + '.png',dpi=600)

        plt.close()

        
        
        
        