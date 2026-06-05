import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import pandas as pd

# Set global plotting style for premium, consistent aesthetics
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['font.sans-serif'] = ['DejaVu Sans', 'Arial', 'Helvetica']
plt.rcParams['axes.edgecolor'] = '#CCCCCC'
plt.rcParams['axes.linewidth'] = 0.8
plt.rcParams['xtick.color'] = '#333333'
plt.rcParams['ytick.color'] = '#333333'
plt.rcParams['grid.color'] = '#EAEAEA'
plt.rcParams['grid.linestyle'] = '--'
plt.rcParams['grid.linewidth'] = 0.5

# Cohesive modern color palette
PALETTE = {
    'primary': '#1A365D',      # Navy Blue
    'secondary': '#2B6CB0',    # Slate Blue
    'accent': '#319795',       # Teal
    'danger': '#C53030',       # Dark Red
    'warning': '#DD6B20',      # Amber
    'success': '#2F855A',      # Emerald Green
    'purple': '#6B46C1',       # Indigo/Purple
    'neutral_dark': '#2D3748', # Charcoal
    'neutral_light': '#F7FAFC' # Off-white
}

def _apply_common_styles(ax, title, xlabel, ylabel):
    """Applies consistent styling to axes, grids, and titles."""
    ax.set_title(title, fontsize=12, fontweight='bold', pad=15, color=PALETTE['neutral_dark'])
    ax.set_xlabel(xlabel, fontsize=10, labelpad=8, color=PALETTE['neutral_dark'])
    ax.set_ylabel(ylabel, fontsize=10, labelpad=8, color=PALETTE['neutral_dark'])
    ax.grid(True, axis='y', linestyle='--', alpha=0.7)
    ax.tick_params(labelsize=9)
    sns.despine(ax=ax, top=True, right=True)

# 1. PIE CHART
def plot_pie_chart(df):
    """Show proportional distribution of Risk Category."""
    fig, ax = plt.subplots(figsize=(6, 5))
    fig.patch.set_facecolor('white')
    
    # Get counts of Risk Category
    counts = df['Risk_Category'].value_counts()
    
    # Color mapping for risk categories
    color_map = {
        'Critical': '#E53E3E', # Bright Red
        'High': '#ED8936',     # Orange
        'Medium': '#ECC94B',   # Yellow
        'Low': '#48BB78'       # Green
    }
    colors = [color_map.get(cat, '#A0AEC0') for cat in counts.index]
    
    wedges, texts, autotexts = ax.pie(
        counts, 
        labels=counts.index, 
        autopct='%1.1f%%',
        startangle=140, 
        colors=colors,
        wedgeprops={'edgecolor': 'white', 'linewidth': 1.5, 'antialiased': True},
        textprops={'fontsize': 9, 'color': PALETTE['neutral_dark']}
    )
    
    # Make percentages bold and white/dark for contrast
    for autotext in autotexts:
        autotext.set_fontweight('bold')
        autotext.set_fontsize(9)
        autotext.set_color('white')
        
    ax.set_title("Proportional Distribution of Risk Categories", fontsize=12, fontweight='bold', pad=15)
    plt.tight_layout()
    return fig

# 2. HISTOGRAM
def plot_histogram(df):
    """Display frequency distribution of Voter Turnout."""
    fig, ax = plt.subplots(figsize=(7, 4.5))
    fig.patch.set_facecolor('white')
    
    sns.histplot(
        data=df, 
        x='Voter_Turnout', 
        kde=True, 
        color=PALETTE['secondary'], 
        bins=25, 
        ax=ax,
        edgecolor='white',
        linewidth=0.8,
        alpha=0.85
    )
    
    _apply_common_styles(ax, "Frequency Distribution of Voter Turnout (%)", "Voter Turnout (%)", "Frequency (Count)")
    plt.tight_layout()
    return fig

