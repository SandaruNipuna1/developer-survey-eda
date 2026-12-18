# 📊 SurveyLens: Public Survey & Opinion Data Explorer

## 📌 Overview

**SurveyLens** is an end-to-end Data Science project focused on exploring, cleaning, analyzing, and modeling data from the Stack Overflow Developer Survey 2026.

The project transforms raw survey responses into meaningful insights through exploratory data analysis, data cleaning, statistical analysis, and machine learning. It also includes an interactive **Streamlit dashboard** that allows users to explore survey patterns and generate developer experience-level predictions.

Developed as part of the **Data Science Virtual Internship at SkillMe**, SurveyLens demonstrates a practical Data Science workflow, from raw data exploration to an interactive machine learning application.

## 🎯 Objectives

- Explore and understand a real-world developer survey dataset.
- Analyze developer demographics and employment patterns.
- Investigate programming language and database technology preferences.
- Identify missing data and assess data quality.
- Clean and transform selected categorical variables.
- Engineer meaningful features for further analysis.
- Perform statistical comparisons between respondent groups.
- Build and evaluate machine learning classification models.
- Develop an interactive dashboard for exploring survey results.
- Provide live predictions using a trained classification pipeline.

## 📂 Dataset

**Source:** Stack Overflow Developer Survey 2026

- **Format:** CSV
- **Cleaned dataset:** 30,903 rows × 214 columns
- **Type:** Public survey data

The dataset contains information about developer demographics, professional backgrounds, employment, programming technologies, and technology preferences.

The original survey CSV files are excluded from this repository because of their size. Users must download the dataset separately.

## 🛠️ Tools & Technologies

- **Python** – Main programming language
- **Pandas & NumPy** – Data manipulation and analysis
- **Matplotlib** – Data visualization
- **Scikit-learn** – Machine learning and model evaluation
- **Streamlit** – Interactive dashboard development
- **Jupyter Notebook** – Data exploration and experimentation
- **Git & GitHub** – Version control and project management

## 🔍 Analysis & Implementation

### Week 1 – Exploratory Data Analysis (EDA)

#### 1. Data Exploration
- Examined dataset structure using `head()`, `info()`, and `describe()`.
- Investigated dataset dimensions and data types.

#### 2. Missing Data Analysis
- Identified missing values using `isnull().sum()`.
- Examined missing-value counts and percentages.

#### 3. Developer Demographics & Employment
- Analyzed employment status distributions.
- Explored age distributions.
- Compared employment categories.

#### 4. Geographic Analysis
- Identified countries with the highest number of survey responses.
- Visualized the top 10 countries.

#### 5. Programming Language Analysis
- Explored programming languages developers have worked with.
- Processed multi-select responses using `split()` and `explode()`.
- Visualized frequently reported programming languages.

#### 6. Database Technology Analysis
- Investigated databases currently used by developers.
- Explored databases developers want to work with in the future.
- Compared current usage and future interest.

#### 7. Group Comparison
- Used `groupby()` to compare average work experience across employment categories.

#### 8. Data Visualization
- Created visualizations using Matplotlib to communicate patterns and distributions in the survey data.

### Week 2 – Data Cleaning & Feature Engineering

#### 1. Category Inspection
- Inspected selected categorical columns for inconsistent formatting.
- Checked leading/trailing whitespace and capitalization differences.
- Implemented a reusable `clean_categories()` function.

#### 2. Missing Value Handling
- Filled missing values in selected categorical columns with `Unknown`.
- Applied median imputation to missing `WorkExp` values.
- Created a `WorkExp_WasMissing` indicator to preserve information about originally missing values.

#### 3. Feature Engineering
- Created an `ExperienceLevel` feature using `pd.cut()`.
- Grouped respondents into three categories:
  - Junior
  - Mid
  - Senior

#### 4. Categorical Encoding
- Applied one-hot encoding using `pd.get_dummies()`.
- Encoded selected categorical features, including Employment, Education, and ExperienceLevel.

#### 5. Validation & Export
- Re-ran the Week 1 employment and work experience comparison using cleaned data.
- Compared results to verify that the original group averages were preserved.
- Exported the cleaned dataset to `data/survey_clean.csv`.
- Reloaded the exported CSV and verified its shape, columns, and selected missing-value counts.

**Note:** Inspection of selected category columns did not reveal capitalization or whitespace variations that reduced the unique category count. This finding was documented rather than artificially changing valid survey categories.

### Week 3 – Statistical Analysis & Machine Learning

#### 1. Statistical Comparison

Investigated differences in professional work experience between employed and student respondents.

| Group | Mean Work Experience | Median |
|---|---:|---:|
| Employed | 14.03 years | 12 years |
| Student | 2.66 years | 1 year |

- Mean difference: **11.37 years**
- Statistical test: Welch's independent samples t-test
- t-statistic: 62.531
- p-value: < 0.001

The results indicate a statistically significant difference in work experience between the two groups.

#### 2. Classification Problem

**Research Question:** Can a developer's experience level be predicted using employment status, education, organization size, and country?

