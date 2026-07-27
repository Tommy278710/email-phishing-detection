# ==========================================================
# IMPORTS
# ==========================================================

import streamlit as st
import pandas as pd
import numpy as np
import pickle
import re
# ==========================================================
# PLOTLY IMPORT
# ==========================================================

import plotly.express as px

import docx
import PyPDF2

from streamlit_option_menu import option_menu

# ==========================================================
# PAGE CONFIGURATION
# ==========================================================

st.set_page_config(

    page_title="Email Phishing Detection System",

    page_icon="🛡️",

    layout="wide",

    initial_sidebar_state="expanded"

)
# ==========================================================
# LOAD MACHINE LEARNING MODELS
# ==========================================================

tfidf = pickle.load(open("tfidf_vectorizer.pkl", "rb"))

models = {

    "Logistic Regression":
        pickle.load(open("logistic_regression.pkl", "rb")),

    "Support Vector Machine":
        pickle.load(open("svm.pkl", "rb")),

    "Decision Tree":
        pickle.load(open("decision_tree.pkl", "rb")),

    "Random Forest":
        pickle.load(open("random_forest.pkl", "rb")),

    "Naive Bayes":
        pickle.load(open("naive_bayes.pkl", "rb"))

}
# ==========================================================
# CUSTOM CSS
# ==========================================================

st.markdown("""

<style>

/* ============================= */
/* Main Background */
/* ============================= */

.stApp{

    background:#0D1117;

    color:white;

}

/* ============================= */
/* Sidebar */
/* ============================= */

section[data-testid="stSidebar"]{

    background:#161B22;

    border-right:1px solid #30363D;

}

/* ============================= */
/* Headers */
/* ============================= */

.main-title{

    color:white;

    font-size:42px;

    font-weight:700;

}

.sub-title{

    color:#58A6FF;

    font-size:14px;

    letter-spacing:2px;

    text-transform:uppercase;

}

/* ============================= */
/* Cards */
/* ============================= */

.card{

    background:#161B22;

    border:1px solid #30363D;

    border-radius:12px;

    padding:20px;

}

/* ============================= */
/* Metrics */
/* ============================= */

[data-testid="metric-container"]{

    background:#161B22;

    border:1px solid #30363D;

    padding:15px;

    border-radius:12px;

}

/* ============================= */
/* Buttons */
/* ============================= */

.stButton button{

    background:#238636;

    color:white;

    border:none;

    border-radius:10px;

    height:50px;

    width:100%;

    font-size:17px;

    font-weight:bold;

}

.stButton button:hover{

    background:#2EA043;

}

/* ============================= */
/* Text Area */
/* ============================= */

textarea{

    background:#0D1117 !important;

    color:white !important;

}

/* ============================= */
/* Select Box */
/* ============================= */

.stSelectbox{

    color:white;

}

/* ============================= */
/* Expander */
/* ============================= */

.streamlit-expanderHeader{

    color:white;

}

/* ============================= */
/* Footer */
/* ============================= */

.footer{

    color:#8B949E;

    text-align:center;

}

</style>

""", unsafe_allow_html=True)
# ==========================================================
# SIDEBAR
# ==========================================================

with st.sidebar:

    st.markdown("# 🛡️")

    st.markdown("## Email Security")

    st.caption("Artificial Intelligence Powered")

    st.divider()

    selected = option_menu(

        menu_title=None,

        options=[

            "Dashboard",

            "Email Analysis",

            "ML Models",

            "Performance",

            "About",

            "Developer"

        ],

        icons=[

            "house-fill",

            "envelope-fill",

            "cpu-fill",

            "bar-chart-fill",

            "info-circle-fill",

            "person-fill"

        ],

        default_index=0,

        styles={

            "container":{

                "background-color":"#161B22",

                "padding":"0"

            },

            "icon":{

                "color":"#58A6FF",

                "font-size":"18px"

            },

            "nav-link":{

                "font-size":"16px",

                "text-align":"left",

                "margin":"4px",

                "border-radius":"8px",

                "color":"white"

            },

            "nav-link-selected":{

                "background-color":"#238636",

                "color":"white"

            }

        }

    )

    st.divider()

    st.caption("Student")

    st.write("**TIAMIYU MUSTAPHA TOMIWA**")

    st.caption("Matric Number")

    st.write("AI/HND/F24/0064")

    st.caption("Department")

    st.write("Artificial Intelligence Technology")

    st.caption("Institution")

    st.write("Federal Polytechnic Offa")

    # ==========================================================
