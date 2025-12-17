from datetime import datetime, timedelta

import pandas as pd
import streamlit as st
from mitosheet.streamlit.v1 import spreadsheet
from mitosheet.streamlit.v1.spreadsheet import _get_mito_backend
from crew_agents import create_analysis_crew

st.set_page_config(layout="wide")

# Title and description
st.title("Mito for Streamlit - Enhanced with CrewAI")
st.markdown("""
This demo showcases the integration of Mito spreadsheet with CrewAI agents for intelligent data analysis.
Edit the spreadsheet to transform your data, then use the AI agents to gain insights.
""")

@st.cache_data
def get_tesla_data():
    df = pd.read_csv('https://raw.githubusercontent.com/plotly/datasets/master/tesla-stock-price.csv')
    df = df.drop(0)
    df['volume'] = df['volume'].astype(float)
    return df

tesla_data = get_tesla_data()

# Spreadsheet section
st.header("Interactive Spreadsheet")
new_dfs, code = spreadsheet(tesla_data)
code = code if code else "# Edit the spreadsheet above to generate code"

# Display generated code
st.subheader("Generated Python Code")
st.code(code)

# CrewAI Analysis Section
st.header("AI-Powered Analysis")
st.markdown("Use the CrewAI agents to analyze your data with intelligent insights.")

# Get the current dataframe (either modified or original)
current_df = new_dfs[0] if new_dfs else tesla_data

# Analysis input section
col1, col2 = st.columns([3, 1])

with col1:
    analysis_question = st.text_input(
        "Ask a question about your data:",
        placeholder="e.g., What are the key trends in this Tesla stock data?",
        help="Enter a specific question you'd like the AI agents to answer"
    )

with col2:
    model_choice = st.selectbox(
        "Model:",
        ["gpt-4o-mini", "gpt-4o", "gpt-4-turbo"],
        help="Select the OpenAI model to use"
    )

# Analysis button and results
if st.button("Analyze with CrewAI Agents", type="primary"):
    if not analysis_question:
        st.warning("Please enter a question to analyze the data.")
    else:
        with st.spinner("AI agents are analyzing your data... This may take a minute."):
            try:
                # Create the crew and run analysis
                crew = create_analysis_crew(model_name=model_choice)
                results = crew.analyze_dataframe(current_df, analysis_question)

                # Display results
                st.success("Analysis complete!")

                # Show the comprehensive analysis
                st.subheader("Agent Analysis Results")
                st.markdown(results["analysis"])

                # Show data summary in expander
                with st.expander("View Data Summary"):
                    st.text(results["data_summary"])

            except Exception as e:
                st.error(f"Error during analysis: {str(e)}")
                st.info("Make sure your OPENAI_API_KEY environment variable is set correctly.")

# Information about the agents
with st.expander("About the AI Agents"):
    st.markdown("""
    ### Three Specialized Agents

    **1. Data Analyst Agent**
    - Performs statistical analysis
    - Assesses data quality
    - Identifies anomalies and outliers
    - Calculates key metrics

    **2. Pattern Detective Agent**
    - Discovers hidden patterns
    - Identifies correlations
    - Detects trends and cycles
    - Finds relationships between variables

    **3. Insights Reporter Agent**
    - Synthesizes findings from other agents
    - Creates actionable recommendations
    - Generates executive summaries
    - Communicates insights clearly

    These agents work together as a crew to provide comprehensive analysis of your spreadsheet data.
    """)

def clear_mito_backend_cache():
    _get_mito_backend.clear()

# Function to cache the last execution time - so we can clear periodically
@st.cache_resource
def get_cached_time():
    # Initialize with a dictionary to store the last execution time
    return {"last_executed_time": None}

def try_clear_cache():

    # How often to clear the cache
    CLEAR_DELTA = timedelta(hours=12)

    current_time = datetime.now()
    cached_time = get_cached_time()

    # Check if the current time is different from the cached last execution time
    if cached_time["last_executed_time"] is None or cached_time["last_executed_time"] + CLEAR_DELTA < current_time:
        clear_mito_backend_cache()
        cached_time["last_executed_time"] = current_time

try_clear_cache()
