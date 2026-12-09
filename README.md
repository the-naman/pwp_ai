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
| 1    | 02  | [Role And Temperature](week_01/day_02_Role_And_Temperature) | System, user and assistant roles; how temperature changes the answers                |
| 1    | 03  | [Token](week_01/day_03_Token)                               | -                                                                                    |

_3 days done in 1 week. This table is updated automatically from each day's `pyproject.toml` description._

<!-- progress:end -->

New days are added as I go through the course (10 weeks in all).

## Run a day

Every day is its own small [uv](https://docs.astral.sh/uv/) project. The commands are for Windows PowerShell;
`uv.toml` tells uv to use the Python already installed on the PC.

### Run an existing day

```powershell
cd pwp_ai\week_01\day_01_First_LLM_Call
Copy-Item ..\..\.env.example .env    # then open .env and add your own GROQ_API_KEY
uv sync                              # makes .venv and installs the packages from uv.lock
uv run python hello_llm.py
```

### Start a new day

**1. Go to the week folder**

```powershell
cd pwp_ai
mkdir week_02                        # only when a new week starts
cd week_02
```

**2. Create the day**

```powershell
uv init --vcs none --package day_03_Your_Topic   # --vcs none: no extra .git inside the repo
cd day_03_Your_Topic
```

- Name folders `week_NN` and `day_NN_Your_Topic` (lower case `day_`), or the Progress table skips them.
- Open `pyproject.toml` and replace `description = "Add your description here"` with one line about the day.
  That line becomes the "What I built" column.

**3. Keys (`.env`)**

```powershell
Copy-Item ..\..\.env .env            # reuse the keys from the root .env
# or
Copy-Item ..\..\.env.example .env    # start empty, then paste your own keys into .env
```

`.env` is ignored by git, so keys never reach GitHub.

**4. Virtual environment**

```powershell
python --version                     # the Python on this PC, for example 3.14
uv venv --python 3.14                # makes .venv with that version
.\.venv\Scripts\Activate.ps1         # optional: uv run works without activating
deactivate                           # when you are done
```

If PowerShell refuses to run `Activate.ps1`, allow it for this window only:
`Set-ExecutionPolicy -Scope Process Bypass`.

**5. Packages**

```powershell
uv add groq python-dotenv            # adds them to pyproject.toml and uv.lock

uv add --dev ipykernel               # adds ipynb kernel, use only when using .ipynb notebooks
then ctrl + shift + P   --> Select Interpreter  --> Enter Interpreter path  --> Paste that day .\.venv\Scripts\python.exe path
then select kernel --> select that day from the kernel list
```

**6. Code**

```powershell
code hello_llm.py                    # a script
code hello_llm.ipynb                 # or a notebook (pick the .venv kernel)
```

```python
import os

from dotenv import load_dotenv
from groq import Groq

load_dotenv()  # reads .env from this folder
api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    raise ValueError("GROQ_API_KEY is missing: add it to .env")

client = Groq(api_key=api_key)
model = "openai/gpt-oss-120b"

question = input("Ask your question: ")  # for example: Whose website is kumarnaman.com?
messages = [{"role": "user", "content": question}]

response = client.chat.completions.create(model=model, messages=messages)
answer = response.choices[0].message.content

print(response)  # the full reply: model, token usage, timing
print(answer)  # just the answer text
```

**7. Run**

```powershell
uv run python hello_llm.py
```

**8. Save to GitHub**

```powershell
# notebooks first: Clear All Outputs, then save
cd ..\..                             # back to pwp_ai
git pull --rebase                    # GitHub's bot may have updated this README
git add -A
git status --short                   # no .env and no .venv in the list
git commit -m "Day 03: Your Topic"
git push
```

Within a minute GitHub updates the Progress table and the Layout below.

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
    ├── day_02_Role_And_Temperature/  # role_and_temperature.ipynb
    └── day_03_Token/                 # Token.ipynb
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
