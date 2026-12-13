# RESTAURANT TIPPING BEHAVIOR ANALYSIS

## 1. Project Overview
Restaurant Tipping Behavior Analysis is a data analytics project that explores customer tipping patterns based on bill amount, gender, smoking status, dining time, day, and party size.

The project uses Exploratory Data Analysis (EDA) and an interactive Streamlit dashboard to understand customer tipping behavior.

## 2. Project Objectives
- Analyze customer tipping patterns.
- Identify factors influencing tip amounts and tip percentages.
- Compare tipping behavior across different customer categories.
- Visualize important insights through interactive charts.
- Provide useful information for restaurant business analysis.

## 3. Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly
- Streamlit
- Jupyter Notebook

## 4. Dataset
The project uses the Restaurant Tips dataset.

- Total Records: 243
- Original Features: 7
- Additional Feature: Tip Percentage
- Missing Values: 0
- Duplicate Records: 0

## 5. Dashboard Features
- Interactive data filters
- Key Performance Indicators (KPIs)
- Gender-wise tipping analysis
- Smoker vs non-smoker analysis
- Day-wise tipping analysis
- Lunch vs dinner comparison
- Party-size analysis
- Bill amount vs tip relationship
- Correlation heatmap
- Automatic business insights
- Filtered data CSV download

## 6. Project Structure
```text
Restaurant_Tipping_Analysis/
│
├── dataset/
│   └── cleaned_tips.csv
│
├── notebooks/
│   └── analysis.ipynb
│
├── app/
│   └── main.py
│
├── outputs/
│   └── charts/
│
├── .streamlit/
│   └── config.toml
│
├── requirements.txt
└── README.md
```

## 7. How to Run the Project

1. Install the required libraries:
```bash
pip install -r requirements.txt
```

2. Run the Streamlit application:
```bash
streamlit run app/main.py
```

3. Open the displayed local URL in a web browser.

## 8. Expected Outcome
The project provides an interactive dashboard that helps understand restaurant customer tipping behavior through data analysis and visualization.

## 9. Conclusion
This project demonstrates how Python-based data analysis and visualization can be used to identify customer tipping patterns and generate meaningful business insights.