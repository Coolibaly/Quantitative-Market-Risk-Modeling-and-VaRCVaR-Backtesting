import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import scipy.stats as stats
import math



def descriptive_statistics(data):
    
    returns_stats = data.groupby('asset_id')['return'].agg([
        'mean',
        'std',
        'skew',
        ('kurtosis', stats.kurtosis)  # Use scipy's kurtosis function
        ])
    
    return returns_stats

###############################################################################

def volatility(data, TRADING_DAYS):
    
    volatility = data.groupby('asset_id')['return'].std() * np.sqrt(TRADING_DAYS)
    volatility = volatility.to_frame(name='annual_volatility')
    
    return volatility

################################################################################

def distribution_returns(data):

    assets = data["asset_id"].unique()
    n_assets = len(assets)

    n_cols = 2
    n_rows = math.ceil(n_assets / n_cols)

    fig, axes = plt.subplots(n_rows, n_cols, figsize=(14, 4 * n_rows))
    axes = axes.flatten()

    for i, asset in enumerate(assets):
        subset = data[data["asset_id"] == asset]

        sns.kdeplot(
            subset["return"],
            ax=axes[i],
            fill=True
        )

        axes[i].set_title(f"Distribution des rendements — {asset}")
        axes[i].set_xlabel("Rendement")
        axes[i].set_ylabel("Densité")
        axes[i].grid(alpha=0.3)

    for j in range(i + 1, len(axes)):
        fig.delaxes(axes[j])

    plt.tight_layout()
    plt.show()

    
    # graphique regrouper

    
    plt.figure(figsize=(12, 6))
    for asset in data['asset_id'].unique():
        subset = data[data['asset_id'] == asset]
        sns.kdeplot(subset['return'], label=asset)
        
    
    plt.title('Distribution des rendements journaliers')
    plt.legend()
    plt.show()


#########################################################################

def normality_analysis(data):

    normality_tests = {}
    
    for asset in data['asset_id'].unique():
        stat, p_value = stats.shapiro(data[data['asset_id'] == asset]['return'])
        normality_tests[asset] = p_value
    
    
    return normality_tests