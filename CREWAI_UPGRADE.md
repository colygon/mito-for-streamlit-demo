# CrewAI Upgrade Documentation

## Overview

This document describes the CrewAI upgrade to the Mito for Streamlit demo application. The upgrade adds three specialized AI agents that work together as a crew to provide intelligent analysis of spreadsheet data.

**Agent 56 Upgrade** - Enhanced by Agent 56 with CrewAI integration for intelligent data analysis.

## What's New

### Three Specialized AI Agents

The application now includes three CrewAI agents that collaborate to analyze spreadsheet data:

#### 1. Data Analyst Agent
- **Role**: Statistical analysis and data quality assessment
- **Capabilities**:
  - Calculates key statistical metrics (mean, median, standard deviation)
  - Assesses data quality (missing values, outliers)
  - Analyzes distribution characteristics
  - Identifies anomalies and notable findings

#### 2. Pattern Detective Agent
- **Role**: Pattern recognition and correlation discovery
- **Capabilities**:
  - Identifies trends over time in temporal data
  - Discovers correlations between variables
  - Detects patterns and cycles in data
  - Finds interesting relationships between columns

#### 3. Insights Reporter Agent
- **Role**: Synthesis and actionable recommendations
- **Capabilities**:
  - Synthesizes findings from other agents
  - Creates comprehensive reports
  - Provides actionable insights and recommendations
  - Communicates technical findings clearly

## Architecture

### File Structure

```
mito-agent56/
├── main.py                 # Enhanced Streamlit application
├── crew_agents.py          # CrewAI agent definitions and logic
├── requirements.txt        # Updated dependencies
├── CREWAI_UPGRADE.md      # This documentation
└── README.md              # Original README
```

### Key Components

#### crew_agents.py
Contains the `SpreadsheetAnalysisCrew` class that manages the three agents:
- Agent initialization with OpenAI LLM
- Task creation and coordination
- DataFrame analysis workflow
- Data summary generation for agent context

#### main.py (Enhanced)
Updated Streamlit application with:
- CrewAI agent integration
- Interactive analysis interface
- Model selection (gpt-4o-mini, gpt-4o, gpt-4-turbo)
- Custom question input for targeted analysis
- Results display with comprehensive insights

## Features

### Interactive Spreadsheet
- Edit data directly in the browser using Mito
- Automatically generates Python code for transformations
- Real-time preview of changes

### AI-Powered Analysis
- Ask specific questions about your data
- Choose from multiple OpenAI models
- Get insights from three specialized agents working together
- View comprehensive analysis with actionable recommendations

### User Interface Enhancements
- Clear section organization (Spreadsheet, Code, Analysis)
- Model selection dropdown
- Question input with helpful placeholders
- Expandable sections for agent information and data summaries
- Progress indicators during analysis

## Installation

### Prerequisites
- Python 3.8 or higher
- OpenAI API key

### Setup Instructions

1. Clone the repository:
```bash
git clone <your-fork-url> mito-agent56
cd mito-agent56
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up your OpenAI API key:
```bash
export OPENAI_API_KEY='your-api-key-here'
```

### Dependencies

The upgrade adds the following dependencies:
- `crewai>=0.86.0` - AI agent framework for collaborative intelligence
- `langchain-openai>=0.3.0` - OpenAI integration for LangChain

Existing dependencies:
- `streamlit==1.31.0` - Web application framework
- `mitosheet` - Interactive spreadsheet component
- `pandas` - Data manipulation library

## Usage

### Starting the Application

```bash
streamlit run main.py
```

The application will open in your default web browser at `http://localhost:8501`

### Using the AI Agents

1. **Edit Your Data** (Optional)
   - Use the interactive spreadsheet to transform your data
   - Apply filters, create new columns, or modify values
   - The generated Python code appears below the spreadsheet

2. **Ask a Question**
   - Scroll to the "AI-Powered Analysis" section
   - Enter a specific question about your data
   - Example: "What are the key trends in this Tesla stock data?"

3. **Select a Model**
   - Choose from available OpenAI models:
     - `gpt-4o-mini` (faster, cost-effective)
     - `gpt-4o` (balanced performance)
     - `gpt-4-turbo` (most capable)

4. **Run Analysis**
   - Click "Analyze with CrewAI Agents"
   - Wait for the agents to complete their analysis
   - Review the comprehensive results

### Example Questions

Here are some example questions you can ask:

- "What are the key trends in this stock price data?"
- "Identify any anomalies or outliers in the dataset"
- "What correlations exist between different variables?"
- "Summarize the overall data quality and any issues"
- "What actionable insights can you provide from this data?"

