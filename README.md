#  Trade Opportunities API (Indian Market)

A professional FastAPI-based service that analyzes Indian market sectors using AI to provide actionable trade insights in **Structured Markdown** format.

---

> **⚠️ Note on AI Model Selection**: Transitioned from Google Gemini to **Groq (Llama-3)**. While Gemini was initially planned, recurring free-tier quota limitations from previous projects necessitated a shift to Groq. This ensures reliable, high-speed, and context-rich analysis without interruption.

---

##  Key Features

- **Advanced Sector Analysis**: Focused on the Indian market (IT, Banking, Pharma, etc.).
- **Compulsory Markdown Output**: The API is specifically configured to return high-quality Markdown reports for better readability and HR evaluation.
- **AI-Powered Insights**: Uses **Groq (Llama-3)** for lightning-fast, expert-level financial analysis.
- **Real-Time Data**: Integrated with **Tavily AI Search** for live market trends, news, and financial data (CAGR, PLI schemes, growth segments).
- **Security**: Professional `X-API-Key` authentication implemented.
- **Performance**: Built-in **Rate Limiting** (5 req/min) to prevent abuse.

---

##  Tech Stack

- **Backend**: FastAPI
- **Search Engine**: Tavily AI (Advanced Search)
- **AI Brain**: Groq (Llama-3-70b)
- **Format**: Pure Markdown (`text/markdown`)

---

##  Project Structure

```text
Trade API/
├── main.py              # Main FastAPI App (Markdown Responses)
├── requirements.txt     # Dependencies
├── .env                 # API Keys (Groq & Tavily)
├── services/
│   ├── data_collector.py # Tavily AI Search Implementation
│   └── ai_service.py     # Groq Analysis logic
└── utils/
    ├── auth.py          # API Key Security
    └── limiter.py       # Rate Limiting Logic
```

---

##  Setup & Installation

### 1. Installation
```bash
pip install -r requirements.txt
```

### 2. Configure Environment Variables
Add your keys to the `.env` file:
```env
GROQ_API_KEY=your_groq_key
TAVILY_API_KEY=your_tavily_key
```

### 3. Run the API
```bash
python main.py
```

---

##  API Usage & Response

### Main Endpoint
`GET /analyze/{sector}`

### Sample Request
`http://127.0.0.1:8000/analyze/it?key=12345`

### Expected Output (Sample Markdown)
```markdown
#  TECHNOLOGY MARKET ANALYSIS (INDIA)

###  Market Overview
India's IT sector is growing at 15% CAGR...

###  Growth Opportunities
- Rising demand for SaaS and Fintech.
- Increased adoption of AI/ML...

###  Potential Risks
- Global economic headwinds.
- Talent shortage in specialized fields.



---

