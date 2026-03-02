Renee Ross
GitHub: @reneer008400

# Log Parser

[![Python](https://img.shields.io/badge/Python-3.11-blue)](https://www.python.org/)  
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)

---

## Project Overview

**Log Parser** is a Python tool for analyzing and summarizing log files.  
It reads log files, extracts timestamps, log levels, and messages, and produces structured summaries.  
Optional visualizations allow you to quickly see the distribution of log levels over time.

---

## File Structure

| File | Description |
|------|-------------|
| `parser.py` | Main Python script for parsing logs and generating summaries |
| `sample.log` | Example log file for testing the parser |
| `production.log` | Production log file for real usage |
| `README.md` | Project documentation and instructions |

---

## Features

- Parse any log file with standard timestamp, level, message format.  
- Summarize log levels (INFO, WARNING, ERROR, etc.).  
- Optional charts to visualize log activity over time using Matplotlib.  
- Output summaries in a clean tabular format using Pandas.

---

## Requirements

- Python 3.8+  
- Pandas (`pip install pandas`)  
- Matplotlib (`pip install matplotlib`) — optional, for visualizations

---

## Usage

1. Clone the repository:

```bash
git clone https://github.com/reneer008400/log-parser.git
cd log-parser

import pandas as pd
import matplotlib.pyplot as plt
from parser import parse_log

df = parse_log("production.log")
summary = df['level'].value_counts()
summary.plot(kind='bar', title='Log Level Summary')
plt.show()

import os
import pandas as pd
import matplotlib.pyplot as plt
from parser import parse_log

log_folder = "./logs"  # Folder containing multiple .log files

for filename in os.listdir(log_folder):
    if filename.endswith(".log"):
        filepath = os.path.join(log_folder, filename)
        df = parse_log(filepath)
        
        # Display summary in terminal
        print(f"Summary for {filename}:")
        print(df['level'].value_counts())
        print("\n")
        
        # Generate bar chart
        summary = df['level'].value_counts()
        summary.plot(kind='bar', title=f'Log Level Summary - {filename}')
        plt.show()
