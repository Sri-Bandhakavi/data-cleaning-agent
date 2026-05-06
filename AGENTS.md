# AGENTS.md

## Overview

This repository contains a lightweight AI-powered data cleaning agent built using LangChain and LangGraph. The agent generates and executes Python (pandas) code to clean datasets.

The purpose of this file is to guide AI agents (and contributors) on how to work with, extend, and modify this system safely and consistently.

---

## Core Responsibilities of the Agent

The agent is responsible for:

1. Analyzing dataset structure and quality
2. Generating Python code for cleaning
3. Executing the generated code
4. Retrying with corrections if execution fails

---

## Supported Cleaning Operations

The agent currently supports:

- Missing value handling
- Duplicate removal
- Outlier detection (IQR-based)
- Data type standardization (numeric, datetime)
- Column name normalization (lowercase, underscores)
- Numeric rounding
- Safe column filtering (avoid aggressive drops)

---

## Design Principles

### 1. Safety over aggressiveness
- Do NOT drop columns or rows unless clearly justified
- Avoid irreversible transformations without explicit instruction
- Prefer conservative cleaning

### 2. Deterministic outputs
- Generated code should be reproducible
- Avoid randomness unless explicitly required

### 3. Pandas-first approach
- All transformations must use pandas
- Avoid introducing new dependencies inside generated code

### 4. Transparency
- Generated cleaning code should be readable
- Avoid overly complex or nested logic

---

## Code Generation Guidelines

When generating cleaning code:

- Always operate on a copy of the dataframe (`df.copy()`)
- Handle errors gracefully
- Validate column existence before operations
- Avoid chained assignments that may cause warnings
- Prefer explicit transformations over implicit behavior

---

## Error Handling Strategy

- Retry up to 3 times if execution fails
- Use error messages to refine subsequent attempts
- Do not silently ignore failures

---

## Project Structure Awareness

Key files:

- `data_cleaning_agent/data_cleaning_agent.py` → Core agent logic
- `data_cleaning_agent/utils.py` → Helper functions
- `app.py` → Streamlit interface
- `Dockerfile` → Container setup
- `requirements.txt` → Docker dependencies
- `pyproject.toml` → Local development dependencies

---

## Extending the Agent

New capabilities should:

- Be modular and easy to toggle
- Follow existing transformation patterns
- Avoid breaking existing workflows
- Be tested via the Streamlit interface

Examples of future extensions:
- Text cleaning (whitespace, casing, regex)
- Encoding categorical variables
- Feature engineering helpers
- Validation rules

---

## Environment & Execution

### Local Development
- Managed via Poetry
- Uses `.env` for API keys

### Docker
- Uses `requirements.txt`
- Runs Streamlit app on port 8501

---

## What to Avoid

- Adding heavy dependencies unnecessarily
- Hardcoding dataset-specific logic
- Making assumptions about column names
- Over-cleaning (loss of important data)

---

## Summary

This agent is designed to be:
- Flexible (LLM-driven)
- Safe (controlled transformations)
- Transparent (readable generated code)
- Extensible (easy to add new capabilities)

Future improvements should maintain these principles.