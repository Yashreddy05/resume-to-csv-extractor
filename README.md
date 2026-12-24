# Resume to CSV Extractor

A tool that parses resumes (PDF, DOCX, TXT) and extracts structured candidate information into a clean, ready-to-use CSV file for recruiting, ATS import, or data analysis.

## Features

- **Multi-format support**: Extracts text from `.pdf`, `.docx`, and `.txt` resumes.
- **Batch processing**: Process a single resume or an entire folder of resumes at once.
- **Structured CSV output**: Normalizes candidate data into consistent columns (Name, Email, Phone, Skills, Experience, Education, etc.).
- **Deduplication & cleanup**: Strips formatting artifacts and standardizes phone numbers, dates, and skill lists.
- **Configurable schema**: Customize which fields to extract and include in the output CSV.

## Output Schema

Each processed resume generates a row in the output CSV with the following default columns:

| Column | Description | Example |
| :--- | :--- | :--- |
| `name` | Candidate full name | `Jane Doe` |
| `email` | Primary email address | `jane.doe@example.com` |
| `phone` | Phone number | `+1-555-019-2834` |
| `location` | City / State / Country | `San Francisco, CA` |
| `skills` | Comma-separated technical & soft skills | `Python, SQL, FastAPI, Docker` |
| `experience_years` | Estimated total years of experience | `5` |
| `current_title` | Most recent job title | `Senior Backend Engineer` |
| `education` | Highest degree & institution | `B.S. Computer Science, UC Berkeley` |
| `linkedin` | LinkedIn profile URL (if present) | `https://linkedin.com/in/janedoe` |
| `source_file` | Original resume filename | `jane_doe_resume.pdf` |

## Prerequisites

- Python 3.10+ (or your runtime of choice)
- `pip` / `venv`

## Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/<your-username>/resume-to-csv-extractor.git
   cd resume-to-csv-extractor
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables** *(if using an LLM/API backend)*
   ```bash
   cp .env.example .env
   # Add your API key or configuration values to .env
   ```

## Usage

### Extract a folder of resumes
```bash
python main.py --input ./resumes --output ./output/candidates.csv
```

### Extract a single resume
```bash
python main.py --input ./resumes/jane_doe.pdf --output ./output/candidates.csv
```

### Common Options
- `--input, -i`: Path to a resume file or directory of resumes.
- `--output, -o`: Destination CSV file path (default: `output.csv`).
- `--recursive, -r`: Recursively scan subdirectories for resumes.
- `--append`: Append results to an existing CSV instead of overwriting.

## Project Structure

```text
resume-to-csv-extractor/
├── resumes/               # Sample input resumes
├── output/                # Generated CSV files
├── src/
│   ├── parser.py          # PDF/DOCX/TXT text extraction
│   ├── extractor.py       # Field extraction logic
│   └── csv_writer.py      # CSV formatting and export
├── main.py                # CLI entry point
├── requirements.txt       # Python dependencies
├── .env.example           # Example environment configuration
└── README.md
```

## Limitations & Notes

- Scanned image-only PDFs require OCR (e.g., Tesseract) before text can be extracted.
- Resume layouts vary widely; verify extracted fields before importing into production systems.

## License

MIT License — see `LICENSE` for details.
