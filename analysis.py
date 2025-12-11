import pandas as pd

def clean_and_analyze():
    df = pd.read_csv('billionaires.csv')
    df.rename(columns={'personName': 'Name', 'finalWorth': 'NetWorth', 
                       'country': 'Country', 'industries': 'Industry'}, inplace=True)
    df = df.dropna(subset=['Name', 'NetWorth', 'Country', 'Industry'])
    
    top_5 = df.nlargest(5, 'NetWorth')[['Name', 'NetWorth', 'Industry']]
    
    top_countries = df['Country'].value_counts().head(5)
    
    top_industries = df['Industry'].value_counts().head(5)
    
    df.to_csv('cleaned_billionaires.csv', index=False)

if __name__ == "__main__":
    clean_and_analyze()