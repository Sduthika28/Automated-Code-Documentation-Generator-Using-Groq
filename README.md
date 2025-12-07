# Automated Code Documentation Generator (Groq + Python)

A simple, Python-based tool that automatically generates clean and structured documentation for your source code using Groq’s LLMs. It analyzes functions, classes, and modules to produce human-friendly docs (docstrings, summaries, and README-ready sections).

## Features
- Generates high-quality documentation from Python source files
- Supports function, class, and module-level summaries
- Optional docstring insertion back into code
- Batch processing for folders or single files
- Configurable output format (Markdown, reStructuredText)
- Uses Groq LLMs for fast, cost-effective inference

## How It Works
1. Parses Python files using the AST module.
2. Extracts signatures, parameters, return types, and inline comments.
3. Sends structured prompts to the Groq API to generate documentation.
4. Outputs Markdown docs or updates docstrings in-place.



## Requirements
- Python 3.9+
- Groq API key

Install dependencies:
- pip install -r requirements.txt

Example requirements.txt (if not present):
- groq
- python-dotenv
- rich
- pydantic
- typer
- tqdm

## Setup
1. Clone the repository:
- git clone https://github.com/Sduthika28/Automated-Code-Documentation-Generator-Using-Groq.git
- cd Automated-Code-Documentation-Generator-Using-Groq

2. Create .env:
- GROQ_API_KEY=your_api_key_here
- GROQ_MODEL=llama-3.1-70b-versatile  # or your preferred model

3. Verify installation:
- python -c "import groq; print('OK')"

## Usage

### Command Line
- python src/main.py generate --input src/ --out docs/output --format md

Common flags:
- --input PATH         File or directory to document
- --out PATH           Output folder for generated docs
- --format {md,rst}    Output format (default: md)
- --update-docstrings  Write generated docstrings into source files
- --recursive          Recurse into subdirectories
- --exclude "tests,venv" Comma-separated folders to skip
- --max-tokens 2048    LLM response size cap
- --dry-run            Preview without writing files
- --verbose            Detailed logs

Examples:
- Single file to Markdown:
  - python src/main.py generate --input src/parser.py --out docs/output
- Update docstrings in place:
  - python src/main.py generate --input src/ --update-docstrings --recursive
- ReStructuredText output:
  - python src/main.py generate --input src/ --out docs/output --format rst

## Prompts and Quality
- Structured prompts provide the model with signatures, annotations, comments, and context.
- Temperature kept low for determinism.
- Post-processing validates Markdown and normalizes parameter sections.

## Error Handling and Limits
- Retries with exponential backoff for API failures
- Truncates overly large files by symbol blocks
- Skips binary or non-Python files gracefully
- Logs skipped items and reasons

## Best Practices
- Run on clean, type-annotated code for higher-quality docs
- Exclude generated, vendored, or third-party folders (venv, build, dist)
- Review diffs when using --update-docstrings
- Pin a specific model version for consistent outputs

## Roadmap
- Multi-language support (JS/TS, Java)
- Auto-linking across modules
- Mermaid diagrams for class relationships
- Sphinx/MkDocs integration

## Contributing
- Fork the repo and create a feature branch.
- Run lint and tests before PR:
  - ruff check .
  - pytest -q
- Open a PR with a clear description.


## Security
- Never commit .env or API keys.
- Use least-privilege tokens and rotate regularly.

## Troubleshooting
- ImportError: Ensure src/ is a package or adjust PYTHONPATH.
- 401 Unauthorized: Check GROQ_API_KEY and model name.
- Empty docs: Ensure the input path is correct and contains .py files.
- Rate limits: Add sleeps or lower concurrency if implemented.



