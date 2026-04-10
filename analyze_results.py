import pandas as pd
import matplotlib.pyplot as plt

def load_data():
    """Load the integrated research data"""
    return pd.read_csv('integrated_patient_risk_scores.csv')

def analyze_risk_distribution(df):
    """Analyze risk distribution across the cohort"""
    risk_counts = df['risk_category'].value_counts()
    print("Risk Distribution:")
    for category, count in risk_counts.items():
        print(f"  {category}: {count} ({count/len(df)*100:.1f}%)")
    return risk_counts

def plot_top_mutations():
    """Plot the top mutated genes"""
    mut_df = pd.read_csv('mutation_data.csv')
    top_genes = mut_df['gene'].value_counts().head(15)
    
    plt.figure(figsize=(10, 8))
    plt.barh(range(len(top_genes)), top_genes.values, color='crimson')
    plt.yticks(range(len(top_genes)), top_genes.index)
    plt.xlabel('Mutation Count')
    plt.title('Top 15 Mutated Genes')
    plt.tight_layout()
    plt.savefig('top_mutations_analysis.png')
    plt.show()

if __name__ == '__main__':
    df = load_data()
    print('='*60)
    print('HCMI-CMDC Molecular Medicine Analysis')
    print('='*60)
    analyze_risk_distribution(df)
    print(f'\nMean Risk Score: {df["integrated_risk"].mean():.1f}/100')
    targetable = ((df['kras_mutated'] == 1) | (df['egfr_mutated'] == 1)).sum()
    print(f'Targetable Patients: {targetable}')
    plot_top_mutations()