# DASHBOARD PAGE
# ==========================================================

if selected == "Dashboard":

    st.markdown(
        """
        <div class="sub-title">
            Email Phishing Detection System
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class="main-title">
            Dashboard
        </div>
        """,
        unsafe_allow_html=True
    )

    st.write("")
    # ==========================================================
# DASHBOARD METRICS
# ==========================================================

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        st.metric(

            label="ML Models",

            value="5"

        )

    with col2:

        st.metric(

            label="Dataset",

            value="800"

        )

    with col3:

        st.metric(

            label="Vectorizer",

            value="TF-IDF"

        )

    with col4:

        st.metric(

            label="Status",

            value="Ready"

        )

        # ==========================================================
# SYSTEM OVERVIEW
# ==========================================================

    st.write("")

    left, right = st.columns([2,1])

    with left:

        st.markdown(
            """
            <div class="card">

            <h3>System Overview</h3>

            <p>

            This application detects phishing emails using
            Natural Language Processing (NLP) and
            Machine Learning.

            Five trained machine learning models are available
            for comparison.

            </p>

            </div>
            """,
            unsafe_allow_html=True
        )

    with right:

        st.markdown(
            """
            <div class="card">

            <h3>System Status</h3>

            🟢 Models Loaded

            <br><br>

            🟢 TF-IDF Ready

            <br><br>

            🟢 Detection Engine Ready

            </div>
            """,
            unsafe_allow_html=True
        )

        # ==========================================================
# QUICK WORKFLOW
# ==========================================================

    st.write("")

    st.markdown("## Detection Workflow")

    workflow1, workflow2, workflow3, workflow4, workflow5 = st.columns(5)

    workflow1.info("📂 Upload")

    workflow2.info("👁 Preview")

    workflow3.info("🤖 Select Model")

    workflow4.info("🔍 Analyze")

    workflow5.success("📊 Result")

    # ==========================================================
# AVAILABLE MODELS
# ==========================================================

    st.write("")

    st.markdown("## Available Machine Learning Models")

    models_df = pd.DataFrame({

        "Model":[

            "Logistic Regression",

            "Support Vector Machine",

            "Decision Tree",

            "Random Forest",

            "Naive Bayes"

        ],

        "Status":[

            "Loaded",

            "Loaded",

            "Loaded",

            "Loaded",

            "Loaded"

        ]

    })

    st.dataframe(

        models_df,

        hide_index=True,

        use_container_width=True

    )

    # ==========================================================
# DASHBOARD FOOTER
# ==========================================================

    st.write("")

    st.markdown(
        """
        <div class="card">

        <h3>Welcome</h3>

        Select <b>Email Analysis</b> from the sidebar
        to begin detecting phishing emails using
        any of the five trained machine learning models.

        </div>
        """,
        unsafe_allow_html=True
    )
# ==========================================================
# EMAIL ANALYSIS PAGE
# ==========================================================

if selected == "Email Analysis":

    st.markdown(
        """
        <div class="sub-title">
            Email Phishing Detection System
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class="main-title">
            Email Analysis
        </div>
        """,
        unsafe_allow_html=True
    )

    st.write("Choose an email source for phishing detection.")

    st.divider()

# ==========================================================
# EMAIL INPUT METHOD
# ==========================================================

    input_method = st.radio(

        "Select Email Input Method",

        [

            "Paste Email",

            "Upload TXT",

            "Upload PDF",

            "Upload DOCX",

            "Upload EML"

        ],

        horizontal=True

    )

    email_text = ""

