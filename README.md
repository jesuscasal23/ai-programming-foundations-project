# Expedia Hotel Search — Data Workflow

## Project Description

A reproducible data workflow in one Jupyter notebook: it loads a 200,000-row random sample of Expedia hotel search results, cleans it with documented functions, explores it, and visualizes how price, star rating and search position relate to clicks and bookings. It is the foundation for later machine learning, deep learning and agentic AI projects, and ends with a short section on position bias: whether people click the top results because they are better or simply because they come first.

**Dataset:** Personalize Expedia Hotel Searches (Kaggle, ICDM 2013): https://www.kaggle.com/c/expedia-personalized-sort

The working sample, `expedia_sample.csv`, is included in this repository, so no download is needed.

## How to Run

Requires Python 3.9 (tested with 3.9.6).

1. Clone the repository and open its folder:

   ```
   git clone https://github.com/jesuscasal23/ai-programming-foundations-project.git
   cd ai-programming-foundations-project
   ```

2. Create a virtual environment and install the dependencies:

   ```
   python3.9 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

3. Start Jupyter, open `data_workflow.ipynb`, and run all cells top to bottom (Kernel → Restart Kernel and Run All Cells):

   ```
   jupyter notebook
   ```

Optional: to rebuild the sample from the original data, download `train.csv` from the Kaggle page above into the project folder before running the notebook. The notebook then draws the same 200,000 rows again with a fixed seed.

## Updating requirements.txt

`requirements.txt` was created with `pip freeze` inside the virtual environment above. After adding or upgrading a package, regenerate it with:

```
pip freeze > requirements.txt
```

## Report

The methodology, interpretation and citations are in `module_summary.pdf` (also as `module_summary.docx`). Running the notebook saves its figures to `figures/`; to rebuild both report files from `report/report_content.py` (the script fills the course APA 7 template in `report/` and exports the PDF with Pages on macOS), run:

```
python report/apa_report.py .
```
