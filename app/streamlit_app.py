
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

import streamlit as st

from graph.graph import graph
from graph.nodes import SCHEMA
from database.upload_data import (
    load_csv_to_database,
    get_uploaded_schema
)


# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="AI Data Analyst",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="auto"
)


# ==================================================
# CUSTOM CSS
# ==================================================

st.markdown(
    """
<style>

/* ================================================
   GLOBAL THEME
   ================================================ */

.stApp {
    background: #F7F9FC;
    color: #1D2939;
}

.block-container {
    width: 100%;
    max-width: 1250px;
    padding: 2rem 2rem 3rem;
}

/* Hide Streamlit settings menu */
span[data-testid="stMainMenu"] {
    visibility: hidden;
}


/* ================================================
   HEADER
   ================================================ */

.app-title {
    color: #0B1F3A;
    font-size: 2.3rem;
    font-weight: 750;
    line-height: 1.2;
    margin-bottom: 0.3rem;
}

.app-tagline {
    color: #2563EB;
    font-size: 1.2rem;
    font-weight: 650;
    margin-bottom: 0.5rem;
}

.app-subtitle {
    color: #475467;
    font-size: 0.95rem;
    line-height: 1.6;
    margin-bottom: 2rem;
}


/* ================================================
   SECTION TITLES
   ================================================ */

.section-title {
    color: #1D2939;
    font-size: 1.15rem;
    font-weight: 700;
    margin: 1.5rem 0 0.8rem;
}


/* ================================================
   ANSWER LABEL
   ================================================ */

.answer-label {
    color: #475467;
    font-size: 0.8rem;
    font-weight: 700;
    letter-spacing: 0.05em;
    margin: 1.5rem 0 0.5rem;
    text-transform: uppercase;
}


/* ================================================
   SIDEBAR
   ================================================ */

section[data-testid="stSidebar"] {
    background: #FFFFFF;
    border-right: 1px solid #E4E7EC;
}

section[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
section[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] h1,
section[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] h2,
section[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] h3,
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] small {
    color: #1D2939;
}


/* ================================================
   BUTTONS
   ================================================ */

.stButton > button {
    background: #0B1F3A;
    border: 1px solid #0B1F3A;
    border-radius: 9px;
    color: #FFFFFF !important;
    font-weight: 650;
    min-height: 44px;
}

.stButton > button:hover {
    background: #2563EB;
    border-color: #2563EB;
    color: #FFFFFF !important;
}

.stButton > button:focus {
    color: #FFFFFF !important;
}


/* ================================================
   TEXT AREA
   ================================================ */

div[data-testid="stTextArea"] textarea {
    background: #FFFFFF;
    border: 1px solid #D0D5DD;
    border-radius: 10px;
    color: #1D2939;
    font-size: 16px;
}

div[data-testid="stTextArea"] textarea:focus {
    border-color: #2563EB;
    box-shadow: 0 0 0 1px #2563EB;
}


/* ================================================
   METRICS
   ================================================ */

div[data-testid="stMetric"] {
    background: #FFFFFF;
    border: 1px solid #E4E7EC;
    border-radius: 12px;
    padding: 1rem;
}


/* ================================================
   DATAFRAME
   ================================================ */

[data-testid="stDataFrame"] {
    max-width: 100%;
    border: 1px solid #E4E7EC;
    border-radius: 10px;
}


/* ================================================
   CHARTS
   ================================================ */

.stPlotlyChart {
    width: 100%;
}


/* ================================================
   TABLET RESPONSIVENESS
   ================================================ */

@media screen and (max-width: 1024px) {

    .block-container {
        padding-left: 1.5rem;
        padding-right: 1.5rem;
    }

}


/* ================================================
   MOBILE RESPONSIVENESS
   ================================================ */

@media screen and (max-width: 768px) {

    /* Main container */

    .block-container {
        max-width: 100% !important;
        padding: 1rem 0.9rem 2rem !important;
    }


    /* Header */

    .app-title {
        font-size: 1.8rem;
        line-height: 1.2;
    }

    .app-tagline {
        font-size: 1.05rem;
    }

    .app-subtitle {
        font-size: 0.9rem;
        line-height: 1.5;
        margin-bottom: 1.25rem;
    }


    /* Section headings */

    .section-title {
        font-size: 1.05rem;
        margin-top: 1.1rem;
    }

    .answer-label {
        margin-top: 1rem;
    }


    /* Text area */

    div[data-testid="stTextArea"] textarea {
        font-size: 16px;
    }


    /* Buttons */

    .stButton > button {
        width: 100%;
        min-height: 46px;
    }


    /* Metrics */

    div[data-testid="stMetric"] {
        padding: 0.8rem;
    }


    /* Tables */

    [data-testid="stDataFrame"] {
        width: 100%;
        overflow-x: auto;
    }

}

</style>
""",
    unsafe_allow_html=True
)


# ==================================================
# HEADER
# ==================================================

st.markdown(
    """
<div class="app-title">
    AI Data Analyst
</div>

<div class="app-tagline">
    Ask. Analyze. Understand.
</div>

<div class="app-subtitle">
    An intelligent data analysis agent that converts
    natural-language questions into SQL and actionable insights.
</div>
""",
    unsafe_allow_html=True
)