## How It Works

### Agent Workflow

1. **Data Summary Generation**
   - The current DataFrame is analyzed
   - A comprehensive summary is generated including:
     - Shape and column information
     - Data types
     - Missing values
     - Statistical summaries
     - Sample data

2. **Task Assignment**
   - Task 1: Data Analyst performs statistical analysis
   - Task 2: Pattern Detective identifies patterns and correlations
   - Task 3: Insights Reporter synthesizes findings

3. **Crew Execution**
   - Agents execute their tasks sequentially
   - Each agent has access to the data summary and user question
   - Results are compiled into a comprehensive report

4. **Results Presentation**
   - Analysis displayed in the Streamlit interface
   - Data summary available in an expandable section
   - Error handling for API issues

## Configuration

### Environment Variables

- `OPENAI_API_KEY` (Required): Your OpenAI API key for agent LLM access

### Model Configuration

You can modify the default model in `crew_agents.py`:

```python
def __init__(self, model_name="gpt-4o-mini"):
    self.llm = ChatOpenAI(
        model=model_name,
        temperature=0.7,
        api_key=os.getenv("OPENAI_API_KEY")
    )
```

### Agent Customization

To customize agent behavior, modify the agent definitions in `crew_agents.py`:
- Update `role` for agent identity
- Modify `goal` for agent objectives
- Enhance `backstory` for agent expertise

## Technical Details

### CrewAI Integration

CrewAI is a framework for orchestrating multiple AI agents to work together on complex tasks. Key features used:

- **Agent**: Autonomous AI entity with specific role and goal
- **Task**: Specific job assigned to an agent
- **Crew**: Coordinated group of agents working together
- **LLM**: Language model (OpenAI GPT) powering agent intelligence

### Data Flow

```
User Input → DataFrame → Data Summary → Agent Tasks → Crew Execution → Results
```

1. User provides question and selects model
2. Current DataFrame (from Mito spreadsheet) is captured
3. Data summary is generated for agent context
4. Three tasks are created for each agent
5. Crew executes tasks sequentially
6. Results are aggregated and displayed

## Limitations and Considerations

### API Costs
- Each analysis makes multiple API calls to OpenAI
- Costs vary by model selection:
  - `gpt-4o-mini`: Most cost-effective
  - `gpt-4o`: Moderate cost
  - `gpt-4-turbo`: Higher cost but more capable

### Performance
- Analysis takes 30-120 seconds depending on:
  - Dataset size
  - Question complexity
  - Selected model
  - API response time

### Data Size
- Best results with datasets up to 10,000 rows
- Large datasets are summarized for agent context
- Consider filtering data in Mito before analysis for very large datasets

## Troubleshooting

### Common Issues

**Error: "OPENAI_API_KEY not set"**
- Solution: Ensure your environment variable is set correctly
```bash
export OPENAI_API_KEY='your-api-key-here'
```

**Error: "Rate limit exceeded"**
- Solution: Wait a moment and try again, or upgrade your OpenAI plan

**Slow Analysis**
- Solution: Try using `gpt-4o-mini` for faster results
- Solution: Reduce dataset size using Mito filters

**Import Error: "No module named 'crewai'"**
- Solution: Install dependencies
```bash
pip install -r requirements.txt
```

## Future Enhancements

Potential improvements for future versions:

1. **Additional Agents**
   - Visualization specialist agent
   - Predictive modeling agent
   - Data cleaning specialist

2. **Enhanced Features**
   - Save and load analysis history
   - Export reports to PDF/Excel
   - Custom agent configuration UI
   - Batch analysis of multiple datasets

3. **Performance Optimizations**
   - Caching of analysis results
   - Parallel agent execution where possible
   - Streaming results display

4. **Integration Options**
   - Database connectivity
   - API endpoints for programmatic access
   - Webhook notifications for completed analysis

## Contributing

To contribute to this project:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## Support

For issues or questions:
- Check this documentation first
- Review the original Mito documentation
- Consult CrewAI documentation at https://docs.crewai.com
- Open an issue on GitHub

## Credits

- **Original Demo**: Mito team (https://github.com/mito-ds/mito-for-streamlit-demo)
- **CrewAI Framework**: CrewAI team (https://www.crewai.com)
- **Upgrade Implementation**: Agent 56

## License

This project maintains the same license as the original Mito for Streamlit demo.

---

**Agent 56 Upgrade** - Enhancing spreadsheet analysis with collaborative AI agents.