- **Target:** `ExperienceLevel`
- **Features:**
  - `Employment`
  - `Education`
  - `OrgSize`
  - `Country`

#### 3. Logistic Regression

Developed a classification pipeline using:

- `ColumnTransformer`
- `OneHotEncoder(handle_unknown='ignore')`
- `LogisticRegression(max_iter=1000)`

Training configuration:
- 80/20 train-test split
- `random_state=42`
- Stratified sampling

**Model accuracy: 56.24%**

Model performance was evaluated using a classification report and confusion matrix.

#### 4. Random Forest Comparison

Implemented a Random Forest classifier using the same features and train-test split.

Configuration:
- 100 estimators
- `random_state=42`
- `class_weight='balanced'`

**Model accuracy: 52.94%**

#### 5. Model Comparison

| Model | Accuracy |
|---|---:|
| Logistic Regression | 56.24% |
| Random Forest | 52.94% |

Logistic Regression achieved higher overall accuracy on the test set. However, performance varied across experience categories, highlighting the importance of examining class-level precision, recall, and F1-score rather than relying on accuracy alone.

#### 6. Model Limitation

Missing `WorkExp` values were filled using the median (12 years) before creating the `ExperienceLevel` target. Consequently, respondents with originally missing work experience were assigned to the Mid category.

This may have influenced the target distribution and model performance, so the classification results should be interpreted with this limitation in mind.

### Week 4 – Streamlit Dashboard & Interactive Predictions

Developed an interactive dashboard using Streamlit to make the survey analysis accessible and exploratory.

#### 1. Dataset Overview
- Displays total respondents.
- Displays the number of dataset variables.
- Shows the number of experience categories.

#### 2. Interactive Survey Filters
Users can filter survey responses by:
- Country
- Employment status
- Education level

The experience-level distribution chart updates dynamically based on the selected filters.

#### 3. Statistical Findings
Displays the Week 3 grouped statistics and Welch's t-test results.

#### 4. Machine Learning Results
Displays the accuracy comparison between Logistic Regression and Random Forest.

#### 5. Interactive Prediction Feature

Users can enter a developer profile using:
- Employment status
- Education level
- Organization size
- Country

The dashboard uses a Logistic Regression pipeline to predict one of three experience categories:

- Junior
- Mid
- Senior

The application also displays the estimated class probabilities for each category.

The prediction pipeline follows the Week 3 preprocessing and model configuration, including one-hot encoding and the 80/20 stratified train-test split.

## 📁 Project Structure

```text
developer-survey-eda/
│
├── app.py
├── developer_survey_eda.ipynb
├── developer_survey_cleaning.ipynb
├── README.md
│
├── data/
│   └── survey_clean.csv
│
├── survey_results_public.csv
├── survey_results_schema.csv
│
└── .gitignore
```

**Note:** CSV datasets and virtual environment files are excluded from GitHub. Download the original survey data separately and generate `data/survey_clean.csv` by running the Week 2 cleaning notebook.

## ▶️ How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/SandaruNipuna1/developer-survey-eda.git
```

### 2. Navigate to the project directory

```bash
cd developer-survey-eda
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**macOS / Linux:**

```bash
source .venv/bin/activate
```

**Windows:**

```bash
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install pandas numpy matplotlib scikit-learn jupyter streamlit
```

### 5. Download the survey dataset

Download the Stack Overflow Developer Survey 2026 dataset and place the required CSV files in the project root directory:

- `survey_results_public.csv`
- `survey_results_schema.csv`

### 6. Generate the cleaned dataset

Launch Jupyter Notebook:

```bash
jupyter notebook
```

Open and run:

`developer_survey_cleaning.ipynb`

The notebook generates the cleaned dataset:

```text
data/survey_clean.csv
```

### 7. Launch the Streamlit dashboard

After generating the cleaned dataset, run:

```bash
streamlit run app.py
```

The dashboard will open in your browser, usually at:

```text
http://localhost:8501
```

## 📈 Key Learning Outcomes

- Performing exploratory data analysis on real-world survey data.
- Working with large datasets using Pandas and NumPy.
- Handling missing values and categorical variables.
- Applying feature engineering and one-hot encoding.
- Conducting statistical hypothesis testing.
- Building classification pipelines using Scikit-learn.
- Evaluating machine learning models using classification metrics.
- Developing interactive dashboards using Streamlit.
- Integrating machine learning predictions into an application.
- Documenting and sharing an end-to-end Data Science project.

## 👨‍💻 Author

**Sandaru Nipuna**

Data Science Undergraduate | Python & Machine Learning Enthusiast

## 🎓 Internship

**Data Science Virtual Internship – SkillMe**

- Week 1: Exploratory Data Analysis
- Week 2: Data Cleaning & Feature Engineering
- Week 3: Statistical Analysis & Machine Learning
- Week 4: Streamlit Dashboard & Project Documentation

---

⭐ SurveyLens represents my hands-on learning journey in Data Science, from exploring real-world datasets to building an interactive machine learning application.
