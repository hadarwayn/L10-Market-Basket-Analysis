# src/visualizer.py

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

def format_rule_for_plot(row):
    """Helper function to format a rule for chart labels."""
    antecedent = row['antecedents']
    consequent = row['consequents']
    return f"{{{antecedent}}} → {{{consequent}}}"

def create_all_visualizations(rules_df, output_dir="results"):
    """
    Generates and saves all the required visualizations for the analysis.

    Args:
        rules_df (pandas.DataFrame): The final DataFrame of filtered association rules.
        output_dir (str): The directory to save the plots in.
    """
    if rules_df.empty:
        print("Skipping visualizations as no rules were found.")
        return

    print(f"\nGenerating visualizations and saving to '{output_dir}/' directory...")

    # Ensure the output directory exists
    os.makedirs(output_dir, exist_ok=True)

    # --- 1. Scatter Plot: Support vs. Confidence (colored by Lift) ---
    plt.figure(figsize=(12, 8))
    sns.scatterplot(
        x='support',
        y='confidence',
        size='lift',
        hue='lift',
        data=rules_df,
        palette='viridis',
        sizes=(20, 500),
        alpha=0.7
    )
    plt.title('Support vs. Confidence of 3→2 Association Rules', fontsize=16)
    plt.xlabel('Support')
    plt.ylabel('Confidence')
    plt.grid(True)
    plt.legend(title='Lift', bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, 'support_confidence_scatter.png'), dpi=300)
    plt.close()
    print("  - support_confidence_scatter.png (saved)")

    # --- 2. Histogram: Lift Distribution ---
    plt.figure(figsize=(12, 8))
    sns.histplot(rules_df['lift'], bins=20, kde=True, color='skyblue')
    plt.title('Distribution of Lift Values', fontsize=16)
    plt.xlabel('Lift')
    plt.ylabel('Frequency (Number of Rules)')
    plt.axvline(rules_df['lift'].mean(), color='r', linestyle='--', label=f"Mean: {rules_df['lift'].mean():.2f}")
    plt.axvline(1.2, color='g', linestyle='-', label='Lift Threshold (1.2)')
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, 'lift_distribution.png'), dpi=300)
    plt.close()
    print("  - lift_distribution.png (saved)")

    # --- 3. Bar Chart: Top 15 Rules by Lift ---
    top_15_rules = rules_df.head(15)
    top_15_rules['rule_label'] = top_15_rules.apply(format_rule_for_plot, axis=1)

    plt.figure(figsize=(14, 10))
    sns.barplot(
        x='lift',
        y='rule_label',
        data=top_15_rules,
        palette='mako'
    )
    plt.title('Top 15 Association Rules by Lift', fontsize=16)
    plt.xlabel('Lift Value')
    plt.ylabel('Association Rule')
    plt.grid(axis='x')
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, 'top_rules_lift.png'), dpi=300)
    plt.close()
    print("  - top_rules_lift.png (saved)")
    
    print("All visualizations generated successfully.")