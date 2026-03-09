# Optimization and Simulation Final Project — Case Studies Report

A graduate-level data science group project focused on optimization under constraints.

## Project Overview

This repository contains the Python scripts developed for this project. It includes the following components:

* **Scripts**: Cleaned `.py` files migrated from Google Colab.
* **Assignment Documentation**: The original assignment PDF outlining the requirements (*Case Study 2 - Exhibition Assignment.pdf*).
* **Final Report**: A collaborative group write-up — *Case Studies Report - Group 7.docx.pdf* — detailing our findings.

## Case Study 2 — The Exhibit (Tabitha Baugus)

The written report for this case study appears on **pages 23–58** of *Case Studies Report - Group 7.docx.pdf*.

### Scripts

| File | Description |
|------|-------------|
| `exhibition- max number of pieces.py` | **Question 1**: Maximize number of pieces displayed subject to Josh's $4M budget and all art-preference and space constraints. |
| `exhibition- min cost with 20 pieces.py` | **Question 2**: Minimize cost while displaying at least 20 pieces and satisfying the same art-preference and space constraints (no budget cap). |
| `exhibition - min cost rita style.py` | **Question 3**: Minimize cost for exactly 20 pieces with all of Rita Losky's pieces included; patron pays the minimum on top of Josh's $4M. |

All three use **binary integer programming (BIP)** via PuLP to select which art pieces to display under the San Francisco Museum of Modern Art scenario.

## Technologies Used

* **Python** 3.8+ (3.x recommended)
* **PuLP** — linear and integer programming (used for BIP formulation and solving)

## How to Use

1. Clone or download the repository.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
   Or install PuLP directly:
   ```bash
   pip install pulp
   ```
3. Run a script from the repository root:
   ```bash
   python "exhibition- max number of pieces.py"
   python "exhibition- min cost with 20 pieces.py"
   python "exhibition - min cost rita style.py"
   ```

Each script prints the formulation, solution status, selected pieces, optimal value, and sensitivity information (slack, shadow price, reduced cost).

## Repository Structure

```
Optimization Final Project/
├── README.md
├── requirements.txt
├── Case Study 2 - Exhibition Assignment.pdf
├── Case Studies Report - Group 7.docx.pdf
├── exhibition- max number of pieces.py
├── exhibition- min cost with 20 pieces.py
└── exhibition - min cost rita style.py
```

## Attribution

Case Study 2 — The Exhibit: implementation and write-up by Tabitha Baugus; report pages 23–58 in *Case Studies Report - Group 7.docx.pdf*.