# 3. LINE CHART
def plot_line_chart(df):
    """Show average Fraud Risk Score and Anomaly Score trends across Rounds."""
    fig, ax = plt.subplots(figsize=(7, 4.5))
    fig.patch.set_facecolor('white')
    
    # Group by Round and calculate means
    round_means = df.groupby('Round')[['Fraud_Risk_Score', 'Anomaly_Score']].mean().reset_index()
    
    sns.lineplot(
        data=round_means, 
        x='Round', 
        y='Fraud_Risk_Score', 
        marker='o', 
        color=PALETTE['danger'], 
        linewidth=2.5, 
        label='Avg Fraud Risk Score', 
        ax=ax
    )
    
    sns.lineplot(
        data=round_means, 
        x='Round', 
        y='Anomaly_Score', 
        marker='s', 
        color=PALETTE['warning'], 
        linewidth=2, 
        label='Avg Anomaly Score', 
        ax=ax
    )
    
    _apply_common_styles(ax, "Risk Score Trends Across Voting Rounds", "Voting Round", "Average Score (0 - 1)")
    ax.legend(frameon=True, facecolor='white', edgecolor='#EAEAEA', fontsize=9)
    ax.set_xticks(sorted(round_means['Round'].unique()))
    plt.tight_layout()
    return fig

# 4. BAR CHART
def plot_bar_chart(df):
    """Compare average Campaign Spending across Parties."""
    fig, ax = plt.subplots(figsize=(7, 4.5))
    fig.patch.set_facecolor('white')
    
    # Group and sort by Campaign Spending
    party_spend = df.groupby('Party')['Campaign_Spending_Cr'].mean().reset_index()
    party_spend = party_spend.sort_values(by='Campaign_Spending_Cr', ascending=False)
    
    # Use gradient blue palette
    sns.barplot(
        data=party_spend, 
        x='Campaign_Spending_Cr', 
        y='Party', 
        ax=ax,
        palette=sns.color_palette("Blues_r", n_colors=len(party_spend)),
        hue='Party',
        legend=False
    )
    
    _apply_common_styles(ax, "Average Campaign Spending by Political Party", "Average Campaign Spending (Crores)", "Political Party")
    ax.grid(True, axis='x', linestyle='--', alpha=0.7)
    plt.tight_layout()
    return fig

# 5. SCATTER PLOT
def plot_scatter_plot(df):
    """Relationship between Anomaly Score and Fraud Risk Score."""
    fig, ax = plt.subplots(figsize=(7, 4.5))
    fig.patch.set_facecolor('white')
    
    # We color code by Bot Activity Flag
    sns.scatterplot(
        data=df, 
        x='Anomaly_Score', 
        y='Fraud_Risk_Score', 
        hue='Bot_Activity_Flag', 
        palette={True: PALETTE['danger'], False: PALETTE['accent']},
        alpha=0.6, 
        edgecolor='w', 
        linewidth=0.5,
        s=30,
        ax=ax
    )
    
    _apply_common_styles(ax, "Anomaly Score vs. Fraud Risk Score", "Anomaly Score", "Fraud Risk Score")
    ax.legend(title='Bot Activity Detected', frameon=True, facecolor='white', edgecolor='#EAEAEA', fontsize=9)
    plt.tight_layout()
    return fig

# 6. BOX PLOT
def plot_box_plot(df):
    """Spread of Voter Turnout across Risk Categories."""
    fig, ax = plt.subplots(figsize=(7, 4.5))
    fig.patch.set_facecolor('white')
    
    # Ensure ordered categories for consistent display
    order = ['Critical', 'High', 'Medium', 'Low']
    present_order = [o for o in order if o in df['Risk_Category'].unique()]
    
    sns.boxplot(
        data=df, 
        x='Risk_Category', 
        y='Voter_Turnout', 
        order=present_order,
        ax=ax,
        palette='Set2',
        hue='Risk_Category',
        legend=False
    )
    
    _apply_common_styles(ax, "Voter Turnout Distribution by Risk Category", "Risk Category", "Voter Turnout (%)")
    plt.tight_layout()
    return fig

