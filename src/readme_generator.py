# src/readme_generator.py

import pandas as pd
from datetime import datetime

def create_readme(stats, rules_df, output_dir="results"):
    """
    Generates a README.md file summarizing the analysis results.

    Args:
        stats (dict): Dictionary of dataset statistics from data_loader.
        rules_df (pandas.DataFrame): The final DataFrame of filtered rules.
        output_dir (str): The directory where results (images, CSVs) are stored.
    """
    print("\nGenerating README.md file...")

    readme_content = f"""
#  Market Basket Analysis: Grocery Data 🛒

*Last updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*

This project performs a Market Basket Analysis on a grocery dataset to find association rules where purchasing **3 items** strongly suggests the purchase of **2 other items**. The key focus is on rules with a **Lift value greater than 1.2**.

## 1. Dataset Overview

The analysis was performed on a dataset with the following characteristics:

| Metric                 | Value         |
| ---------------------- | ------------- |
| Total Transactions     | {stats.get("Total Transactions", "N/A")}      |
| Total Unique Items     | {stats.get("Total Unique Items", "N/A")}        |
| Data Sparsity          | {stats.get("Sparsity", "N/A")}          |

### Most Frequent Items
{stats.get("Most Frequent Items", pd.Series(dtype=str)).to_markdown()}

## 2. Analysis Results
"""

    # NEW: Check if the rules_df DataFrame is empty before creating the table.
    if rules_df.empty:
        readme_content += """
**No association rules were found** that match the `3 → 2` pattern with the specified thresholds. 
Consider re-running the analysis with a lower minimum support or confidence to discover more patterns.
"""
    else:
        readme_content += f"""
The analysis identified **{len(rules_df)}** high-impact association rules that match the `3 → 2` pattern with the specified thresholds.

### Top 10 Rules by Lift

Below are the top 10 strongest association rules discovered, sorted by Lift.

"""
        # Convert top 10 rules to a markdown table
        top_10_table = rules_df[['antecedents', 'consequents', 'support', 'confidence', 'lift']].head(10)
        readme_content += top_10_table.to_markdown(index=False, floatfmt=".4f")

        readme_content += f"""

## 3. Visualizations

### Support vs. Confidence

This scatter plot shows the relationship between the support and confidence of the discovered rules. The size and color of each point represent its Lift value—larger and brighter points indicate stronger associations.

![Support vs. Confidence Plot]({output_dir}/support_confidence_scatter.png)

### Distribution of Lift

This histogram shows the frequency of different Lift values among the discovered rules. The red dashed line indicates the average Lift.

![Lift Distribution Plot]({output_dir}/lift_distribution.png)

### Top 15 Rules by Lift

This bar chart highlights the 15 rules with the highest Lift, providing a clear view of the most impactful product associations.

![Top 15 Rules Plot]({output_dir}/top_rules_lift.png)
"""

    readme_content += """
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
"""

    # Write the content to the README.md file
    with open("README.md", "w") as f:
        f.write(readme_content)
        
    print("README.md has been successfully generated.")