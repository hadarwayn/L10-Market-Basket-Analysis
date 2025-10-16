
#  Market Basket Analysis: Grocery Data 🛒

*Last updated: 2025-10-16 12:04:19*

This project performs a Market Basket Analysis on a grocery dataset to find association rules where purchasing **3 items** strongly suggests the purchase of **2 other items**. The key focus is on rules with a **Lift value greater than 1.2**.

## 1. Dataset Overview

The analysis was performed on a dataset with the following characteristics:

| Metric                 | Value         |
| ---------------------- | ------------- |
| Total Transactions     | 9835      |
| Total Unique Items     | 171        |
| Data Sparsity          | 97.42%          |

### Most Frequent Items
|                  |    0 |
|:-----------------|-----:|
| whole milk       | 2513 |
| other vegetables | 1903 |
| rolls/buns       | 1809 |
| soda             | 1715 |
| yogurt           | 1372 |

## 2. Analysis Results

**No association rules were found** that match the `3 → 2` pattern with the specified thresholds. 
Consider re-running the analysis with a lower minimum support or confidence to discover more patterns.

## 4. How to Run This Project

1.  **Setup**: Ensure you have Python 3.8+ and install the required packages:
    ```bash
    # Create and activate a virtual environment
    python3 -m venv venv
    source venv/bin/activate
    
    # Install dependencies
    pip install -r requirements.txt
    ```

2.  **Run Analysis**: Execute the main script from the project's root directory:
    ```bash
    python main.py
    ```

3.  **Output**: All results, including CSV files and plots, will be saved in the `results/` directory. The `README.md` file will be updated automatically.