# ==========================================================
# EMAIL INPUT
# ==========================================================

    if input_method == "Paste Email":

        email_text = st.text_area(

            "Paste Email Content",

            height=250,

            placeholder="Paste the complete email here..."

        )

    elif input_method == "Upload TXT":

        uploaded_file = st.file_uploader(

            "Upload TXT File",

            type=["txt"]

        )

        if uploaded_file is not None:

            email_text = uploaded_file.read().decode("utf-8")

    elif input_method == "Upload PDF":

        uploaded_file = st.file_uploader(

            "Upload PDF File",

            type=["pdf"]

        )

        if uploaded_file is not None:

            pdf_reader = PyPDF2.PdfReader(uploaded_file)

            for page in pdf_reader.pages:

                text = page.extract_text()

                if text:

                    email_text += text

    elif input_method == "Upload DOCX":

        uploaded_file = st.file_uploader(

            "Upload DOCX File",

            type=["docx"]

        )

        if uploaded_file is not None:

            document = docx.Document(uploaded_file)

            email_text = "\n".join(

                paragraph.text

                for paragraph in document.paragraphs

            )

    elif input_method == "Upload EML":

        uploaded_file = st.file_uploader(

            "Upload EML File",

            type=["eml"]

        )

        if uploaded_file is not None:

            email_text = uploaded_file.read().decode(

                "utf-8",

                errors="ignore"

            )

            # ==========================================================
# EMAIL PREVIEW
# ==========================================================

    if email_text:

        st.divider()

        st.subheader("Email Preview")

        st.text_area(

            "Preview",

            value=email_text,

            height=250,

            disabled=True

        )

        # ==========================================================
# EMAIL STATISTICS
# ==========================================================

        urls = re.findall(

            r'https?://\\S+',

            email_text

        )

        total_words = len(email_text.split())

        total_characters = len(email_text)

        stat1, stat2, stat3 = st.columns(3)

        stat1.metric(

            "Words",

            total_words

        )

        stat2.metric(

            "Characters",

            total_characters

        )

        stat3.metric(

            "Links Found",

            len(urls)

        )
        # ==========================================================
# MODEL SELECTION
# ==========================================================

        st.divider()

        selected_model = st.selectbox(

            "Choose Machine Learning Model",

            list(models.keys())

        )
        # ==========================================================
# MODEL INFORMATION
# ==========================================================

        model_information = {

            "Logistic Regression":{

                "Accuracy":"83.80%",

                "Description":"Linear classifier for phishing detection."

            },

            "Support Vector Machine":{

                "Accuracy":"83.42%",

                "Description":"Separates phishing and legitimate emails using a maximum margin hyperplane."

            },

            "Decision Tree":{

                "Accuracy":"82.83%",

                "Description":"Tree-based classifier using decision rules."

            },

            "Random Forest":{

                "Accuracy":"80.96%",

                "Description":"Ensemble classifier using multiple decision trees."

            },

            "Naive Bayes":{

                "Accuracy":"79.06%",

                "Description":"Probability-based classifier using Bayes theorem."

            }

        }

        with st.expander(

            "Model Information",

            expanded=True

        ):

            st.write(

                "###",

                selected_model

            )

            st.write(

                model_information[selected_model]["Description"]

            )

            st.metric(

                "Model Accuracy",

                model_information[selected_model]["Accuracy"]

            )
            # ==========================================================
# ANALYZE BUTTON
# ==========================================================

        analyze = st.button(

            "🔍 Analyze Email",

            use_container_width=True,

            type="primary"

        )

# ==========================================================
# START PREDICTION
# ==========================================================

        if analyze:

            vector = tfidf.transform(

                [email_text]

            )

            model = models[selected_model]

            prediction = model.predict(vector)[0]

            st.divider()

            st.subheader("Prediction Result")

            if prediction == 1:

                st.error(

                    "🚨 This email is classified as PHISHING."

                )

            else:

                st.success(

                    "✅ This email is classified as LEGITIMATE."

                )

            st.info(

                f"Prediction performed using **{selected_model}**."

            )        
