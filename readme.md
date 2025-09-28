# Philosophical Debate System

## Overview

The **Philosophical Debate System** is an innovative Python application that orchestrates simulated debates between two historical philosophers:

- **Marcus Aurelius** (121–180 CE): Stoic philosopher-emperor of Rome  
- **Niccolò Machiavelli** (1469–1527): Renaissance political theorist and author of *The Prince*

Using **Retrieval-Augmented Generation (RAG)** and the **Gemini-2.5-flash** model, the system generates philosophical dilemmas centered around logical fallacies, elicits authentic responses from both thinkers, and scores them based on:

- Historical authenticity  
- Logical reasoning  
- Philosophical depth  
- Language style  

> 💡 **Note**: This project is **token-intensive** due to the complex, context-rich nature of simulating debates between two renowned yet deceased philosophers. Each debate round involves:
>
> - Generating detailed scenarios with historical and philosophical accuracy (large input prompts)  
> - Crafting responses that reflect distinct worldviews using RAG-retrieved excerpts (lengthy prompts and outputs)  
> - Scoring responses with multi-faceted evaluation criteria (large prompts and structured JSON outputs)  
>
> The use of the Gemini API for these tasks—combined with JSON parsing and multiple API calls per round—results in high token consumption, making this a computationally expensive operation.

---

## Features

- **Dynamic Scenario Generation**: Creates philosophical dilemmas tailored to logical fallacies (e.g., *Slippery Slope*, *Straw Man*) with historical context for Ancient Rome and Renaissance Italy.
- **RAG-Enhanced Responses**: Uses vector databases to retrieve relevant excerpts from *Meditations* and *The Prince*, ensuring authentic, grounded responses.
- **Comprehensive Scoring System**: Evaluates responses on:
  - Historical authenticity (**40%**)
  - Logical reasoning (**30%**)
  - Philosophical depth (**20%**)
  - Language style (**10%**)
- **Interactive CLI**: Run single rounds, full tournaments, or custom fallacy selections.
- **Robust Logging**: Saves detailed human-readable logs and structured JSON results for analysis.

---

## Prerequisites

- **Python 3.8+**
- **Google Gemini API key** (set as `GOOGLE_API_KEY` in a `.env` file)
- **Required Python packages** (install via `pip install -r requirements.txt`):
  - `google-generativeai`
  - `llama-index`
  - `python-dotenv`
  - `sentence-transformers`
  - `chromadb`
- **Vector databases** for Marcus Aurelius and Machiavelli texts (generated via `create_vector_db.py`)

---

## Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd philosophical-debate-system
   ```

2. **Create a virtual environment and install dependencies**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Set up your `.env` file** with your Google Gemini API key:
   ```bash
   echo "GOOGLE_API_KEY=your-api-key" > .env
   ```

4. **Generate vector databases for RAG**:
   ```bash
   python create_vector_db.py
   ```

> ⚠️ **Important**: Do not skip step 4. The RAG system requires pre-built vector databases to retrieve philosophical excerpts.

---

## Usage

Run the main script to access the interactive CLI:

```bash
python main.py
```

### Menu Options

| Option | Description |
|-------|-------------|
| **1. Run Single Debate Round** | Select a logical fallacy to generate a scenario and compare responses. |
| **2. Run Full Tournament** | Run debates for all 10 logical fallacies defined in `constants.py`. |
| **3. Run Custom Tournament** | Choose specific fallacies for a tailored debate session. |
| **4. Show RAG System Status** | Display vector DB status, document counts, and model info. |
| **5. Exit** | Close the application. |

---

## Output

### 📁 Directories & Files

- **`debate_logs/`**  
  → `debate_<fallacy>_<timestamp>.txt`  
  Contains: scenario, questions, full responses, scoring breakdown, and winner.

- **`debates/`**  
  → `philosophical_debate_round_<timestamp>.json`  
  → `philosophical_debate_tournament_<timestamp>.json`  
  Structured results for programmatic analysis.

- **`logs/`**  
  → System and LLM debug logs for troubleshooting.

---

## Token Cost Considerations

This system is **highly token-intensive** due to:

- **Large Prompts**: Scenario generation, response crafting, and scoring involve prompts exceeding **5,000 characters**, including system instructions, historical context, and RAG excerpts.
- **Complex Outputs**: Responses and scores are lengthy (~3,000–4,000 characters each).
- **Multiple API Calls**: Each round uses **5+ LLM calls** (scenario + 2 responses + 2 scores).
- **Historical Depth**: Simulating nuanced Stoic vs. realpolitik perspectives demands large context windows.

> 🔸 **Recommendations to reduce costs**:
> - Limit tournament size (use **Custom Tournament**)
> - Avoid running all 10 fallacies unless you have a paid API quota
> - Monitor usage via [Google Cloud Console](https://console.cloud.google.com/)
> - Truncate inputs where possible (already implemented in scoring)

> ❗ **Personal Note**: *I have not run all 10 fallacies due to API cost constraints on a free-tier key.*

---

## Project Structure

```
philosophical-debate-system/
├── main.py                 # Core CLI and debate orchestration
├── create_vector_db.py     # Builds RAG vector databases
├── src/
│   ├── llm_manager.py      # Gemini API wrapper with async & JSON mode
│   ├── constants.py        # System prompts, fallacies, collection names
│   └── utils.py            # RAG initialization and chunk retrieval
├── debate_logs/            # Human-readable debate transcripts (.txt)
├── debates/                # Structured results (.json)
├── logs/                   # Debug and system logs
├── .env                    # API key (not committed)
└── requirements.txt
```

---

## Notes & Lessons Learned

- ✅ **Vector DBs must be created first** via `create_vector_db.py`—the system will fail otherwise.
- ✅ **Robust JSON parsing** is essential: LLMs often wrap JSON in markdown or add commentary. The system now uses defensive extraction.
- ✅ **Async scoring** reduced round time from ~47s to ~25s (though not yet implemented in final version).
- ✅ **Debug logs** (`logs/`) are invaluable for diagnosing LLM or RAG issues.

> 🌟 **Most Importantly**:  
> **I’ve included my past failures in the legacy code.** Although now commented or removed, they reflect a key truth: **research and development is never a straight line**. It’s an iterative process, full of dead ends, missteps, and partial successes—that eventually converges into a working system. Every error message, every `JSONDecodeError`, every failed prompt was a step toward robustness.

This project embodies the spirit of philosophical inquiry: not just *what* we build, but *how* we learn to build it through persistent, reflective iteration.

---

> *"The impediment to action advances action. What stands in the way becomes the way."*  
> — **Marcus Aurelius**, *Meditations*  

> *"It is necessary for a prince who wishes to maintain his position to learn how not to be good."*  
> — **Niccolò Machiavelli**, *The Prince*  

Let the debate begin. 🏛️⚔️