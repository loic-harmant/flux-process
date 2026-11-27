# -*- coding: utf-8 -*-
"""
Created on Tue Jun 10 13:58:38 2025

@author: Loïc Harmant
"""

from openpyxl import load_workbook
import numpy as np

# Define constants
R=8.314 # gas constant
P=101325 # pressure
V=0.005 # volume
A=0.018 # area
T=287 # temperature

# Load workbooks and sheets
wb = load_workbook("Fluxes.xlsx") # Workbook containing the data
"""
Sheetlist                # Names of the workbook's different sheets
    'K_and_C_10_01_25',
    'K_and_C_22_01_25',
    'K_and_C_05_02_25',
    'K_and_C_26_02_25',
    'K_and_C_13_03_25',
    'K_and_C_24_03_25',
    'K_and_C_09_04_25',
    'K_and_C_07_05_25',
    'K_and_C_19_05_25'
"""

wb2 = load_workbook("Calc Fluxes.xlsx")  # Workbook where data is printed
ws2 = wb2['Calc fluxes'] # Sheet of the workbook


# Calculation of the fluxes for each plot

# Initialize data lists
CO2raw=[]
CH4raw=[]
time=[]

# Starting row for flux output
N=2 

for ws in wb :
    print(ws)
    # Starting row for reading data 
    n=4 
    
    while True :
        previous_remark=ws.cell(row=n-1, column=2).value 
        remark=ws.cell(row=n, column=2).value
        second=ws.cell(row=n, column=1).value
        
        # Check if we've reached end of data
        if str(remark)=='None':
            break
        
        if remark==previous_remark:
            
            # Proceed if 'second' is within 60-120 and remarks match
            if second >=60 and second <=120:
                # Append time
                time.append(second)
                # Append raw data 
                CO2raw.append(float(ws.cell(row=n, column=3).value))
                CH4raw.append(float(ws.cell(row=n, column=4).value))        
                n+=1
                
            # Calculation of the parameters if 121 is reached
            elif second==121: 
                # Transformation of lists in arrays
                time=np.array(time)
                CO2raw=np.array(CO2raw)
                CH4raw=np.array(CH4raw)
                
                # Convert raw data to concentration units 
                CO2 = CO2raw*P/(R*T) # from ppm to µmol.m-2.s-1
                CH4 = CH4raw*P/(R*T) # from ppb to nmol.m-2.s-1
                
                # Fit a line (slope = flux rate)
                coefCO2=np.polyfit(time,CO2,1)
                coefCH4=np.polyfit(time,CH4,1)
        
                kCO2=coefCO2[0]
                kCH4=coefCH4[0]  
                
                # Calculate fluxes
                FCO2 = kCO2*V/A 
                FCH4 = kCH4*V/A
                
                # Save fluxes into the second workbook
                ws2.cell(row=N, column=1).value = remark
                ws2.cell(row=N, column=2).value = FCO2
                ws2.cell(row=N, column=3).value = FCH4
                
                # Save the second workbook
                wb2.save("Calc Fluxes.xlsx")
                # Increment rows for next flux entry
                N=N+1
                n=n+1
                # Reset data lists for next fluxes
                CO2raw=[]
                CH4raw=[] 
                time=[]
                
            else:
                n+=1
        else:
            n+=1  # Because the 1st value of a new remark is reached 
                   # and it isn't taken into account (not between 60 and 120 seconds)


# %%

#Calculation of the mean values of FCO2 and FCH4 /field and /day

#Lists of values
FCO2_K=[]
FCH4_K=[]
FCO2_C=[]
FCH4_C=[]

# Lists of mean values
date=[]
mean_FCO2_K = []
mean_FCO2_C = []
mean_FCH4_K = []
mean_FCH4_C = []


# First row of value (not counted next because it
# creates of mean value by itself due to the condition 
# remark/previous remark

remark = ws2.cell(row=2, column=1).value
FCO2 = ws2.cell(row=2, column=2).value 
FCH4 = ws2.cell(row=2, column=3).value

if str(remark[0])=='K':
    FCO2_K.append(FCO2)
    FCH4_K.append(FCH4)
else:
    FCO2_C.append(FCO2)
    FCH4_C.append(FCH4)

n=3  # start row index

while True:    
    # Définition of the variables
    remark = ws2.cell(row=n, column=1).value
    previous_remark = ws2.cell(row=n-1, column=1).value
    FCO2 = ws2.cell(row=n, column=2).value 
    FCH4 = ws2.cell(row=n, column=3).value
    
    if remark is None or remark == "":
        print('End reached')
        mean_FCO2_K.append(np.mean(np.array(FCO2_K)))
        mean_FCO2_C.append(np.mean(np.array(FCO2_C)))
        mean_FCH4_K.append(np.mean(np.array(FCH4_K)))
        mean_FCH4_C.append(np.mean(np.array(FCH4_C)))
        break
    
    # Puts dates in xx/xx/xx format
    date_f=remark[2:4]+'/'+remark[4:6] #+'/'+remark[6:8] 
    
    # Adds dates to the "date" list
    if date_f not in date:
        date.append(date_f)
        print(date_f)
    
    # Verification of the data's day
    if remark[2:8]==previous_remark[2:8]:
        
        if str(remark[0])=='K':
            FCO2_K.append(FCO2)
            FCH4_K.append(FCH4)
        else:
            FCO2_C.append(FCO2)
            FCH4_C.append(FCH4)
            
        n+=1
        
    else:
        print(previous_remark)
        # Adds mean value of the day to mean value's list
        mean_FCO2_K.append(np.mean(np.array(FCO2_K)))
        mean_FCO2_C.append(np.mean(np.array(FCO2_C)))
        mean_FCH4_K.append(np.mean(np.array(FCH4_K)))
        mean_FCH4_C.append(np.mean(np.array(FCH4_C)))
        
        # Reinitialisation of data's lists
        FCO2_K=[]
        FCH4_K=[]
        FCO2_C=[]
        FCH4_C=[]
        
        # Adds the first values of the new day
        if str(remark[0])=='K':
            FCO2_K.append(FCO2)
            FCH4_K.append(FCH4)
        else:
            FCO2_C.append(FCO2)
            FCH4_C.append(FCH4)
        n+=1


# %%

import matplotlib.pyplot as plt

# Creates a graph for CO2 fluxes

plt.figure(1)
plt.plot(date, mean_FCO2_K, label='Perennial wheat',marker='o')
plt.plot(date, mean_FCO2_C, label='Annual wheat',marker='o')
plt.xlabel("Date (year 2025) ")
plt.ylabel("CO2 (µmol.m-2.s-1)")
plt.legend(loc ="upper left")
plt.title('Evolution of CO2 fluxes over time')
plt.grid(True)

plt.savefig("Evolution of CO2 fluxes over time in Alnarp", bbox_inches='tight', dpi=300)


# %%

# Creates a graph for CH4 fluxes

plt.figure(2)
plt.plot(date, mean_FCH4_K, label='Perennial wheat',marker='o')
plt.plot(date, mean_FCH4_C, label='Annual wheat',marker='o')
plt.xlabel("Date (year 2025) ")
plt.ylabel("CH4 (nmol.m-2.s-1)")
plt.legend(loc ="upper right")
plt.title('Evolution of CH4 fluxes over time')
plt.grid(True)
plt.savefig("Evolution of CH4 fluxes over time in Alnarp", bbox_inches='tight', dpi=300)