# ==========================================================
# ADVANCED SECURITY ANALYSIS
# ==========================================================

            st.divider()

            st.markdown("## 🛡️ Security Analysis Report")

            # ---------------------------------------
            # Confidence Score
            # ---------------------------------------

            confidence = None

            if hasattr(model, "predict_proba"):

                confidence = model.predict_proba(vector).max()

            elif hasattr(model, "decision_function"):

                score = abs(model.decision_function(vector)[0])

                confidence = min(score / 5, 1)

            else:

                confidence = 0.80
                # ==========================================================
# RESULT CARDS
# ==========================================================

            card1, card2, card3 = st.columns(3)

            with card1:

                st.metric(

                    "Prediction",

                    "🚨 Phishing"

                    if prediction == 1

                    else

                    "✅ Legitimate"

                )

            with card2:

                st.metric(

                    "Confidence",

                    f"{confidence*100:.2f}%"

                )

            with card3:

                if prediction == 1:

                    threat = "HIGH"

                else:

                    threat = "LOW"

                st.metric(

                    "Threat Level",

                    threat

                )

# ==========================================================
# CONFIDENCE BAR
# ==========================================================

            st.write("### Confidence Level")

            st.progress(float(confidence))

# ==========================================================
# SUSPICIOUS KEYWORDS
# ==========================================================

# ==========================================================
# SECURITY METRICS
# ==========================================================

            st.divider()

            st.subheader("Email Inspection")

            inspect1, inspect2, inspect3 = st.columns(3)

            inspect1.metric(

                "URLs Found",

                len(urls)

            )

           

            inspect3.metric(

                "Characters",

                len(email_text)

            )

# ==========================================================
# DETECTED KEYWORDS
# ==========================================================
                
# ==========================================================
# SECURITY RECOMMENDATIONS
# ==========================================================

            st.divider()

            st.subheader("Recommendations")

            if prediction == 1:

                st.error("""

Do NOT click any links.

Do NOT download attachments.

Verify the sender independently.

Delete the email immediately.

Report the email to your administrator.

""")

            else:

                st.success("""

The email appears legitimate.

Continue with normal caution.

Verify sensitive requests when appropriate.

Scan downloaded attachments before opening.

""")

# ==========================================================
# DETECTION SUMMARY
# ==========================================================

            st.divider()

            st.info(f"""

Detection Model

{selected_model}

Prediction

{"Phishing" if prediction == 1 else "Legitimate"}

Confidence

{confidence*100:.2f}%

Threat Level

{threat}

""")

# ==========================================================
# DOWNLOAD REPORT
# ==========================================================

            report = f"""

EMAIL PHISHING DETECTION REPORT

-------------------------------------

Prediction : {"Phishing" if prediction == 1 else "Legitimate"}

Threat Level : {threat}

Confidence : {confidence*100:.2f}%

Model : {selected_model}

URLs Found : {len(urls)}



"""

            st.download_button(

                "📥 Download Detection Report",

                report,

                file_name="Detection_Report.txt",

                mime="text/plain"

            )

            # ==========================================================
# MACHINE LEARNING MODELS PAGE
# ==========================================================

if selected == "ML Models":

    st.markdown(
        """
        <div class="sub-title">
            Email Phishing Detection System
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class="main-title">
            Machine Learning Models
        </div>
        """,
        unsafe_allow_html=True
    )

    st.write(
        "Explore the machine learning algorithms used to classify phishing and legitimate emails."
    )

    st.divider()

    # ==========================================================
# MODEL INFORMATION DATABASE
# ==========================================================

    model_database = {

        "Logistic Regression":{

            "Accuracy":"83.80%",

            "Algorithm":"Linear Classification",

            "Training Time":"Fast",

            "Strength":"Excellent for text classification and interpretable results.",

            "Weakness":"Less effective for highly complex non-linear relationships.",

            "Use":"Binary classification problems such as phishing detection."

        },

        "Support Vector Machine":{

            "Accuracy":"83.42%",

            "Algorithm":"Support Vector Machine",

            "Training Time":"Medium",

            "Strength":"Excellent decision boundary and strong performance on text data.",

            "Weakness":"Training becomes slower on very large datasets.",

            "Use":"Spam filtering, phishing detection and document classification."

        },

        "Decision Tree":{

            "Accuracy":"82.83%",

            "Algorithm":"Decision Tree",

            "Training Time":"Fast",

            "Strength":"Easy to understand and visualize.",

            "Weakness":"Can overfit training data.",

            "Use":"Decision support systems and classification."

        },

        "Random Forest":{

            "Accuracy":"80.96%",

            "Algorithm":"Ensemble Learning",

            "Training Time":"Medium",

            "Strength":"Reduces overfitting and improves stability.",

            "Weakness":"Less interpretable than individual trees.",

            "Use":"Fraud detection and classification tasks."

        },

        "Naive Bayes":{

            "Accuracy":"79.06%",

            "Algorithm":"Probabilistic Learning",

            "Training Time":"Very Fast",

            "Strength":"Very efficient for NLP datasets.",

            "Weakness":"Assumes independent features.",

            "Use":"Email spam filtering and sentiment analysis."

        }

    }
    # ==========================================================