# 7. HEATMAP
def plot_heatmap(df):
    """Correlation matrix of numerical threat and risk scores."""
    fig, ax = plt.subplots(figsize=(7.5, 5.5))
    fig.patch.set_facecolor('white')
    
    # Select key numerical risk scores
    risk_cols = [
        'Fraud_Risk_Score', 'Anomaly_Score', 'Strategic_Manipulation_Score', 
        'Fake_News_Score', 'Cyber_Attack_Risk', 'Booth_Capture_Risk', 
        'Deepfake_Propagation_Score', 'Campaign_Spending_Cr', 'Popularity_Score'
    ]
    
    # Compute correlation
    corr = df[risk_cols].corr()
    
    # Generate mask for upper triangle
    mask = np.triu(np.ones_like(corr, dtype=bool))
    
    # Plot heatmap
    sns.heatmap(
        corr, 
        mask=mask,
        cmap=sns.diverging_palette(220, 10, as_cmap=True), 
        vmax=1.0, 
        vmin=-1.0, 
        center=0,
        square=True, 
        linewidths=.5, 
        cbar_kws={"shrink": .75},
        annot=True,
        fmt=".2f",
        annot_kws={"size": 7, "weight": "bold"},
        ax=ax
    )
    
    ax.set_title("Correlation Matrix of Risk & Behavior Metrics", fontsize=12, fontweight='bold', pad=15)
    ax.tick_params(labelsize=8)
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    return fig

# 8. AREA CHART
def plot_area_chart(df):
    """Cumulative total votes cast across Rounds."""
    fig, ax = plt.subplots(figsize=(7, 4.5))
    fig.patch.set_facecolor('white')
    
    # Calculate total votes per round
    round_votes = df.groupby('Round')['Total_Votes'].sum().reset_index()
    # Sort by round
    round_votes = round_votes.sort_values(by='Round')
    # Calculate cumulative votes in Millions
    round_votes['Cumulative_Votes_M'] = round_votes['Total_Votes'].cumsum() / 1_000_000
    
    ax.fill_between(
        round_votes['Round'], 
        round_votes['Cumulative_Votes_M'], 
        color=PALETTE['purple'], 
        alpha=0.3
    )
    ax.plot(
        round_votes['Round'], 
        round_votes['Cumulative_Votes_M'], 
        color=PALETTE['purple'], 
        linewidth=2.5, 
        marker='o'
    )
    
    _apply_common_styles(ax, "Cumulative Votes Cast Across Rounds", "Voting Round", "Cumulative Votes (Millions)")
    ax.set_xticks(sorted(round_votes['Round'].unique()))
    plt.tight_layout()
    return fig

# 9. COUNT PLOT
def plot_count_plot(df):
    """Frequency count of Cyber Attack Types."""
    fig, ax = plt.subplots(figsize=(7, 4.5))
    fig.patch.set_facecolor('white')
    
    # Filter out Unknown/nan if possible to make it focused on actual attack types
    attack_df = df[df['Attack_Type'] != 'Unknown']
    
    # Count order
    order = attack_df['Attack_Type'].value_counts().index
    
    sns.countplot(
        data=attack_df, 
        y='Attack_Type', 
        order=order, 
        ax=ax,
        palette=sns.color_palette("rocket", n_colors=len(order)),
        hue='Attack_Type',
        legend=False
    )
    
    _apply_common_styles(ax, "Frequency Count of Cyber-Attack Types", "Occurrence (Count)", "Attack Type")
    ax.grid(True, axis='x', linestyle='--', alpha=0.7)
    plt.tight_layout()
    return fig

# 10. VIOLIN PLOT
def plot_violin_plot(df):
    """Distribution and density of Candidate Popularity Score split by Election Result."""
    fig, ax = plt.subplots(figsize=(7, 4.5))
    fig.patch.set_facecolor('white')
    
    sns.violinplot(
        data=df, 
        x='Election_Result', 
        y='Popularity_Score', 
        ax=ax,
        palette={'Won': PALETTE['success'], 'Lost': PALETTE['danger']},
        hue='Election_Result',
        split=False,
        inner="quart",
        legend=False
    )
    
    _apply_common_styles(ax, "Popularity Score Distribution by Election Result", "Election Result", "Popularity Score")
    plt.tight_layout()
    return fig
