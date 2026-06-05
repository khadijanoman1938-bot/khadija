import pandas as pd
import numpy as np

def load_and_clean_data(file_path):
    """
    Loads the Strategic Voting Machine dataset and cleans missing values.
    """
    df = pd.read_csv(file_path)
    
    # Parse Last_Updated_Time to datetime
    # Use utc=True to handle timezone offsets like +05:53
    df['Last_Updated_Time'] = pd.to_datetime(df['Last_Updated_Time'], utc=True, errors='coerce')
    # If any timestamps failed to parse, fill with a default or drop (here we just fill with forward fill or min date)
    if df['Last_Updated_Time'].isnull().any():
        df['Last_Updated_Time'] = df['Last_Updated_Time'].ffill().bfill()
        
    # Add a Date column (without time) for easier filtering
    df['Last_Updated_Date'] = df['Last_Updated_Time'].dt.date
    
    # Clean numerical columns: Fill NaNs with column median
    num_cols = df.select_dtypes(include=[np.number]).columns
    for col in num_cols:
        if df[col].isnull().any():
            df[col] = df[col].fillna(df[col].median())
            
    # Clean categorical columns: Fill NaNs with 'Unknown'
    cat_cols = df.select_dtypes(include=['object']).columns
    for col in cat_cols:
        if df[col].isnull().any():
            df[col] = df[col].fillna('Unknown')
            
    return df

def get_filter_options(df):
    """
    Returns unique values and ranges to populate Streamlit filter widgets.
    """
    options = {
        'states': sorted(df['State'].unique().tolist()),
        'parties': sorted(df['Party'].unique().tolist()),
        'risk_categories': sorted(df['Risk_Category'].unique().tolist()),
        'attack_types': sorted(df['Attack_Type'].unique().tolist()),
        'min_age': int(df['Age'].min()),
        'max_age': int(df['Age'].max()),
        'min_date': df['Last_Updated_Date'].min(),
        'max_date': df['Last_Updated_Date'].max(),
        'min_fraud_score': float(df['Fraud_Risk_Score'].min()),
        'max_fraud_score': float(df['Fraud_Risk_Score'].max()),
        'min_turnout': float(df['Voter_Turnout'].min()),
        'max_turnout': float(df['Voter_Turnout'].max()),
    }
    return options

def apply_filters(df, filters):
    """
    Applies the selected filters to the DataFrame simultaneously.
    """
    filtered_df = df.copy()
    
    # 1. Date Range Filter
    if 'date_range' in filters and filters['date_range']:
        start_date, end_date = filters['date_range']
        filtered_df = filtered_df[
            (filtered_df['Last_Updated_Date'] >= start_date) & 
            (filtered_df['Last_Updated_Date'] <= end_date)
        ]
        
    # 2. State Filter (Multi-select / Single)
    if 'states' in filters and filters['states']:
        filtered_df = filtered_df[filtered_df['State'].isin(filters['states'])]
        
    # 3. Party Filter (Multi-select)
    if 'parties' in filters and filters['parties']:
        filtered_df = filtered_df[filtered_df['Party'].isin(filters['parties'])]
        
    # 4. Risk Category Filter (Multi-select)
    if 'risk_categories' in filters and filters['risk_categories']:
        filtered_df = filtered_df[filtered_df['Risk_Category'].isin(filters['risk_categories'])]
        
    # 5. Fraud Risk Score Slider Filter
    if 'fraud_risk_range' in filters and filters['fraud_risk_range']:
        min_risk, max_risk = filters['fraud_risk_range']
        filtered_df = filtered_df[
            (filtered_df['Fraud_Risk_Score'] >= min_risk) & 
            (filtered_df['Fraud_Risk_Score'] <= max_risk)
        ]
        
    # 6. Age Slider Filter
    if 'age_range' in filters and filters['age_range']:
        min_age, max_age = filters['age_range']
        filtered_df = filtered_df[
            (filtered_df['Age'] >= min_age) & 
            (filtered_df['Age'] <= max_age)
        ]
        
    # 7. Voter Turnout Slider Filter
    if 'turnout_range' in filters and filters['turnout_range']:
        min_turnout, max_turnout = filters['turnout_range']
        filtered_df = filtered_df[
            (filtered_df['Voter_Turnout'] >= min_turnout) & 
            (filtered_df['Voter_Turnout'] <= max_turnout)
        ]
        
    # 8. Text Search Filter (Candidate Name or Constituency Name)
    if 'search_query' in filters and filters['search_query']:
        query = filters['search_query'].strip().lower()
        if query:
            filtered_df = filtered_df[
                filtered_df['Candidate_Name'].str.lower().str.contains(query) |
                filtered_df['Constituency_Name'].str.lower().str.contains(query)
            ]
            
    return filtered_df