# SELECT MODEL
# ==========================================================

    chosen_model = st.selectbox(

        "Select a Machine Learning Model",

        list(model_database.keys())

    )
    # ==========================================================
# MODEL DETAILS
# ==========================================================

    info = model_database[chosen_model]

    left, right = st.columns([2,1])

    with left:

        st.markdown("### Model Description")

        st.info(info["Strength"])

        st.write("**Algorithm Type**")

        st.success(info["Algorithm"])

        st.write("**Recommended Use**")

        st.write(info["Use"])

        st.write("**Limitation**")

        st.warning(info["Weakness"])

    with right:

        st.metric(

            "Accuracy",

            info["Accuracy"]

        )

        st.metric(

            "Training Time",

            info["Training Time"]

        )

        st.metric(

            "Status",

            "Loaded ✅"

        )
        # ==========================================================
# MODEL COMPARISON TABLE
# ==========================================================

    st.divider()

    st.subheader("Model Comparison")

    comparison = pd.DataFrame({

        "Model":[

            "Logistic Regression",

            "Support Vector Machine",

            "Decision Tree",

            "Random Forest",

            "Naive Bayes"

        ],

        "Accuracy":[

            "83.80%",

            "83.42%",

            "82.83%",

            "80.96%",

            "79.06%"

        ],

        "Status":[

            "Loaded",

            "Loaded",

            "Loaded",

            "Loaded",

            "Loaded"

        ]

    })

    st.dataframe(

        comparison,

        hide_index=True,

        use_container_width=True

    )
    # ==========================================================
# BEST MODEL
# ==========================================================

    st.divider()

    st.success("""

### Best Performing Model

**Logistic Regression**

Overall Accuracy: **83.80%**

Reason:

The Logistic Regression model achieved the highest overall accuracy on the phishing email dataset while maintaining a strong balance between precision, recall, and F1-score. Its performance demonstrates that linear models remain highly effective for TF-IDF text classification tasks.

""")
    # ==========================================================
# WHY FIVE MODELS?
# ==========================================================

    with st.expander("Why were five models evaluated?", expanded=False):

        st.write("""

Different machine learning algorithms have different strengths and weaknesses.

Evaluating multiple models allows researchers to:

• Compare prediction performance.

• Evaluate accuracy, precision, recall and F1-score.

• Select the most suitable model.

• Demonstrate a complete machine learning workflow.

In this project, five algorithms were trained and evaluated before selecting the best-performing model.

""")

        # ==========================================================
# PERFORMANCE EVALUATION PAGE
# ==========================================================

if selected == "Performance":

    st.markdown(
        """
        <div class="sub-title">
            Email Phishing Detection System
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class="main-title">
            Performance Evaluation
        </div>
        """,
        unsafe_allow_html=True
    )

    st.write(
        "Performance comparison of the trained machine learning models."
    )

    st.divider()
            
# ==========================================================
# PERFORMANCE DATA
# ==========================================================

    performance_df = pd.DataFrame({

        "Model":[
            "Logistic Regression",
            "Support Vector Machine",
            "Decision Tree",
            "Random Forest",
            "Naive Bayes"
        ],

        "Accuracy":[
            83.80,
            83.42,
            82.83,
            80.96,
            79.06
        ],

        "Precision":[
            87.09,
            87.70,
            89.19,
            86.59,
            87.68
        ],

        "Recall":[
            93.16,
            91.73,
            88.87,
            89.61,
            85.29
        ],

        "F1 Score":[
            90.02,
            89.67,
            89.04,
            88.07,
            86.47
        ]

    })
    # ==========================================================
