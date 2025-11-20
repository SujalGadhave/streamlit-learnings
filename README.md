# 🚀 Streamlit Learnings: Exploring the Power of Streamlit

Welcome to the **`streamlit-learnings`** repository! This repository serves as a collection of personal projects, tutorials, and code snippets dedicated to mastering the Streamlit framework.

Streamlit is an incredible open-source Python library that lets you create and share beautiful, custom web apps for machine learning and data science—all written purely in Python.

## 🎯 Purpose

The goal of this repository is to:

1.  **Document the learning process** of building various Streamlit applications.
2.  **Provide ready-to-run examples** covering core Streamlit features (widgets, caching, plotting, etc.).
3.  **Serve as a sandbox** for experimenting with new Streamlit features and integrations (e.g., with Pandas, Plotly, Altair, etc.).

## 📂 Repository Structure

Each individual application or tutorial will typically reside in its own dedicated folder.

## ⚙️ Getting Started

Follow these steps to set up the environment and run any of the applications locally.

### Prerequisites

You need **Python 3.7+** installed on your system.

### Installation

1.  **Clone the Repository:**
    ```bash
    git clone [https://github.com/SujalGadhave/streamlit-learnings.git](https://github.com/SujalGadhave/streamlit-learnings.git)
    cd streamlit-learnings
    ```

2.  **Create a Virtual Environment (Recommended):**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On macOS/Linux
    venv\Scripts\activate     # On Windows
    ```

3.  **Install Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
    *(Note: If the `requirements.txt` is not yet present, you can start by installing just Streamlit: `pip install streamlit`)*

### Running an Application

To run any Streamlit app, navigate into the directory containing the Python file and use the `streamlit run` command.

**Example (Running the Simple Dashboard):**

```bash
cd app_one_simple_dashboard
streamlit run simple_dashboard.py
