import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import scipy.stats as stats
import math



def filter_companies(data):
    mapping = {
        'AAPL': 'Apple',
        'MSFT': 'Microsoft',
        'GOOGL': 'Google',
        'AMZN': 'Amazon',
    }

    data = data[data['Name'].isin(mapping.keys())].copy()
    data['name'] = data['Name'].map(mapping)
    data.drop(columns='Name', inplace=True)

    return data

#############################################################################

def closing_evolution(data):
    plt.figure(figsize=(12, 6))
    selected_assets = ['Apple', 'Microsoft', 'Google', 'Amazon',]
    for asset in selected_assets:
        subset = data[data['name'] == asset]
        plt.plot(subset['date'], subset['close'], label=asset)
    
    
    plt.title('Closing price evolution')
    plt.xlabel('Date')
    plt.ylabel('Prix')
    plt.legend()
    plt.show()

##############################################################################

def volume_sale(data):
    companies = data["name"].unique()
    
    plt.figure(figsize=(15, 10))
    plt.subplots_adjust(top=1.25, bottom=1.2)
    
    for i, company_name in enumerate(companies, 1):
        plt.subplot(2, 2, i)
        # Filtrer les données pour l'entreprise courante
        company_data = data[data["name"] == company_name]
        company_data['volume'].plot()
        
        plt.ylabel('Volume')
        plt.xlabel(None)
        plt.title(f"Sales Volume for {company_name}")
        
    plt.tight_layout()
    plt.show()
