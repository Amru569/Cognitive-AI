# 🧠 Cognitive AI For Global Innovation Analysis

An AI-powered innovation intelligence platform that evaluates the novelty of an idea by comparing it with existing patents, research papers, and commercial products.

The application retrieves information from trusted online sources, analyzes the innovation using a Large Language Model (Groq Llama 3.3 70B), and generates an explainable innovation assessment with interactive visualizations and downloadable reports.

---

# 🚀 Features

- Patent Similarity Analysis
- Research Paper Retrieval
- Market Product Comparison
- AI-powered Innovation Scoring
- Explainable AI Recommendations
- Novelty Assessment
- Technology Gap Analysis
- Existing Company Identification
- Interactive Dashboard
- PDF Report Generation

---

# 📸 Application Workflow

User Input
↓

Innovation Title + Description
↓

Patent Search (Google Patents, USPTO, WIPO...)

↓

Research Search (IEEE, PubMed, Springer, Nature...)

↓

Market Product Search

↓

Groq LLM Analysis

↓

Innovation Score

↓

Similarity Analysis

↓

Strategic Recommendations

↓

Download PDF Report

---

# 🛠 Tech Stack

## Frontend

- Streamlit
- Plotly

## Backend

- Python

## AI

- Groq API
- Llama 3.3 70B Versatile

## Search Engine

- SerpAPI

## PDF

- ReportLab

## Libraries

- requests
- python-dotenv
- uuid
- json
- regex

---

# 📂 Project Structure

```
Cognitive_AI/
│
├── app.py
├── ai_engine.py
├── retriever.py
├── requirements.txt
├── .gitignore
├── .streamlit/
│   └── config.toml
└── README.md
```

---

# ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/Amru569/Cognitive-AI.git
```

Go inside the folder

```bash
cd Cognitive-AI
```

Create virtual environment

Windows

```bash
python -m venv venv
```

Activate

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# 🔑 Environment Variables

Create a `.env` file in the project root.

```
GROQ_API_KEY=your_groq_api_key

SERPAPI_KEY=your_serpapi_key
```

> **Note:** Never commit your `.env` file or API keys to GitHub.

---

# ▶️ Run the Application

```bash
streamlit run app.py
```

---

# 🧠 How It Works

### Step 1

The user provides

- Innovation Title
- Category
- Innovation Description

---

### Step 2

The retrieval engine searches

- Google Patents
- USPTO
- WIPO
- IEEE
- PubMed
- Springer
- Nature
- Amazon
- Flipkart
- Samsung
- Apple

using SerpAPI.

---

### Step 3

Retrieved results are filtered

- Remove duplicates
- Extract Patent IDs
- Extract DOI
- Extract Product SKU
- Calculate relevance scores

---

### Step 4

The retrieved intelligence is sent to the Groq LLM.

The model evaluates

- Innovation Score
- Similarity
- Novelty
- Technology Match
- Missing Technologies
- Existing Companies
- Strategic Recommendations

---

### Step 5

The application displays

- Interactive charts
- Innovation dashboard
- Patent results
- Research papers
- Product comparisons

---

### Step 6

The report is exported as a PDF.

---

# 📊 Outputs

The system generates

- Innovation Score
- Confidence Score
- Novelty Level
- Similarity Level
- Patent Matches
- Research Matches
- Product Matches
- Technology Gap Analysis
- Explainable AI Summary
- PDF Report

---

# 🌍 Data Sources

Patents

- Google Patents
- USPTO
- WIPO
- Espacenet

Research

- IEEE Xplore
- PubMed
- Springer
- Nature
- Semantic Scholar
- arXiv

Products

- Amazon
- Flipkart
- Apple
- Samsung
- Walmart

---

# 🔒 Security

API keys are loaded securely using environment variables.

The project ignores

```
.env
venv/
__pycache__/
```

through `.gitignore`.

---

# Future Improvements

- Vector Database Integration
- RAG Pipeline
- Patent PDF Parsing
- Citation Network Analysis
- Multi-Agent AI Architecture
- Multi-language Support
- User Authentication
- Cloud Deployment
- Docker Support

---

# 👩‍💻 Author

**Amrutha Jaganathan**

Artificial Intelligence Engineer

GitHub:
https://github.com/Amru569/Cognitive-AI

---

# 📜 License

This project is intended for educational, research, and innovation analysis purposes.
