# TokenScope Dashboard

An interactive dashboard built with **Plotly Dash** that visualizes token market dynamics, adoption, and sentiment.  
Created as an MVP submission for [Hackathon Name].

---

## Story

Cryptocurrency markets are noisy, and it’s often unclear which tokens are genuinely valuable versus which are just hyped.  
**TokenScope** tells that story by connecting key signals:

- **Adoption → Engagement**  
  See which tokens are gaining traction with users.  

- **Price vs Sentiment → Market Perception**  
  Spot overhyped tokens (high sentiment, low price) or undervalued ones (low sentiment, high price).  

- **Volume Leaders → Liquidity**  
  Identify the tokens that dominate trade activity.  

- **Transaction Share → Utility**  
  Understand which tokens are actually being used in practice.  

With these insights, TokenScope helps users, developers, and investors quickly identify **undervalued, overhyped, or leading tokens**.

---

## Features
- **Scatter Plot:** Price vs Sentiment  
- **Bar Chart:** Top Tokens by 24h Volume  
- **Pie Chart:** Transaction Distribution  
- **Summary Cards:** Average Sentiment, Total Transactions, Top Adoption Token  
- **Dynamic Insights Text:** Narrates token health in real time  

---

## Setup & Run

1. Clone the repo and enter the folder:
   ```bash
   git clone <your-repo-url>
   cd hackathon-dashboard

2. Install dependencies:

```bash
pip install -r requirements.txt
``


3. Run the app:

```bash
python app.py
```

4. Open in browser:

```bash 
http://127.0.0.1:8050
```

## Project Structure

hackathon-dashboard/
├── app.py                  # Main Dash app
├── tokenscope_dataset.csv  # Dataset
├── requirements.txt        # Dependencies
└── README.md               # Documentation

## Live Demo
https://hackathon-dashboard-two.vercel.app/
## Screenshots

### Dashboard Overview
![Dashboard Overview](assets/ss1.png)

### PlotOverview
![Dashboard Overview](assets/ss2.png)


## Team Credit
Built by Immanuel Savvy (https://github.com/immanuel-savvy) for Plotly Analytics Vibe-a-Thon."# hackathon-dashboard" 
