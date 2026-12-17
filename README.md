
# Sales Data Analysis Dashboard

## Project Overview
The Sales Data Analysis Dashboard is an interactive web application developed using Python. It helps analyze sales performance through KPIs, charts, and interactive filters.

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly
- Streamlit

## Features
- Total Sales, Total Profit, Total Orders and Average Order Value
- Monthly Sales Trend
- Category-wise Sales Analysis
- Region-wise Sales Analysis
- Top 5 Products Analysis
- Payment Method Analysis
- Region, Category and Product Filters
- Date Range Filter
- Download Filtered Sales Report as CSV

## Project Structure
```text
Sales_Data_Analysis/
├── dataset/
│   └── sales_data.csv
├── generate_dataset.py
├── data_analysis.py
├── visualizations.py
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

1. Clone the repository.
2. Open the project folder.
3. Create a virtual environment.
4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Run the dashboard:

```bash
python -m streamlit run app.py
```

6. Open the local URL displayed in the terminal.

## Dataset
The project uses 500 sample retail sales records generated using Python.

## Author
Add your name here.
