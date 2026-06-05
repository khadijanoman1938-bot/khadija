# 🗳️ Strategic Voting Machine Analytics Dashboard

Welcome to the **Strategic Voting Machine Analytics Dashboard**, a professional-grade election intelligence and fraud detection tool. This project is built using **Streamlit, Pandas, Matplotlib, and Seaborn** to clean, analyze, and present deep insights into a synthetic electoral dataset consisting of 22,000 voter records, candidate statistics, and cybersecurity threat profiles.

This dashboard helps election supervisors, cybersecurity analysts, and political researchers monitor voting rounds, flag suspicious anomalies, evaluate campaign spending influence, and track deepfake and bot propagation.

---

## 📁 Project Folder Structure

The project follows the standard modular structure required for professional data visualization projects:

```text
/dashboard_project/
├── data/
│   └── Vote Ai.csv          # Standardized dataset (Do not rename)
├── screenshots/             # High-resolution PNGs of generated charts
│   ├── 1_pie_chart.png
│   ├── 2_histogram.png
│   └── ... (all 10 charts)
├── app.py                   # Main dashboard application file
├── charts.py                # Visualizations and plotting functions
├── filters.py               # Data cleaning and interactive filtering pipeline
├── requirements.txt         # Required Python packages
└── README.md                # Project documentation & deployment guide
```

---

## ⚙️ Installation & Running Locally

Follow these steps to run the dashboard on your local machine:

### 1. Prerequisite
Ensure you have **Python 3.8+** installed. You can download it from [python.org](https://www.python.org/).

### 2. Create a Virtual Environment (Recommended)
Open your terminal (PowerShell, Command Prompt, or Bash) and navigate to the project directory:
```bash
cd "/path/to/dashboard_project"
python -m venv venv
```
Activate the virtual environment:
- **Windows (CMD):** `venv\Scripts\activate.bat`
- **Windows (PowerShell):** `venv\Scripts\Activate.ps1`
- **macOS/Linux:** `source venv/bin/activate`

### 3. Install Dependencies
Run the following command to install the mandatory libraries:
```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit Dashboard
Launch the dashboard server locally:
```bash
streamlit run app.py
```
This command will open the dashboard automatically in your default browser at `http://localhost:8501`.

---

## 🖥️ Dashboard Features

### 1. Interactive Sidebar Filters (Simultaneous & linked)
All filters are connected. Changing any widget updates **all 10 charts** and **KPIs** instantly:
*   **State Filter:** Multiselect dropdown to filter records by one or multiple states.
*   **Political Parties:** Multiselect dropdown to narrow down specific political parties.
*   **Risk Categories:** Multiselect dropdown for risk levels (`Critical`, `High`, `Medium`, `Low`).
*   **Date Range Filter:** Interactive calendar picker to filter data by update timestamps.
*   **Fraud Risk Score Slider:** Numeric range slider (0.0 to 1.0) to filter by fraud likelihood.
*   **Voter Turnout Slider:** Slider to filter turnout percentage (0% to 100%).
*   **Candidate Age Range Slider:** Slider to filter candidates by age range.
*   **Text Search:** Keyword search matching Candidate Names or Constituency Names.
*   **🔄 Reset / Clear Filters:** Button to instantly clear all filters back to default.

### 2. KPI Summary Cards (Top of Dashboard)
*   **Filtered Records:** Total number of voting logs currently matching search criteria.
*   **Average Turnout:** Average voter turnout percentage across selected regions.
*   **Avg Fraud Risk Score:** Overall risk index (0 to 1) for the current filter subset.
*   **High/Critical Risk Cases:** Real-time alert counter showcasing critical vulnerabilities.

### 3. Tabbed Data Visualization (10 Mandatory Charts)
*   **Tab 1: Vote Share & Candidate Insights**
    1.  *Pie Chart:* Proportional distribution of Risk Categories.
    2.  *Histogram:* Frequency distribution of Voter Turnout (%) with KDE.
    3.  *Line Chart:* Average Fraud Risk Score and Anomaly Score trends across Voting Rounds (1–7).
    4.  *Bar Chart:* Average campaign spending in Crores sorted by political party.
*   **Tab 2: Security & Anomaly Analytics**
    5.  *Scatter Plot:* Anomaly Score vs. Fraud Risk Score, color-coded by Bot Activity Detection.
    6.  *Box Plot:* Spread and outliers of Voter Turnout across different Risk Levels.
    7.  *Heatmap:* Correlation matrix showing how threat vectors (fake news, deepfakes, cyber-risk, campaign spending) relate.
    8.  *Count Plot:* Occurrences of different Cyber-Attack Types (e.g. Booth Capture, EVM Tampering, Disinformation).
*   **Tab 3: Voter Behavior & Demographics**
    9.  *Area Chart:* Cumulative votes cast across election rounds.
    10. *Violin Plot:* Distribution and density of candidate Popularity Scores split by win/loss status.

---

## 📈 Strategic Insights from the Data

1.  **Cyber-threats vs Anomaly Correlation:** The *Scatter Plot* shows a heavy clustering of records with both high Anomaly Scores (>0.6) and high Fraud Risk Scores (>0.6) when `Bot_Activity_Flag` is set to **True**. This highlights that bots are primary vectors for manipulation.
2.  **Campaign Spending Influence:** The *Bar Chart* indicates that some parties spend significantly more on average, but a comparison with the *Violin Plot* of Popularity Scores reveals that higher spending does not guarantee a proportional increase in win rate or popularity, suggesting diminishing returns in advertising.
3.  **Vulnerability Growth Over Time:** The *Line Chart* shows that both Anomaly and Fraud Risk Scores tend to spike in **late rounds (Rounds 5-7)**. This indicates that manipulation attempts are timed strategically towards the closing phases of the election.

---

## 🚀 Steps to Deploy on Streamlit Community Cloud

Streamlit Community Cloud allows you to host your dashboard online for free.

### Step 1: Push Project to GitHub
1.  Create a GitHub account at [github.com](https://github.com/) (if you don't have one).
2.  Create a new repository named `strategic-voting-machine-dashboard`. Set it to **Public**.
3.  Initialize a Git repository in your local folder and push:
    ```bash
    git init
    git add .
    git commit -m "Initial commit: Strategic Voting Dashboard"
    git branch -M main
    git remote add origin https://github.com/YOUR_USERNAME/strategic-voting-machine-dashboard.git
    git push -u origin main
    ```

### Step 2: Set Up Streamlit Community Cloud
1.  Go to [share.streamlit.io](https://share.streamlit.io/) and log in using your GitHub account.
2.  Click the **"Create app"** button (top right).
3.  Fill in the deployment details:
    *   **Repository:** Select `YOUR_USERNAME/strategic-voting-machine-dashboard` from the list.
    *   **Branch:** Select `main`.
    *   **Main file path:** Type `app.py` (since it is located in the root of the repo).
4.  Click **"Deploy!"**

### Step 3: View Your Live App
Streamlit will build the container, install the dependencies listed in `requirements.txt`, and host your app. Within 2-3 minutes, your dashboard will be live at a URL like `https://YOUR_APP.streamlit.app/`. You can share this link with anyone!