# ==================================================
# DEFAULT DATABASE
# ==================================================

db_path = "database/olist.db"
schema = SCHEMA


# ==================================================
# SIDEBAR
# ==================================================

with st.sidebar:

    st.markdown("## Dataset")

    uploaded_file = st.file_uploader(
        "Upload a CSV file",
        type=["csv"],
        help="Upload any CSV dataset."
    )

    if uploaded_file is not None:

        try:

            uploaded_db_path = load_csv_to_database(
                uploaded_file
            )

            db_path = str(
                Path(uploaded_db_path).resolve()
            )

            schema = get_uploaded_schema()

            st.success(
                f"{uploaded_file.name} loaded"
            )

            # ------------------------------------------
            # Dataset information
            # ------------------------------------------

            schema_lines = schema.splitlines()

            column_count = sum(
                1
                for line in schema_lines
                if line.strip().startswith("- ")
            )

            st.caption(
                f"{column_count} columns • Dataset ready"
            )

            # ------------------------------------------
            # Dataset columns
            # ------------------------------------------

            with st.expander("View columns"):

                st.code(
                    schema,
                    language="text"
                )

        except Exception as e:

            st.error(
                "Could not load the CSV."
            )

            with st.expander("Technical details"):

                st.write(
                    f"{type(e).__name__}: {str(e)}"
                )

    else:

        st.caption(
            "Upload a CSV to analyze your own data."
        )

    st.divider()

    # ----------------------------------------------
    # Example questions
    # ----------------------------------------------

    st.markdown("### Try asking")

    st.caption(
        "What is the total revenue?"
    )

    st.caption(
        "What is the average quantity sold?"
    )

    st.caption(
        "Show the top 5 products by revenue."
    )

    st.caption(
        "Show the relationship between quantity sold and profit."
    )


# ==================================================
# QUESTION AREA
# ==================================================

st.markdown(
    '<div class="section-title">Ask your data</div>',
    unsafe_allow_html=True
)

question = st.text_area(
    "",
    placeholder=(
        "Example: Show the top 5 products by net revenue."
    ),
    height=90,
    label_visibility="collapsed"
)


# ==================================================
# ANALYZE BUTTON
# ==================================================

analyze_clicked = st.button(
    "Analyze Data",
    type="primary"
)


# ==================================================
# RUN ANALYSIS
# ==================================================

if analyze_clicked:

    # ----------------------------------------------
    # Empty question
    # ----------------------------------------------

    if not question.strip():

        st.warning(
            "Please enter a question first."
        )

        st.stop()


    # ----------------------------------------------
    # Run LangGraph
    # ----------------------------------------------

    with st.spinner(
        "Analyzing your data..."
    ):

        initial_state = {
            "question": question,
            "schema": schema,
            "db_path": db_path,
            "retry_count": 0
        }

        try:

            result = graph.invoke(
                initial_state
            )

        except Exception as e:

            st.error(
                "Something went wrong while analyzing the data."
            )

            with st.expander("Technical details"):

                st.write(
                    f"{type(e).__name__}: {str(e)}"
                )

            st.stop()


    # ==================================================
    # SAFETY REJECTION
    # ==================================================

    if result.get("rejection_message"):

        st.warning(
            result["rejection_message"]
        )

        st.stop()


    # ==================================================
    # SCHEMA REJECTION
    # ==================================================

    if result.get("schema_valid") is False:

        st.warning(
            result.get(
                "schema_message",
                "The uploaded dataset does not contain "
                "the data required to answer this question."
            )
        )

        st.stop()


    # ==================================================
    # SUCCESS
    # ==================================================

    if result.get("explanation"):

        df = result["dataframe"]


        # ==============================================
        # AI ANSWER
        # ==============================================

        st.markdown(
            '<div class="answer-label">AI ANSWER</div>',
            unsafe_allow_html=True
        )

        st.write(
            result["explanation"]
        )


        # ==============================================
        # SINGLE VALUE RESULT
        # ==============================================

        if df.shape == (1, 1):

            value = df.iloc[0, 0]

            if isinstance(value, float):

                value = round(
                    value,
                    2
                )

            label = (
                df.columns[0]
                .replace("_", " ")
                .title()
            )

            col1, col2, col3 = st.columns(
                [1, 2, 1]
            )

            with col2:

                st.metric(
                    label=label,
                    value=value
                )


        # ==============================================
        # MULTI-ROW RESULT
        # ==============================================

        else:

            st.markdown(
                '<div class="section-title">Results</div>',
                unsafe_allow_html=True
            )

            st.dataframe(
                df,
                use_container_width=True,
                hide_index=True
            )

            st.caption(
                f"{len(df):,} rows returned"
            )


            # ==========================================
            # VISUALIZATION
            # ==========================================

            if result.get("visualization") is not None:

                st.markdown(
                    '<div class="section-title">Visualization</div>',
                    unsafe_allow_html=True
                )

                st.plotly_chart(
                    result["visualization"],
                    use_container_width=True
                )


        # ==============================================
        # SQL
        # ==============================================

        with st.expander("View generated SQL"):

            st.code(
                result["sql"],
                language="sql"
            )


    # ==================================================
    # UNEXPECTED RESULT
    # ==================================================

    else:

        st.warning(
            "The agent could not answer this question."
        )