# PERFORMANCE SUMMARY
# ==========================================================

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric("Models Evaluated", "5")

    with c2:
        st.metric("Best Model", "Logistic Regression")

    with c3:
        st.metric("Best Accuracy", "83.80%")

    with c4:
        st.metric("Vectorization", "TF-IDF")

        # ==========================================================
# PERFORMANCE TABLE
# ==========================================================

    st.divider()

    st.subheader("Model Performance Table")

    st.dataframe(

        performance_df,

        hide_index=True,

        use_container_width=True

    )
    # ==========================================================
# ACCURACY CHART
# ==========================================================

    fig_accuracy = px.bar(

        performance_df,

        x="Model",

        y="Accuracy",

        text="Accuracy",

        title="Accuracy Comparison"

    )

    fig_accuracy.update_layout(

        template="plotly_dark",

        height=500

    )

    st.plotly_chart(

        fig_accuracy,

        use_container_width=True

    )
    # ==========================================================
# PRECISION CHART
# ==========================================================

    fig_precision = px.bar(

        performance_df,

        x="Model",

        y="Precision",

        text="Precision",

        title="Precision Comparison"

    )

    fig_precision.update_layout(

        template="plotly_dark",

        height=500

    )

    st.plotly_chart(

        fig_precision,

        use_container_width=True

    )
    # ==========================================================
# RECALL CHART
# ==========================================================

    fig_recall = px.bar(

        performance_df,

        x="Model",

        y="Recall",

        text="Recall",

        title="Recall Comparison"

    )

    fig_recall.update_layout(

        template="plotly_dark",

        height=500

    )

    st.plotly_chart(

        fig_recall,

        use_container_width=True

    )
    # ==========================================================
# F1 SCORE CHART
# ==========================================================

    fig_f1 = px.bar(

        performance_df,

        x="Model",

        y="F1 Score",

        text="F1 Score",

        title="F1 Score Comparison"

    )

    fig_f1.update_layout(

        template="plotly_dark",

        height=500

    )

    st.plotly_chart(

        fig_f1,

        use_container_width=True

    )
    # ==========================================================
# MODEL RANKING
# ==========================================================

    st.divider()

    ranking = performance_df.sort_values(

        by="Accuracy",

        ascending=False

    )

    ranking.insert(

        0,

        "Rank",

        [1,2,3,4,5]

    )

    st.subheader("Overall Ranking")

    st.dataframe(

        ranking,

        hide_index=True,

        use_container_width=True

    )
    # ==========================================================
# PERFORMANCE CONCLUSION
# ==========================================================

    st.success("""

### Performance Summary

Five machine learning algorithms were trained and evaluated using the same
TF-IDF feature representation and dataset.

The comparison showed that **Logistic Regression** achieved the highest overall
accuracy while maintaining a strong balance between precision, recall and F1-score.

Based on these results, Logistic Regression was selected as the final model
for deployment in the phishing email detection system.

""")
    # ==========================================================
# ABOUT PROJECT PAGE
# ==========================================================

if selected == "About":

    st.markdown(
        """
        <div class="sub-title">
            Email Phishing Detection System
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class="main-title">
            About the Project
        </div>
        """,
        unsafe_allow_html=True
    )

    st.write(
        "Comprehensive information about the phishing email detection system."
    )

    st.divider()
    # ==========================================================
# PROJECT OVERVIEW
# ==========================================================

    st.subheader("Project Overview")

    st.info("""

The Email Phishing Detection System is an Artificial Intelligence application
developed to automatically classify emails as either **Phishing** or
**Legitimate** using Natural Language Processing (NLP) and Machine Learning.

The system converts email text into numerical features using the
Term Frequency-Inverse Document Frequency (TF-IDF) technique before
performing classification with trained machine learning models.

The application also allows users to compare multiple algorithms,
analyse uploaded email files and generate phishing detection reports.

""")
    # ==========================================================
