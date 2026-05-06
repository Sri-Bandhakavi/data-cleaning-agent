# Data Cleaning Agent

An AI-powered data cleaning agent that automatically cleans messy datasets using LangChain and LangGraph.

The project includes a Streamlit-based interface for uploading, cleaning, and reviewing datasets, along with Docker-based reproducible deployment.

## Key Features

### Intelligent Cleaning Agent
- LLM-generated Python cleaning code
- Automatic error handling and retry (up to 3 attempts)
- Flexible, data-driven transformations

### Data Cleaning Capabilities 
- Missing value handling
- Duplicate removal
- Outlier detection (IQR-based)
- Data type standardization (numeric, datetime)
- Column name standardization (lowercase, underscores)
- Numeric rounding
- Safe column filtering (avoids risky drops)

### Streamlit Interface
- Dataframe upload for cleaning (as a .csv file currently)
- Data quality summary (missing values, duplicates, high-missing columns)
- Before vs after comparison metrics
- Cleaned data preview + download
- Expandable sections for deeper drill-down
- Generated code visibility
- Clear error handling

### Dockerized Deployment
- Fully containerized app
- Reproducible environment
- Runs locally with a single command

## How It Works

The agent follows a simple workflow:
1. **Analyze**: Examines your dataset structure and identifies data quality issues
2. **Generate**: Uses an LLM to create custom Python cleaning code based on the data
3. **Execute**: Runs the generated code to clean your data
4. **Retry**: Automatically fixes errors if the generated code fails (up to 3 attempts)

This approach combines the flexibility of LLMs with the reliability of pandas operations.

The agent is designed to be extensible, allowing additional cleaning transformations to be incorporated as needed based on use case requirements.


## Docker Usage

### Build the image
```bash
docker build -t data-cleaning-agent .

docker run -p 8501:8501 --env-file .env data-cleaning-agent
``` 

Then open:
http://localhost:8501

## Setup

### Prerequisites

- **Python 3.9 or higher** (3.9, 3.10, 3.11, 3.12, or 3.13) - **Note**: Python 3.9.7 is not supported due to a Streamlit compatibility issue
- **Poetry** (dependency manager)
- **OpenAI API Key**

### Installation Steps

1. **Install Poetry** (if not already installed):
   
   **Windows (PowerShell)**:
   ```powershell
   (Invoke-WebRequest -Uri https://install.python-poetry.org -UseBasicParsing).Content | py -
   ```
   
   **macOS/Linux**:
   ```bash
   curl -sSL https://install.python-poetry.org | python3 -
   ```
   
   After installation, restart your terminal. If `poetry` command is not found:
   - **Windows**: Add `%APPDATA%\Python\Scripts` to your system PATH
   - **macOS/Linux**: Add `export PATH="$HOME/.local/bin:$PATH"` to your `~/.bashrc` or `~/.zshrc`

2. **Install dependencies**:
   ```bash
   poetry install
   ```
   
   This will install all dependencies with the exact versions specified in `poetry.lock`, ensuring consistency across all environments.

3. **Set up your OpenAI API key**:
   
   **Windows**:
   ```powershell
   copy .env.example .env
   ```
   
   **macOS/Linux**:
   ```bash
   cp .env.example .env
   ```
   
   Then edit `.env` and add your OpenAI API key:
   ```
   OPENAI_API_KEY=sk-your-key-here
   ```

### Multiple Python Versions?

If you have multiple Python versions installed and want to use a specific one:

```bash
# Tell Poetry which Python to use
poetry env use python3.11  # or python3.9, python3.10, python3.12, etc.

# Then install dependencies
poetry install
```

Poetry will create a virtual environment with your chosen Python version.

## Usage

### Streamlit Web Interface

The easiest way to use the agent is through the web interface:

```bash
poetry run streamlit run app.py
```

Then:
1. Upload your CSV file
2. Click "Clean Data"
3. Download the cleaned dataset

### Python API

For programmatic use or integration into data pipelines:

```python
import pandas as pd
from langchain_openai import ChatOpenAI
from data_cleaning_agent import LightweightDataCleaningAgent

# Initialize the agent with an LLM
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
agent = LightweightDataCleaningAgent(model=llm)

# Load your messy data
df = pd.read_csv("your_data.csv")

# Run the cleaning agent
agent.invoke_agent(data_raw=df)

# Get the cleaned dataset
cleaned_df = agent.get_data_cleaned()

# Save or use the cleaned data
cleaned_df.to_csv("cleaned_data.csv", index=False)
```

**Optional: Provide custom instructions**

```python
# Give specific cleaning instructions to the agent
agent.invoke_agent(
    data_raw=df,
    user_instructions="Remove columns with more than 30% missing values and standardize date formats"
)
```

## Screenshots

### Before Cleaning
![Before Cleaning](screenshots/before_cleaning.png)

### Before Cleaning (Details)
![Before Cleaning Drill Down](screenshots/before_cleaning_drill_down.png)

### After Cleaning
![After Cleaning](screenshots/after_cleaning.png)

### After Cleaning (Details)
![After Cleaning Drill Down](screenshots/after_cleaning_drill_down.png)


## Project Structure

```
data-cleaning-agent/
├── data_cleaning_agent/
│   ├── __init__.py
│   ├── data_cleaning_agent.py  # Main agent class
│   └── utils.py                # Utility functions
├── app.py                      # Streamlit interface
├── Dockerfile                  # Container configuration
├── requirements.txt           # Docker dependencies
├── pyproject.toml              # Poetry dependencies (local dev)
├── poetry.lock                 # Locked dependency versions
├── screenshots/               # UI screenshots
│   ├── before_cleaning.png
│   ├── before_cleaning_drill_down.png
│   ├── after_cleaning.png
│   └── after_cleaning_drill_down.png
├── .env.example               # Environment variable template
├── .dockerignore
├── .gitignore
└── README.md
```

**Important**: **Note**: Poetry is used for local development, while Docker uses `requirements.txt` for containerized execution.
