# src/rules_filter.py

import pandas as pd

def apply_filtering_pipeline(rules_df, min_lift=1.2):
    """
    Applies the full filtering and sorting pipeline to find the target rules.

    Args:
        rules_df (pandas.DataFrame): The DataFrame of association rules.
        min_lift (float): The minimum lift threshold to apply.

    Returns:
        pandas.DataFrame: A DataFrame with the final, filtered, and sorted rules.
    """
    print("\nStarting rule filtering pipeline...")
    
    # 1. Filter for rules with exactly 3 antecedents and 2 consequents.
    print("Filtering for rules with 3 antecedents and 2 consequents...")
    specific_rules = rules_df[
        (rules_df['antecedent_len'] == 3) & 
        (rules_df['consequent_len'] == 2)
    ]
    print(f"Found {len(specific_rules)} rules matching the 3 -> 2 pattern.")
    
    if specific_rules.empty:
        print("Warning: No rules found with the 3 -> 2 pattern. Try lowering min_support or min_confidence.")
        return pd.DataFrame()

    # 2. Filter for rules with Lift > min_lift.
    print(f"Filtering for rules with Lift > {min_lift}...")
    high_lift_rules = specific_rules[specific_rules['lift'] > min_lift]
    print(f"Found {len(high_lift_rules)} rules with Lift > {min_lift}.")
    
    if high_lift_rules.empty:
        print("Warning: No high-lift rules found. The patterns might be weak in this dataset.")
        return pd.DataFrame()
        
    # 3. Sort the final rules.
    print("Sorting rules by Lift, then Confidence...")
    sorted_rules = high_lift_rules.sort_values(by=['lift', 'confidence'], ascending=[False, False])
    
    # Convert frozensets to a more readable string format.
    sorted_rules['antecedents'] = sorted_rules['antecedents'].apply(lambda x: ', '.join(list(x)))
    sorted_rules['consequents'] = sorted_rules['consequents'].apply(lambda x: ', '.join(list(x)))
    
    print("Filtering pipeline complete.")
    
    return sorted_rules