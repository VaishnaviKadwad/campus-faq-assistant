# Campus FAQ Assistant - Prompt Engineering Lab

## Project Overview
A simple Campus FAQ Assistant that demonstrates how system instructions, user prompts, and context influence LLM responses. The application uses a SQLite knowledge base and carefully designed prompts to answer campus-related questions reliably.

## Features
1. **Add FAQ Knowledge**: Administrators can enter questions, approved answers, and categories
2. **View FAQ Records**: Display all stored FAQs with category filtering
3. **Ask a Question**: Students can ask natural-language questions with keyword matching to find relevant FAQs
4. **Prompt-Based Response Rules**: System prompts enforce answers only from retrieved FAQ content
5. **Unknown Question Handling**: Safe response when no approved answer is available

## Technology Stack
- Python 3.10+
- Streamlit
- SQLite
- Python Virtual Environment

## Installation

1. Clone or download this repository
2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Create the database and load the sample FAQs (safe to re-run; it resets the table):
   ```bash
   python setup_db.py
   ```
5. Run the application:
   ```bash
   streamlit run app/main.py
   ```

## Database
The application uses `campus_faq.db` SQLite database with the `faq` table:
- `faq_id`: Auto-increment primary key
- `question`: The FAQ question (TEXT, NOT NULL)
- `answer`: The approved answer (TEXT, NOT NULL)
- `category`: Category classification (TEXT, NOT NULL)
- `last_updated`: Date of last update (DATE, NOT NULL)

Sample categories: Admissions, Academics, Examination, Library, Placement, Facilities

## Prompt Engineering
The application uses carefully designed prompts to guide LLM behavior:

- **System Prompt**: Instructs the assistant to answer only from the knowledge base, keep answers concise, and state when information is unavailable
- **Requirement Prompt**: Defines the system requirements and design approach
- **Database Prompt**: Guides the database schema and sample data design
- **Application Prompt**: Describes the application features and workflow

## Running the Application

```bash
streamlit run app/main.py
```

The application will be available at `http://localhost:8501`

## Screenshots Required for Submission
1. Application running successfully
2. FAQ records added successfully
3. Main feature working with sample input
4. Output/agent execution result
5. Validation, error handling, or approval flow

## Submission Guidelines
1. Maintain all prompts used during development
2. Include this README.md and requirements.txt
3. Do not upload API keys, passwords, or other secrets
4. Include sample data setup script
5. Include screenshots demonstrating all required features
6. Be prepared to explain prompts, code flow, database design, and test cases

## Architecture / Workflow

```
Student question -> matcher.best_match() -> (FAQ found?) -- no --> safe "could not find" message
                                                |
                                               yes
                                                v
                      llm.generate_answer(): system prompt + retrieved FAQ as context
                      (LLM mode if API configured, otherwise labelled MOCK mode)
```

- `app/matcher.py` - stop-word removal, synonym mapping, IDF-weighted keyword coverage + difflib similarity; abstains below a threshold.
- `app/llm.py` - calls an OpenAI-compatible endpoint if `LLM_API_URL`, `LLM_API_KEY`, `LLM_MODEL` are set (see `.env.example`); otherwise uses MOCK mode. LLM replies that add numbers not in the approved answer are rejected.
- `app/prompt_engineering.py` - system prompt and all development prompts.
- `app/ui_style.py` - custom CSS and HTML card helpers (hero banner, answer cards, FAQ cards).

## Mock mode vs LLM mode

No setup needed for mock mode: the app shows the approved FAQ answer in a friendly template and labels the response mode as `MOCK`. To use an LLM, copy `.env.example` to `.env` and fill in the values. Never commit `.env`.

## Testing

```
python setup_db.py
python tests/test_matcher.py   # 11 questions must match the right FAQ, 6 must abstain
python tests/test_ui.py        # headless Streamlit check: answer, abstain, empty input, duplicate FAQ
```

Two questions are intentionally absent from the knowledge base to test abstention:
"What is the exact fee for B.Tech per semester?" and "When is the next cultural festival?"

## Limitations and Improvements

- Keyword matching cannot understand deep paraphrases; embeddings would improve recall.
- Only the single best FAQ is used; multi-FAQ answers are not supported.
- No admin login; an approval workflow would be a natural next step.
