# Cleaned Netflix Dataset Project

## Overview
This project involves cleaning, preprocessing, and analyzing the Netflix dataset (`netflix_titles.csv`). 
The main focus is to handle missing values, remove duplicates, and explore insights through visualizations.
This project is designed to demonstrate professional data cleaning and exploratory data analysis (EDA) skills using Python, Pandas, and Matplotlib.

---

## Dataset
- Source: Netflix dataset (`netflix_titles.csv`)  
- Rows: 8807  
- Columns: 12  
- Features include: `show_id`, `type`, `title`, `director`, `cast`, `country`, `date_added`, `release_year`, `rating`, `duration`, `listed_in`, `description`.

---

## Data Cleaning Steps
1. **Missing Values Handling**
   - `director` & `cast` → filled missing values with `"Unknown"`  
   - `country` → filled missing values with most common value (`United States`)  
   - `date_added`, `rating`, `duration` → dropped rows with missing values  

2. **Duplicate Check**
   - Verified duplicates using `df.duplicated()`  
   - No duplicates found; `drop_duplicates()` used if necessary  

3. **Result**
   - Cleaned dataset saved as: `correct_formatted_netflix_data.csv`  
   - All columns now have valid entries  

---

## Exploratory Data Analysis (EDA)
- **Top Directors** (excluding `"Unknown"`)  
- **Top Countries**  
- **Year-wise release trends**  

### Example Visualization
Bar chart showing top 10 directors (excluding `"Unknown"`):

---

## Tools & Technologies
- Python 3.x  
- Pandas  
- Matplotlib  

---

## How to Use
1. Clone this repository:  
```bash
git clone https://github.com/hamza-amjad10/Clean-Netflix-Data.git
