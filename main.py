# main.py

import os
from src.data_loader import load_grocery_data, get_data_statistics, print_data_summary
from src.apriori_miner import find_frequent_itemsets, generate_association_rules
from src.rules_filter import apply_filtering_pipeline
from src.visualizer import create_all_visualizations
from src.readme_generator import create_readme

def get_user_parameters():
    """
    Prompts the user to enter analysis parameters.
    Returns a dictionary with the chosen parameters.
    """
    params = {}
    print("\n--- Please enter the analysis parameters ---")
    
    # --- Prompt for Minimum Support ---
    support_prompt = (
        "\nEnter minimum support (e.g., 0.01 for 1%). Default is 0.01.\n"
        "NOTE: A high value like 70% (0.7) is unlikely to find any rules.\n"
        "A good starting point for this dataset is between 0.005 and 0.02.\n"
        "> "
    )
    support_input = input(support_prompt)
    params['min_support'] = float(support_input) if support_input else 0.01

    # --- Prompt for Minimum Confidence ---
    confidence_prompt = "\nEnter minimum confidence (e.g., 0.3 for 30%). Default is 0.3.\n> "
    confidence_input = input(confidence_prompt)
    params['min_confidence'] = float(confidence_input) if confidence_input else 0.3

    # --- Prompt for Minimum Lift ---
    lift_prompt = "\nEnter minimum lift (e.g., 1.2). Default is 1.2.\n> "
    lift_input = input(lift_prompt)
    params['min_lift'] = float(lift_input) if lift_input else 1.2
    
    print("\nParameters set:")
    print(f"  - Minimum Support: {params['min_support']:.4f}")
    print(f"  - Minimum Confidence: {params['min_confidence']:.2f}")
    print(f"  - Minimum Lift: {params['min_lift']:.2f}")
    
    return params

def main():
    """
    The main function to run the complete Market Basket Analysis pipeline.
    """
    print("==============================================")
    print("  STARTING MARKET BASKET ANALYSIS PIPELINE")
    print("==============================================")

    # --- Configuration ---
    DATA_FILE_PATH = "data/grocery_dataset.txt"
    RESULTS_DIR = "results"
    
    # Get parameters interactively from the user
    params = get_user_parameters()

    # --- Step 1: Load and Summarize Data ---
    data = load_grocery_data(DATA_FILE_PATH)
    if data is None:
        print("Pipeline stopped due to data loading error.")
        return
        
    stats = get_data_statistics(data)
    print_data_summary(data, stats)
    
    # --- Step 2: Run Apriori and Generate Rules ---
    frequent_itemsets = find_frequent_itemsets(data, min_support=params['min_support'])
    if frequent_itemsets.empty:
        print("Pipeline stopped: No frequent itemsets found. Try a lower minimum support value.")
        return
        
    initial_rules = generate_association_rules(frequent_itemsets, metric="confidence", min_threshold=params['min_confidence'])
    if initial_rules.empty:
        print("Pipeline stopped: No association rules found. Try a lower minimum confidence value.")
        return

    # --- Step 3: Filter Rules to Find Target Patterns ---
    final_rules = apply_filtering_pipeline(initial_rules, min_lift=params['min_lift'])
    
    if final_rules.empty:
        print("\nNo rules met the final filtering criteria (3 -> 2 items, Lift > min_lift).")
        print("Consider re-running with lower support or confidence to find more patterns.")
    else:
        print(f"\n--- Top 5 Final Rules (3 -> 2, Lift > {params['min_lift']}) ---")
        print(final_rules.head(5).to_string())

        # --- Step 4: Export Results to CSV ---
        print(f"\nExporting final rules to '{RESULTS_DIR}/'...")
        os.makedirs(RESULTS_DIR, exist_ok=True)
        final_rules.to_csv(os.path.join(RESULTS_DIR, 'final_rules.csv'), index=False)
        print("  - final_rules.csv (saved)")

    # --- Step 5: Generate Visualizations ---
    create_all_visualizations(final_rules, output_dir=RESULTS_DIR)
    
    # --- Step 6: Generate README file ---
    create_readme(stats, final_rules, output_dir=RESULTS_DIR)

    print("\n==============================================")
    print("      MARKET BASKET ANALYSIS COMPLETE!")
    print(f"   Check the '{RESULTS_DIR}/' folder for results")
    print("      and the README.md for a full summary.")
    print("==============================================")


if __name__ == "__main__":
    main()