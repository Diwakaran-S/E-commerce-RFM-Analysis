# E-commerce RFM Analysis

## Overview

This project performs **RFM (Recency, Frequency, Monetary) Analysis** on e-commerce customer data to segment customers and identify valuable business insights. RFM analysis is a data-driven approach used to evaluate customer value and behavior based on three key metrics.

## What is RFM Analysis?

RFM analysis segments customers using three metrics:

- **Recency (R)**: How recently a customer made a purchase (in days)
- **Frequency (F)**: How often a customer has made purchases
- **Monetary (M)**: The total amount of money a customer has spent

Each metric is scored on a scale of 1-5, and customers are segmented based on their combined RFM score.

## Features

- **Data Loading & Cleaning**: Automatically loads and cleans the Superstore dataset
- **RFM Calculation**: Computes recency, frequency, and monetary values for each customer
- **Customer Scoring**: Assigns RFM scores on a 1-5 scale
- **Customer Segmentation**: Categorizes customers into meaningful segments:
  - **Champions**: Best customers (score 555)
  - **Loyal Customers**: High frequency customers
  - **At Risk**: Customers who haven't purchased recently
  - **Regular Customers**: All others
- **Visualization Dashboard**: Generates 6 charts showing:
  - Recency, Frequency, and Monetary distributions
  - Segment distribution
  - RFM correlation heatmap
  - Frequency vs Monetary scatter plot

## Project Structure

```
.
├── app.py                      # Main application script
├── README.md                   # Project documentation
├── requirements.txt            # Python dependencies
├── data/
│   └── Superstore.csv         # Input dataset
├── outputs/
│   └── rfm_segments.csv       # Output segmentation results
└── utils/
    ├── __init__.py
    └── rfm.py                 # RFM analysis functions
```

## Installation

### Prerequisites
- Python 3.7 or higher
- pip package manager

### Setup

1. Clone or download this project

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

Run the analysis:
```bash
python app.py
```

The script will:
1. Load and clean the Superstore data
2. Calculate RFM metrics for each customer
3. Assign RFM scores (1-5 scale)
4. Segment customers into categories
5. Save results to `outputs/rfm_segments.csv`
6. Display a visualization dashboard with 6 charts

## Output

### rfm_segments.csv
Contains the following columns for each customer:
- **Recency**: Days since last purchase
- **Frequency**: Total number of orders
- **Monetary**: Total spending amount
- **R_score**: Recency score (1-5)
- **F_score**: Frequency score (1-5)
- **M_score**: Monetary score (1-5)
- **RFM_Score**: Combined RFM score (e.g., "555" for champions)
- **Segment**: Customer segment classification

### Visualization Dashboard
Six charts display:
1. Recency distribution
2. Frequency distribution
3. Monetary distribution
4. Segment distribution (bar chart)
5. RFM metric correlations (heatmap)
6. Frequency vs Monetary relationship (scatter plot)

## Key Insights

After running the analysis, you can:
- Identify your best customers (Champions)
- Find customers at risk of churn
- Focus retention efforts on high-value segments
- Make data-driven business decisions

## Dependencies

- **pandas**: Data manipulation and analysis
- **numpy**: Numerical computing
- **matplotlib**: Data visualization
- **seaborn**: Statistical data visualization

## Author

E-commerce Analytics Project - 30 Day Challenge

## License

Open source - Feel free to use and modify for your needs
