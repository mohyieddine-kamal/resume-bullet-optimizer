# Resume Bullet Point Optimizer 🚀

An AI-powered tool that rewrites weak resume bullet points into clear, impactful statements using the Google Gemini API. It keeps your real facts and figures, and marks where a number would help with a placeholder instead of inventing one.

## Demo

**Before:** `Worked on a Python script at CNRS that analyzed a graph of 600k nodes`

**After:** `Developed a Python pipeline at CNRS to analyze a 600,000-node graph, cutting processing time by [X%]`

The figure from the original (600k nodes) is kept, and the missing result is left as a placeholder to fill in.

## Features

- ✅ AI-powered optimization using Google Gemini 3.8 Flash
- ✅ Clean web interface built with Streamlit
- ✅ Instant results

## Tech Stack

- Python
- Google Gemini API (gemini-3.8-flash)
- Streamlit
- python-dotenv

## Installation

1. Clone the repository
```bash
git clone https://github.com/mohyieddine-kamal/resume-bullet-optimizer.git
cd resume-bullet-optimizer
```

2. Create a virtual environment
```bash
python -m venv resume
source resume/bin/activate
```

3. Install dependencies
```bash
pip install -r requirements.txt
```

4. Create your `.env` file
```bash
cp .env.example .env
```

5. Add your Gemini API key to `.env`
```
GEMINI_API_KEY=your_api_key_here
```

6. Run the app
```bash
streamlit run app.py
```

## Author

Mohyieddine KAMAL — [GitHub](https://github.com/mohyieddine-kamal)
