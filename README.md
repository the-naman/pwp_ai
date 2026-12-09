# pwp_ai: AI Engineer in 10 weeks

My code and notes while learning AI engineering with **Padho with Pratyush** on YouTube:
[AI Engineer In 10 Weeks | No Maths No Statistics | Crack AI Interviews](https://youtube.com/playlist?list=PLW4OpyGE0RdY).

I'm a data engineer (PySpark, SQL, Databricks). This repo is my day-by-day log of building AI applications in Python,
from the first LLM call onwards. Every day is a small, runnable [uv](https://docs.astral.sh/uv/) project.

## Stack

| Tool        | Used for                                                    |
| ----------- | ----------------------------------------------------------- |
| Python + uv | One small project per day, with pinned versions (`uv.lock`) |
| Groq API    | Calling large language models (LLMs)                        |
| Qdrant      | Vector database (coming in later weeks)                     |
| Jupyter     | Trying things out step by step                              |

## Progress

<!-- progress:start -->

| Week | Day | Topic                                                       | What I built                                                                         |
| ---- | --- | ----------------------------------------------------------- | ------------------------------------------------------------------------------------ |
| 1    | 01  | [First LLM Call](week_01/day_01_First_LLM_Call)             | hello_llm.py and a notebook: send a prompt to an LLM through Groq and read the reply |
| 1    | 02  | [Role And Temperature](week_01/day_02_Role_And_Temperature) | -                                                                                    |

_2 days done in 1 week. This table is updated automatically from each day's `pyproject.toml` description._

<!-- progress:end -->

New days are added as I go through the course (10 weeks in all).

## Run a day

You need Python (the version is in each day's `.python-version`) and uv.

```bash
cd /pwp_ai/                                     # To reach into pwp_ai directory
cd /week/                                       # To reach into pwp_ai/week directory
cd /day/                                        # To reach into pwp_ai/week/day directory

uv init --vcs none Day_03_Your_Topic            # To make/ create/ initiallise any new day

# If needed .env then copy existed .env or make copy from .env.example and then put the keys
Copy-Item "C/D/E/F:\Path\To\Source\.env"        # 01. Copy existed .env

Copy-Item .env.example .env                     # 02. Make copy from .env example
                                                # open .env and add your own keys

# Sync
uv sync
uv run python hello_llm.py
```

Each day's own `README.md` says what it covers and how to run it.

## Layout

<!-- layout:start -->

```
pwp_ai/
├── README.md
├── .gitignore
├── .env.example                      # key names only, no values
├── uv.toml
├── .github/workflows/progress.yml    # runs tools/progress.py on GitHub after each push
├── tools/progress.py                 # rebuilds Progress and Layout in this README
└── week_01/
    ├── day_01_First_LLM_Call/        # hello_llm.py, hello_llm.ipynb
    └── day_02_Role_And_Temperature/  # role_and_temperature.ipynb
```

_Updated automatically from the files in the repo (ignored files such as `.env` never show)._

<!-- layout:end -->

## Keys and secrets

API keys stay in local `.env` files, which git ignores. The `.env.example` files list the names only:
`GROQ_API_KEY`, `QDRANT_URL`, `QDRANT_API_KEY`.

## Credit

Course by **_Padho with Pratyush_** (YouTube). The code and notes here are my own work while following it.
The course videos and materials belong to their author and are not copied here.

---

<p align="center"><b>Kumar Naman</b>, Data Engineer Learning AI Engineering · <a href="https://kumarnaman.com/">Portfolio</a> · <a href="https://github.com/the-naman">GitHub</a></p>
