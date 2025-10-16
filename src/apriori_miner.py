# src/apriori_miner.py

import pandas as pd
from mlxtend.frequent_patterns import apriori, association_rules

def find_frequent_itemsets(df, min_support=0.01):
    """
    Finds frequent itemsets using the Apriori algorithm.

    Args:
        df (pandas.DataFrame): The binary-encoded transaction data.
        min_support (float): The minimum support threshold. 
                             (e.g., 0.01 means itemsets must appear in at least 1% of transactions)

    Returns:
        pandas.DataFrame: A DataFrame of frequent itemsets and their support.
    """
    print(f"\nRunning Apriori to find frequent itemsets with min_support = {min_support}...")
    
    # The apriori function from mlxtend does all the heavy lifting.
    # It requires boolean values (True/False) instead of 0/1.
    frequent_itemsets = apriori(df.astype(bool), min_support=min_support, use_colnames=True)
    
    print(f"Found {len(frequent_itemsets)} frequent itemsets.")
    return frequent_itemsets

def generate_association_rules(frequent_itemsets, metric="confidence", min_threshold=0.3):
    """
    Generates association rules from frequent itemsets.

    Args:
        frequent_itemsets (pandas.DataFrame): DataFrame of frequent itemsets from apriori.
        metric (str): The metric to evaluate if a rule is of interest (e.g., "confidence", "lift").
        min_threshold (float): The minimum value for the metric.

    Returns:
        pandas.DataFrame: A DataFrame containing the generated association rules.
    """
    print(f"Generating association rules with min_{metric} = {min_threshold}...")
    
    # This function takes the frequent itemsets and creates all possible rules.
    rules = association_rules(frequent_itemsets, metric=metric, min_threshold=min_threshold)
    
    # Add antecedent and consequent lengths for easier filtering later
    rules['antecedent_len'] = rules['antecedents'].apply(lambda x: len(x))
    rules['consequent_len'] = rules['consequents'].apply(lambda x: len(x))
    
    print(f"Generated {len(rules)} initial association rules.")
    return rules