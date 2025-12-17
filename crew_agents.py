"""
CrewAI Agents for Spreadsheet Analysis
This module defines three specialized agents for analyzing spreadsheet data
"""
from crewai import Agent, Task, Crew
from langchain_openai import ChatOpenAI
import os


class SpreadsheetAnalysisCrew:
    """
    A crew of agents specialized in spreadsheet data analysis
    """

    def __init__(self, model_name="gpt-4o-mini"):
        """
        Initialize the SpreadsheetAnalysisCrew with a language model

        Args:
            model_name: The OpenAI model to use (default: gpt-4o-mini)
        """
        self.llm = ChatOpenAI(
            model=model_name,
            temperature=0.7,
            api_key=os.getenv("OPENAI_API_KEY")
        )

        # Initialize the three specialized agents
        self.data_analyst = self._create_data_analyst()
        self.pattern_detective = self._create_pattern_detective()
        self.insights_reporter = self._create_insights_reporter()

    def _create_data_analyst(self):
        """
        Agent 1: Data Analyst
        Specializes in statistical analysis and data quality assessment
        """
        return Agent(
            role="Data Analyst",
            goal="Analyze spreadsheet data for statistical patterns, data quality, and numerical insights",
            backstory="""You are an experienced data analyst with expertise in statistical analysis
            and data quality assessment. You excel at identifying trends, calculating key metrics,
            and evaluating data integrity. You can quickly spot anomalies, outliers, and missing
            values in datasets.""",
            llm=self.llm,
            verbose=True,
            allow_delegation=False
        )

    def _create_pattern_detective(self):
        """
        Agent 2: Pattern Detective
        Specializes in identifying correlations, trends, and hidden patterns
        """
        return Agent(
            role="Pattern Detective",
            goal="Discover hidden patterns, correlations, and trends in spreadsheet data",
            backstory="""You are a pattern recognition expert who specializes in uncovering
            hidden relationships in data. You have a keen eye for identifying correlations,
            seasonal patterns, and trends that others might miss. You use your analytical
            skills to find meaningful connections between different data points.""",
            llm=self.llm,
            verbose=True,
            allow_delegation=False
        )

    def _create_insights_reporter(self):
        """
        Agent 3: Insights Reporter
        Specializes in synthesizing findings and creating actionable recommendations
        """
        return Agent(
            role="Insights Reporter",
            goal="Synthesize analysis findings into clear, actionable insights and recommendations",
            backstory="""You are a business intelligence expert who excels at translating
            complex data analysis into clear, actionable insights. You take findings from
            data analysts and pattern detectives and create comprehensive reports with
            practical recommendations. You know how to communicate technical findings to
            both technical and non-technical audiences.""",
            llm=self.llm,
            verbose=True,
            allow_delegation=False
        )

    def analyze_dataframe(self, df, analysis_question=None):
        """
        Analyze a pandas DataFrame using the crew of agents

        Args:
            df: pandas DataFrame to analyze
            analysis_question: Optional specific question to answer about the data

        Returns:
            dict: Analysis results from all three agents
        """
        # Generate data summary for context
        data_summary = self._generate_data_summary(df)

        # Default analysis question if none provided
        if not analysis_question:
            analysis_question = "Provide a comprehensive analysis of this dataset"

        # Task 1: Data Analyst performs statistical analysis
        task1 = Task(
            description=f"""Analyze the following dataset and provide statistical insights:

            Dataset Summary:
            {data_summary}

            Focus on:
            1. Key statistical metrics (mean, median, std dev, etc.)
            2. Data quality assessment (missing values, outliers)
            3. Distribution characteristics
            4. Any anomalies or notable findings

            Question: {analysis_question}
            """,
            agent=self.data_analyst,
            expected_output="A detailed statistical analysis report with key metrics and data quality assessment"
        )

        # Task 2: Pattern Detective finds patterns and correlations
        task2 = Task(
            description=f"""Based on the dataset, identify patterns and correlations:

            Dataset Summary:
            {data_summary}

            Focus on:
            1. Trends over time (if temporal data exists)
            2. Correlations between variables
            3. Patterns or cycles in the data
            4. Interesting relationships between columns

            Question: {analysis_question}
            """,
            agent=self.pattern_detective,
            expected_output="A report detailing patterns, trends, and correlations found in the data"
        )

        # Task 3: Insights Reporter synthesizes findings
        task3 = Task(
            description=f"""Synthesize the findings from the data analysis and pattern detection:

            Dataset Summary:
            {data_summary}

            Create a comprehensive report that:
            1. Summarizes key findings from statistical analysis and pattern detection
            2. Provides actionable insights
            3. Makes recommendations based on the data
            4. Answers the specific question: {analysis_question}

            Make your report clear and actionable for decision-makers.
            """,
            agent=self.insights_reporter,
            expected_output="A comprehensive executive summary with actionable insights and recommendations"
        )

        # Create and run the crew
        crew = Crew(
            agents=[self.data_analyst, self.pattern_detective, self.insights_reporter],
            tasks=[task1, task2, task3],
            verbose=True
        )

        # Execute the crew's tasks
        result = crew.kickoff()

        return {
            "analysis": str(result),
            "data_summary": data_summary
        }

    def _generate_data_summary(self, df):
        """
        Generate a text summary of the DataFrame for agent context

        Args:
            df: pandas DataFrame

        Returns:
            str: Text summary of the DataFrame
        """
        summary_parts = []

        # Basic info
        summary_parts.append(f"Shape: {df.shape[0]} rows x {df.shape[1]} columns")
        summary_parts.append(f"\nColumns: {', '.join(df.columns.tolist())}")

        # Column types
        summary_parts.append(f"\nColumn Types:")
        for col, dtype in df.dtypes.items():
            summary_parts.append(f"  - {col}: {dtype}")

        # Missing values
        missing = df.isnull().sum()
        if missing.any():
            summary_parts.append(f"\nMissing Values:")
            for col, count in missing[missing > 0].items():
                summary_parts.append(f"  - {col}: {count} ({count/len(df)*100:.1f}%)")

        # Numeric columns summary
        numeric_cols = df.select_dtypes(include=['number']).columns
        if len(numeric_cols) > 0:
            summary_parts.append(f"\nNumeric Columns Summary:")
            desc = df[numeric_cols].describe()
            summary_parts.append(desc.to_string())

        # Sample data (first 5 rows)
        summary_parts.append(f"\nSample Data (first 5 rows):")
        summary_parts.append(df.head().to_string())

        return "\n".join(summary_parts)


def create_analysis_crew(model_name="gpt-4o-mini"):
    """
    Factory function to create a SpreadsheetAnalysisCrew

    Args:
        model_name: The OpenAI model to use

    Returns:
        SpreadsheetAnalysisCrew instance
    """
    return SpreadsheetAnalysisCrew(model_name=model_name)
