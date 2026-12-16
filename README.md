# pwp_ai: AI Engineer in 10 weeks

My code and notes while learning AI engineering with **Padho with Pratyush** on YouTube:
[AI Engineer In 10 Weeks | No Maths No Statistics | Crack AI Interviews](https://youtube.com/playlist?list=PLW4OpyGE0RdY).

I'm a data engineer (PySpark, SQL, Databricks). This repo is my day-by-day log of building AI applications in Python,
from the first LLM call onwards. Every day is a small, runnable [uv](https://docs.astral.sh/uv/) project.

**Contents:** [Stack](#stack) · [Progress](#progress) · [Run a day](#run-a-day) ·
[Start a new day](#start-a-new-day) · [Notebook starter](#notebook-starter) · [Save to GitHub](#save-to-github) ·
[Layout](#layout) · [Keys and secrets](#keys-and-secrets) · [How the README updates itself](#how-the-readme-updates-itself)

## Stack

| Tool           | Used for                                                    |
| -------------- | ----------------------------------------------------------- |
| Python + uv    | One small project per day, with pinned versions (`uv.lock`) |
| Groq API       | Calling large language models (LLMs)                        |
| Jupyter        | Notebooks in VS Code, one kernel per day (`ipykernel`)      |
| Qdrant         | Vector database (coming in later weeks)                     |
| GitHub Actions | Keeps the Progress table and the Layout below up to date    |

## Progress

<!-- progress:start -->

| Week | Day | Topic                                                             | What I built                                                                         |
| ---- | --- | ----------------------------------------------------------------- | ------------------------------------------------------------------------------------ |
| 1    | 01  | [First LLM Call](week_01/day_01_First_LLM_Call)                   | hello_llm.py and a notebook: send a prompt to an LLM through Groq and read the reply |
| 1    | 02  | [Role And Temperature](week_01/day_02_Role_And_Temperature)       | System, user and assistant roles; how temperature changes the answers                |
| 1    | 03  | [Token](week_01/day_03_Token)                                     | What is Token?                                                                       |
| 1    | 04  | [Pydantic And JSON](week_01/day_04_Pydantic_And_JSON)             | Definition; Problem and Solution                                                     |
| 1    | 05  | [Mini Project Resume ATS](week_01/day_05_Mini_Project_Resume_ATS) | -                                                                                    |

_5 days done in 1 week. Updated automatically from each day's `pyproject.toml` description (or its notebook's Theory headings)._

<!-- progress:end -->

New days are added as I go through the course (10 weeks in all).

## Run a day

Every day is its own uv project. The commands are for Windows PowerShell; `uv.toml` tells uv to use the
Python already installed on the PC.

```powershell
cd pwp_ai\week_01\day_01_First_LLM_Call
Copy-Item ..\..\.env.example .env    # then open .env and add your own GROQ_API_KEY
uv sync                              # makes .venv and installs the packages from uv.lock
uv run python hello_llm.py
```

## Start a new day

**1. Go to the week folder**

```powershell
cd pwp_ai
mkdir week_02                        # only when a new week starts
cd week_02
```

**2. Create the day**

```powershell
uv init --vcs none --package day_NN_Your_Topic   # --vcs none: no extra .git inside the repo
cd day_NN_Your_Topic
```

- Name folders `week_NN` and `day_NN_Your_Topic` (lower case `day_`), or the Progress table skips them.
- "What I built" in the Progress table comes from this day's `pyproject.toml`: replace
  `description = "Add your description here"` with one line about the day. If you leave it, the `##` headings
  under `# Theory` in the day's notebook are used instead (see [Notebook starter](#notebook-starter)).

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
uv add --dev ipykernel               # only for notebooks: lets VS Code run this day's .venv as a kernel
```

**6. Notebook kernel (once per day)**

Activating `.venv` in the terminal does not change the notebook's kernel; pick it once and VS Code remembers it.

1. `Ctrl+Shift+P` → **Python: Select Interpreter** → **Enter interpreter path…** → paste the full path of
   this day's `.venv\Scripts\python.exe`.
2. In the notebook: **Select Kernel** → **Python Environments…** → ↻ refresh → pick this day's `.venv`.
3. Check with the first cell of the [Notebook starter](#notebook-starter).

**7. Code**

```powershell
code Token.ipynb                     # a notebook (start it with the Notebook starter below)
code hello_llm.py                    # or a script
uv run python hello_llm.py           # run a script
```

## Notebook starter

Every new notebook starts with these cells, then the day's own work.

**Markdown cell: notes.** The `##` headings under `# Theory` fill "What I built" when `pyproject.toml` has no
description, so name them after what you learn.

```markdown
# Theory

## Today's topic

Notes, definitions, real-life uses.

# Coding
```

**Cell 1: check the kernel**

```python
import sys

print(sys.executable)  # must end with this day's \.venv\Scripts\python.exe
```

**Cell 2: import libraries, load the key and the model**

```python
import os

from dotenv import load_dotenv
from groq import Groq

load_dotenv()  # reads .env from this day's folder
my_api_key = os.getenv("GROQ_API_KEY")
if not my_api_key:
    raise ValueError("GROQ_API_KEY is missing: add it to .env")

client = Groq(api_key=my_api_key)
model = "openai/gpt-oss-120b"
```

**Cell 3: messages** (the default pair; change the content for each experiment)

```python
system_message = {
    "role": "system",
    "content": "You are Claude",
}

user_message = {
    "role": "user",
    "content": "Hi..",
}

messages = [system_message, user_message]
```

**Cell 4: response and answer**

```python
response = client.chat.completions.create(model=model, messages=messages)
answer = response.choices[0].message.content
```

**Cell 5: print the response** (everything: id, model, token usage, timing)

```python
print(response)
```

**Cell 6: print the answer** (just the text)

```python
print(answer)
```

<details>
<summary>The same as a script (<code>hello_llm.py</code>), with the question typed in</summary>

```python
import os

from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_api_key = os.getenv("GROQ_API_KEY")
if not my_api_key:
    raise ValueError("GROQ_API_KEY is missing: add it to .env")

client = Groq(api_key=my_api_key)
model = "openai/gpt-oss-120b"

question = input("Ask your question: ")  # for example: Whose website is kumarnaman.com?
messages = [{"role": "user", "content": question}]

response = client.chat.completions.create(model=model, messages=messages)
answer = response.choices[0].message.content

print(response)
print(answer)
```

</details>

## Save to GitHub

```powershell
# notebooks first: Clear All Outputs, then save
cd ..\..                             # back to pwp_ai
git pull --rebase                    # in case GitHub has newer commits
git add -A
git status --short                   # no .env and no .venv in the list
git commit -m "Day NN: Your Topic"
git push
```

Repo Companion (VS Code) does the same by itself after 5 quiet minutes.

## Layout

<!-- layout:start -->

```
pwp_ai/
├── README.md
├── .gitignore
├── .gitattributes                       # keeps the hook's line endings Unix-style
├── .env.example                         # key names only, no values
├── uv.toml                              # uv uses the Python installed on the PC
├── .githooks/pre-commit                 # updates Progress and Layout on every local commit
├── .github/workflows/progress.yml       # runs tools/progress.py on GitHub after each push
├── tools/progress.py                    # rebuilds Progress and Layout in this README
└── week_01/
    ├── day_01_First_LLM_Call/           # hello_llm.py, hello_llm.ipynb
    ├── day_02_Role_And_Temperature/     # role_and_temperature.ipynb
    ├── day_03_Token/                    # Tokens.ipynb
    ├── day_04_Pydantic_And_JSON/        # pydantic_and_JSON.ipynb
    └── day_05_Mini_Project_Resume_ATS/  # mini_project_resume_ats.ipynb
```

_Updated automatically from the files in the repo (ignored files such as `.env` never show)._

<!-- layout:end -->

## Keys and secrets

API keys stay in local `.env` files, which git ignores. The `.env.example` files list the names only:
`GROQ_API_KEY`, `QDRANT_URL`, `QDRANT_API_KEY`.

## How the README updates itself

`tools/progress.py` rebuilds the [Progress](#progress) table and the [Layout](#layout) tree; nothing else in this
README is touched.

- **On every commit** (your PC): `.githooks/pre-commit` runs it and adds the new README to the same commit.
  Switch it on once after cloning: `git config core.hooksPath .githooks`. It never blocks a commit.
- **On every push** (GitHub): `.github/workflows/progress.yml` runs it again and commits any change as
  `github-actions[bot]`, so the README is right even when the hook did not run.

"What I built" comes from, in order: the day's `pyproject.toml` description, the first line of the day's
`README.md`, the `##` headings under `# Theory` in its notebooks.

## Credit

Course by **_Padho with Pratyush_** (YouTube). The code and notes here are my own work while following it.
The course videos and materials belong to their author and are not copied here.

---

<p align="center"><b>Kumar Naman</b>, Data Engineer Learning AI Engineering · <a href="https://kumarnaman.com/">Portfolio</a> · <a href="https://github.com/the-naman">GitHub</a></p>
