
# CORD-19 Data Analysis and Streamlit Explorer

This project explores the **CORD-19 metadata dataset** (`metadata.csv`) using Python, Pandas, Matplotlib, and Streamlit.  
The workflow follows a basic **data science pipeline**: loading, cleaning, analyzing, visualizing, and building an interactive app.

---

## Project Structure

- `CORD19_Analysis.py` → Python script for data loading, cleaning, analysis, and visualization.  
- `app.py` → Streamlit app for interactive exploration.  
- `README.md` → Documentation and reflection.  
- `metadata.csv` → Input dataset (downloaded from CORD-19).  

---

## Steps

### Part 1: Data Loading and Exploration
- Loaded the dataset into Pandas DataFrame.  
- Checked dimensions, data types, missing values, and basic statistics.  

### Part 2: Data Cleaning and Preparation
- Converted `publish_time` into datetime format.  
- Extracted `year` from `publish_time`.  
- Added a new column: `abstract_word_count`.  
- Removed columns with >80% missing values.  
- Dropped rows missing key fields (title, abstract).  

### Part 3: Data Analysis and Visualization
- Counted publications by year.  
- Identified top 10 journals publishing COVID-19 research.  
- Generated a word cloud of frequent words in titles.  
- Plotted paper counts by source.  

### Part 4: Streamlit Application
- Built a basic dashboard using **Streamlit**.  
- Added interactive year range slider.  
- Displayed charts: publication counts, top journals, and word cloud.  
- Showed a sample of the dataset in a table.  

---

## Running the Code

### Python Script
```bash
python CORD19_Analysis.py
```

### Streamlit App
```bash
streamlit run app.py
```

---

## Findings
- Research publications peaked in **2020–2021** due to the COVID-19 outbreak.  
- Major journals included top medical research publishers.  
- Common keywords in titles related to "COVID", "SARS-CoV-2", "pandemic", and "health".  

---

## Challenges
- Dataset size: large and sometimes slow to process.  
- Many missing values in metadata fields.  
- Some inconsistencies in publication dates and journal names.  

---

## Reflection
This project provided hands-on experience with:  
- **Data wrangling** using Pandas.  
- **Visualization** with Matplotlib and WordCloud.  
- **Dashboard building** using Streamlit.  
- Following a **data science workflow** from raw CSV to interactive app.  

---

## Next Steps
- Improve text analysis with NLP techniques (e.g., topic modeling).  
- Add filters by journal or source in the Streamlit app.  
- Deploy Streamlit app online for easy sharing.  

---

**Author:** Danny Ngatia Gitonga  
**Course:** Python Frameworks  