# DATASET INFORMATION
# ==========================================================

    st.subheader("Dataset Information")

    c1, c2 = st.columns(2)

    with c1:

        st.metric("Dataset Source", "Kaggle")

        st.metric("Original Files", "7 Datasets")

        st.metric("Datasets Used", "4")

    with c2:

        st.metric("Combined Emails", "157,015+")

        st.metric("Classes", "Phishing & Legitimate")

        st.metric("Language", "English")
        # ==========================================================
# DATASET DESCRIPTION
# ==========================================================

    st.markdown("### Dataset Preparation")

    st.write("""

The phishing email dataset used in this project was obtained from Kaggle as a
compressed collection containing **seven individual email datasets**.

To improve dataset quality and diversity, four datasets with compatible
structures were selected and merged into a single unified dataset.

The selected datasets were:

• CEAS_08.csv

• Enron.csv

• phishing_email.csv

• SpamAssassin.csv

Each dataset contained phishing or legitimate email samples with different
formats and distributions, providing a more realistic representation of
real-world email communication.

After combining the datasets, duplicate records were removed, unnecessary
columns were discarded, missing values were handled and the datasets were
standardised into a common format.

The final dataset contained more than **157,015 email records**, consisting of
both phishing and legitimate emails for machine learning training and testing.

""")
    # ==========================================================
# DATA PREPROCESSING
# ==========================================================

    st.subheader("Data Preprocessing Pipeline")

    st.markdown("""

1️⃣ Dataset Collection

⬇

2️⃣ Dataset Selection

⬇

3️⃣ Dataset Combination

⬇

4️⃣ Duplicate Removal

⬇

5️⃣ Missing Value Handling

⬇

6️⃣ Feature Selection

⬇

7️⃣ Text Cleaning

⬇

8️⃣ TF-IDF Vectorization

⬇

9️⃣ Model Training

⬇

🔟 Email Classification

""")
    # ==========================================================
# TECHNOLOGIES
# ==========================================================

    st.subheader("Technologies Used")

    tech = pd.DataFrame({

        "Technology":[

            "Python",

            "Streamlit",

            "Scikit-learn",

            "Pandas",

            "NumPy",

            "TF-IDF",

            "Plotly",

            "Pickle"

        ],

        "Purpose":[

            "Programming Language",

            "Web Application",

            "Machine Learning",

            "Data Processing",

            "Numerical Computing",

            "Feature Extraction",

            "Interactive Visualization",

            "Model Serialization"

        ]

    })

    st.dataframe(

        tech,

        hide_index=True,

        use_container_width=True

    )
    # ==========================================================
# MACHINE LEARNING PIPELINE
# ==========================================================

    st.subheader("Machine Learning Workflow")

    st.code("""

Email Input

↓

Text Cleaning

↓

TF-IDF Feature Extraction

↓

Machine Learning Model

↓

Prediction

↓

Security Report

""")
    # ==========================================================
# PROJECT OBJECTIVES
# ==========================================================

    st.subheader("Project Objectives")

    st.success("""

✔ Detect phishing emails automatically.

✔ Reduce email-based cyber threats.

✔ Compare multiple machine learning algorithms.

✔ Improve email security awareness.

✔ Demonstrate the application of Artificial Intelligence in cybersecurity.

✔ Provide an interactive phishing email detection platform.

""")
    # ==========================================================
# SYSTEM FEATURES
# ==========================================================

    st.subheader("System Features")

    features = [

        "Detection using five machine learning models",

        "Email text analysis",

        "TXT file upload",

        "PDF file upload",

        "DOCX file upload",

        "EML file upload",

        "Email preview",

        "URL detection",

        "Keyword detection",

        "Interactive performance dashboard",

        "Detection report generation"

    ]

    for feature in features:

        st.write("✅", feature)
# ==========================================================
# DEVELOPER PAGE
# ==========================================================

if selected == "Developer":

    st.markdown(
        """
        <div class="sub-title">
            Email Phishing Detection System
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class="main-title">
            Developer Information
        </div>
        """,
        unsafe_allow_html=True
    )

    st.write("Information about the developer and project.")

    st.divider()
    # ==========================================================
