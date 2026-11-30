#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Nov  7 13:08:07 2023

@author: ryan
"""
import os
import matplotlib.pyplot as plt
import numpy as np

def load_radiance(input_dir,output_folder,sorted_names,assigned_sites,plot_bool=True):
    GER_dictionary = {}
    memory_loc=0
    for input_test in sorted_names:
        arr = []

        input_test = input_dir + input_test
        with open(input_test, 'rb') as f:
            for line in f:
                arr.append(line.split())
        
        #Split the meta data out of the file header
        if 'GER' in input_dir:
            start         = 14
            header_arr    = arr[:start]
            time          = header_arr[3][2].decode()
            date          = header_arr[3][1].decode()
    
            name          = header_arr[1][1].decode()
            memory_loc    = header_arr[8][2]
            type_rad      = header_arr[12][2].decode()
            scan_number   = memory_loc.decode().split(',')[0]
            
            #Assign wavelength/radiance data per site
            data_arr      = arr[start:]
            wavelengths   = [ float(wavelength_val[0]) for wavelength_val in data_arr]
            radiance      = [ float(wavelength_val[1]) for wavelength_val in data_arr]
            
        if 'SE' in input_dir:
            start         = 33
            header_arr    = arr[:start]
            time          = header_arr[26][2]
            date          = header_arr[12][1]
            lat           = header_arr[23][1]
            lon           = header_arr[24][1]

            name          = str(header_arr[2][2].decode()).split('\\')[-1]
            memory_loc    = int(input_test.split('.sed')[0][-3:])
            type_rad      = header_arr[32][3]
            scan_number   = memory_loc +1 
            
            #Assign wavelength/radiance data per site
            data_arr      = arr[start:]
            wavelengths   = [ float(wavelength_val[0]) for wavelength_val in data_arr]
            radiance      = [ float(wavelength_val[2]) for wavelength_val in data_arr]
        
        #Identify the site from the scan number
        if input_dir == 'GER/data/Zeekoevlei 10-17-2023/' and float(scan_number) >75:
            continue
        assigned_site = assigned_sites[float(scan_number)]

        GER_dictionary[assigned_site] = [np.array(wavelengths),np.array(radiance),header_arr]
        
        #Plot radiance
        if plot_bool:
            plt.plot(wavelengths,radiance)
            plt.title('#' + str(scan_number) + '  ' + str(type_rad) +'  Name: ' + str(name) + '\n' + str(date) + '  ' + str(time) + '  ' + assigned_site)
            plt.ylabel('Radiance [DN]')
            plt.xlabel('Wavelength [nm]')
            plt.xlim(300,800)

            os.makedirs(output_folder+'radiance/',exist_ok=True)

            plt.savefig(output_folder + 'radiance/' + input_test.split('/')[-1].split('.')[0] +'.png',dpi=300)

            plt.close()
        
    return GER_dictionary

def calculate_Rrs(output_folder,GER_dictionary,sites,n,r_factor=0.028,rho_plaque=0.98,plot_individiual_Rrs=True):
    Lw_dict               = {site: [] for site in sites}
    
    spec_dict             = {site: [] for site in sites}
    Rrs_dictionary        = {site: [] for site in sites}
    median_Rrs_dictionary = {site: [] for site in sites}
    meta_dictionary = {site: [] for site in sites}

    output_Rrs            = []
    site_name             = []
    output_wavelengths    = range(390,801) 
    for site in sites:
        for i in range(0,n):
            Lw_dict[site].append(       np.array(GER_dictionary[f'{site}_{i+1} Water'][1] - r_factor*GER_dictionary[f'{site}_{i+1} Sky'][1]))
            spec_dict[site].append(     np.array(np.pi * np.array(GER_dictionary[f'{site}_{i+1} Spec'][1])/rho_plaque))
            Rrs_dictionary[site].append(
                                        np.divide(
                                            Lw_dict[site][i],
                                            spec_dict[site][i],
                                            out=np.full_like(Lw_dict[site][i], np.nan, dtype=float),
                                            where=spec_dict[site][i] != 0,
                                        )
                                    )
            wavelengths =  GER_dictionary[f'{site}_{i+1} Water'][0]
        
        Lw   = np.median(  Lw_dict[site],axis=0)
        spec = np.median(spec_dict[site],axis=0)
        median_Rrs_dictionary[site] = Lw/spec
        
        # Save median Rrs 
        output_Rrs.append(np.interp(output_wavelengths, wavelengths, median_Rrs_dictionary[site]))
        site_name.append(site)
    
    import pandas as pd
    output_wavelengths_list = [wavelength for wavelength in output_wavelengths]
    output_Rrs              = np.array(output_Rrs)
    output_csv_folder       = f'Rrs_dataset/{site[:3]}/HYP/'
    os.makedirs(output_csv_folder,exist_ok=True)

    pd.DataFrame(output_Rrs).to_csv(output_csv_folder + "Rrs.csv", header=output_wavelengths_list, index=False) 
    pd.DataFrame(site_name).to_csv(f'Rrs_dataset/{site[:3]}/' + "dataset.csv", header=None, index=False) 
    
    return Rrs_dictionary, median_Rrs_dictionary, wavelengths, meta_dictionary