
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="SurveyLens | Developer Survey Explorer",
    page_icon="📊",
    layout="wide"
)

# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

@st.cache_data
def load_data():
    return pd.read_csv("data/survey_clean.csv", low_memory=False)

df = load_data()

# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.title("📊 SurveyLens")
st.subheader("Public Survey & Opinion Data Explorer")

st.write(
    "Explore developer survey responses, compare respondent groups, "
    "and discover patterns in professional experience."
)

st.divider()

# --------------------------------------------------
# DATASET OVERVIEW
# --------------------------------------------------

st.header("Dataset Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Respondents", f"{len(df):,}")

with col2:
    st.metric("Total Variables", f"{df.shape[1]:,}")

with col3:
    st.metric(
        "Experience Categories",
        df["ExperienceLevel"].nunique()
    )

st.divider()

# --------------------------------------------------
# INTERACTIVE FILTERS
# --------------------------------------------------

st.header("Explore the Survey")

col1, col2, col3 = st.columns(3)

with col1:
    countries = sorted(df["Country"].dropna().unique())
    selected_countries = st.multiselect(
        "Select Countries",
        countries,
        default=["United States of America", "India", "Germany"]
        if all(c in countries for c in [
            "United States of America", "India", "Germany"
        ])
        else countries[:3]
    )

with col2:
    employments = sorted(df["Employment"].dropna().unique())
    selected_employment = st.multiselect(
        "Select Employment Types",
        employments,
        default=employments
    )

with col3:
    education_levels = sorted(df["Education"].dropna().unique())
    selected_education = st.multiselect(
        "Select Education Levels",
        education_levels,
        default=education_levels
    )

# Apply filters
filtered_df = df[
    df["Country"].isin(selected_countries)
    & df["Employment"].isin(selected_employment)
    & df["Education"].isin(selected_education)
]

st.metric("Filtered Respondents", f"{len(filtered_df):,}")

# --------------------------------------------------
# EXPERIENCE DISTRIBUTION
# --------------------------------------------------

st.subheader("Experience Level Distribution")

if not filtered_df.empty:
    experience_counts = (
        filtered_df["ExperienceLevel"]
        .value_counts()
        .reindex(["Junior", "Mid", "Senior"], fill_value=0)
    )

    fig, ax = plt.subplots(figsize=(8, 4))

    experience_counts.plot(
        kind="bar",
        ax=ax
    )

    ax.set_title("Developer Experience Levels")
    ax.set_xlabel("Experience Level")
    ax.set_ylabel("Number of Respondents")
    ax.tick_params(axis="x", rotation=0)

    st.pyplot(fig)
    plt.close(fig)

    st.dataframe(
        experience_counts.rename("Respondents").to_frame(),
        use_container_width=True
    )
else:
    st.warning("No respondents match the selected filters.")

st.divider()

# --------------------------------------------------
# WEEK 3 STATISTICAL FINDINGS
# --------------------------------------------------

st.header("Week 3: Statistical Analysis")

st.write(
    "The grouped comparison between employed and student respondents "
    "showed a difference in professional work experience."
)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Employed Mean Experience", "14.03 years")

with col2:
    st.metric("Student Mean Experience", "2.66 years")

with col3:
    st.metric("Mean Difference", "11.37 years")

st.write("Welch's t-test: t = 62.531, p < 0.001")

st.divider()

# --------------------------------------------------
# WEEK 3 MODEL PERFORMANCE
# --------------------------------------------------

st.header("Week 3: Machine Learning Results")

col1, col2 = st.columns(2)

with col1:
    st.metric("Logistic Regression Accuracy", "56.24%")

with col2:
    st.metric("Random Forest Accuracy", "52.94%")

st.caption(
    "Logistic Regression performed better in overall accuracy "
    "on the same train-test split."
)

st.info(
    "Model limitation: Missing WorkExp values were filled using "
    "the median (12 years) before creating ExperienceLevel. "
    "This may have influenced the target distribution and model results."
)


# --------------------------------------------------
# INTERACTIVE EXPERIENCE LEVEL PREDICTION
# --------------------------------------------------

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression

st.divider()

st.header("🔮 Predict Developer Experience Level")

st.write(
    "Select a developer profile to predict their experience category "
    "using the Week 3 Logistic Regression model."
)

features = ["Employment", "Education", "OrgSize", "Country"]
target = "ExperienceLevel"


@st.cache_resource
def train_prediction_model():
    X = df[features]
    y = df[target]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    preprocessor = ColumnTransformer(
        transformers=[
            (
                "categorical",
                OneHotEncoder(handle_unknown="ignore"),
                features
            )
        ]
    )

    model = Pipeline(
        steps=[
            ("preprocessor", preprocessor),
            ("classifier", LogisticRegression(max_iter=1000))
        ]
    )

    model.fit(X_train, y_train)

    return model


model = train_prediction_model()

with st.form("prediction_form"):

    employment = st.selectbox(
        "Employment Status",
        sorted(df["Employment"].unique())
    )

    education = st.selectbox(
        "Education Level",
        sorted(df["Education"].unique())
    )

    org_size = st.selectbox(
        "Organization Size",
        sorted(df["OrgSize"].unique())
    )

    country = st.selectbox(
        "Country",
        sorted(df["Country"].unique())
    )

    submitted = st.form_submit_button(
        "Predict Experience Level",
        use_container_width=True
    )


if submitted:

    input_data = pd.DataFrame(
        [[employment, education, org_size, country]],
        columns=features
    )

    prediction = model.predict(input_data)[0]

    probabilities = model.predict_proba(input_data)[0]

    st.success(f"Predicted Experience Level: {prediction}")

    st.subheader("Prediction Probabilities")

    probability_df = pd.DataFrame({
        "Experience Level": model.classes_,
        "Probability": probabilities
    })

    probability_df["Probability"] *= 100

    st.bar_chart(
        probability_df.set_index("Experience Level")
    )

    st.caption(
        "These probabilities represent the model's estimated "
        "class probabilities, not guaranteed outcomes."
    )