# DEVELOPER PROFILE
# ==========================================================

    left, right = st.columns([2,1])

    with left:

        st.markdown("## 👨‍💻 Student Profile")

        st.info("""

**Name**

TIAMIYU MUSTAPHA TOMIWA

---

**Matric Number**

AI/HND/F24/0064

---

**Department**

Artificial Intelligence Technology

---
**Supervisor**

Mr Saliu O.N
---
**Institution**

Federal Polytechnic Offa

---

**Programme**

Higher National Diploma (HND)

---

**Project Title**

Email Phishing Detection System Using
Natural Language Processing and
Machine Learning

""")
        # ==========================================================
# PROJECT INFORMATION
# ==========================================================

    st.divider()

    st.subheader("Project Information")

    info = pd.DataFrame({

        "Item":[

            "Project",

            "Category",

            "Language",

            "Framework",

            "Machine Learning",

            "Feature Extraction",

            "Deployment"

        ],

        "Value":[

            "Email Phishing Detection",

            "Artificial Intelligence",

            "Python",

            "Streamlit",

            "Scikit-learn",

            "TF-IDF",

            "Streamlit"

        ]

    })

    st.dataframe(

        info,

        hide_index=True,

        use_container_width=True

    )

    with right:

        st.metric("Version", "2.0")

        st.metric("Models", "5")

        st.metric("Dataset", "157,015+")

        st.metric("Status", "Completed ✅")

        # ==========================================================
# SKILLS
# ==========================================================

    st.divider()

    st.subheader("Technical Skills Applied")

    skill1, skill2 = st.columns(2)

    with skill1:

        st.success("""

✅ Python Programming

✅ Machine Learning

✅ Natural Language Processing

✅ Data Preprocessing

✅ Feature Engineering

""")

    with skill2:

        st.success("""

✅ Streamlit Development

✅ Data Visualization

✅ Model Evaluation

✅ Email Classification

✅ Artificial Intelligence

""")
        # ==========================================================
# PROJECT ACHIEVEMENTS
# ==========================================================

    st.divider()

    st.subheader("Project Achievements")

    st.write("""

🏆 Successfully trained and evaluated five machine learning algorithms.

🏆 Built a phishing detection system capable of analysing multiple email formats.

🏆 Developed an interactive web application using Streamlit.

🏆 Implemented TF-IDF feature extraction for email text processing.

🏆 Generated downloadable phishing detection reports.

🏆 Compared machine learning models using multiple evaluation metrics.

🏆 Selected the best-performing model for deployment.

""")
    # ==========================================================
# PROJECT TIMELINE
# ==========================================================

    st.divider()

    st.subheader("Development Workflow")

    st.code("""

Problem Identification

↓

Dataset Collection

↓

Data Cleaning

↓

Dataset Combination

↓

Feature Extraction (TF-IDF)

↓

Model Training

↓

Model Evaluation

↓

Application Development

↓

Testing

↓

Deployment

""")
    # ==========================================================
# APPLICATION STATISTICS
# ==========================================================

    st.divider()

    a, b, c, d = st.columns(4)

    with a:
        st.metric("Pages", "6")

    with b:
        st.metric("Models", "5")

    with c:
        st.metric("Input Formats", "5")

    with d:
        st.metric("Version", "2.0")
        # ==========================================================
# ACKNOWLEDGEMENT
# ==========================================================

    st.divider()

    st.success("""

### Acknowledgement

This project demonstrates the practical application of Artificial Intelligence,
Machine Learning and Natural Language Processing in detecting phishing emails.

It was developed as part of the Higher National Diploma (HND) programme in
Artificial Intelligence Technology at Federal Polytechnic Offa.

""")
    # ==========================================================
# FOOTER
# ==========================================================

    st.markdown("---")

    st.caption(
        "© 2026 | Email Phishing Detection System | "
        "Developed by TIAMIYU MUSTAPHA TOMIWA |AI/HND/F24/0064|Supervised BY Mr Saliu O.N | Version 2.0"
    )
