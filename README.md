# Frameworks_Assignment
Week 8 assignment on: Data Analysis &amp; Visualization of the CORD-19 dataset by Kariuki Kimotho (Python, Pandas, Matplotlib, Streamlit).

# Frameworks Assignment: CORD-19 Data Analysis & Visualization

**Author:** Kariuki Kimotho  
**Date:** 2025-09-19  
**Tools:** Python, Pandas, Matplotlib, Seaborn, Streamlit  

---

## Project Overview

This project explores the **CORD-19 research dataset** using Python.  
It demonstrates a complete **data analysis workflow** including:

- Data loading and cleaning
- Basic statistical analysis
- Data visualization
- Interactive Streamlit application for exploring COVID-19 research papers

---

## Files in the Repository

- `CORD19_Analysis_Kariuki.ipynb` → Jupyter Notebook with full analysis  
- `19app.py` → Streamlit app for interactive exploration  
- `metadata.csv` → CORD-19 dataset file (not included; download link below)  

---

## Dataset

The project uses the `metadata.csv` from the **CORD-19 dataset**.  
Download it from: [CORD-19 Dataset on Kaggle](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge)  

> Place `metadata.csv` in the same folder as the notebook and Streamlit app.

---

## Features & Visualizations

1. **Publications by Year** – bar chart showing research trends over time  
2. **Top Journals** – bar chart of the top publishers of COVID-19 research  
3. **Word Cloud** – most frequent words in paper titles  
4. **Interactive Filtering** – use sliders in the Streamlit app to explore data by year  
5. **Sample Data Preview** – view a subset of the dataset directly in Streamlit  

---

## Running the Streamlit App

1. Open Git Bash or terminal.  
2. Navigate to the project folder:
```bash
cd "/c/Users/the specific location on your computer"
streamlit run 19app.py

