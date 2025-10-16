# src/data_loader.py

import pandas as pd
from mlxtend.preprocessing import TransactionEncoder

def load_grocery_data(file_path):
    """
    Loads the grocery dataset from a transactional file format and transforms
    it into a one-hot encoded DataFrame.
    
    Args:
        file_path (str): The path to the grocery_dataset.txt file.

    Returns:
        pandas.DataFrame: A one-hot encoded DataFrame suitable for Apriori.
    """
    try:
        print(f"Loading data from: {file_path}")
        
        # 1. Read the raw transactions line by line
        with open(file_path, 'r') as f:
            transactions = [line.strip().split(',') for line in f]
        
        print(f"Read {len(transactions)} transactions.")

        # 2. Use TransactionEncoder to convert the list of lists into a
        #    one-hot encoded DataFrame (the format Apriori needs).
        te = TransactionEncoder()
        te_ary = te.fit(transactions).transform(transactions)
        df = pd.DataFrame(te_ary, columns=te.columns_)
        
        # The 'dataset.txt' file has 20 unique items.
        # This approach correctly identifies all of them.
        
        print("Data loaded and transformed successfully.")
        return df

    except FileNotFoundError:
        print(f"Error: The file was not found at {file_path}")
        return None
    except Exception as e:
        print(f"An error occurred while loading the data: {e}")
        return None

def get_data_statistics(df):
    """
    Calculates and returns basic statistics about the dataset.

    Args:
        df (pandas.DataFrame): The input grocery data.

    Returns:
        dict: A dictionary containing key statistics.
    """
    if df is None:
        return {}
        
    total_transactions = len(df)
    total_items = len(df.columns)
    
    # Sparsity is the percentage of non-purchased items (zeros).
    sparsity = 1.0 - (df.values.sum() / (total_transactions * total_items))
    
    stats = {
        "Total Transactions": total_transactions,
        "Total Unique Items": total_items,
        "Sparsity": f"{sparsity:.2%}",
        "Most Frequent Items": df.sum().sort_values(ascending=False).head(5)
    }
    
    return stats

def print_data_summary(df, stats):
    """
    Prints a formatted summary of the data and its statistics.
    """
    if df is None:
        print("No data to summarize.")
        return
        
    print("\n" + "="*50)
    print("           DATA SUMMARY")
    print("="*50)
    
    print(f"\nShape of the dataset (Transactions, Items): {df.shape}")
    
    print("\n--- Statistics ---")
    for key, value in stats.items():
        if isinstance(value, pd.Series):
            print(f"\n{key}:\n{value.to_string()}")
        else:
            print(f"{key}: {value}")
            
    print("\n--- Sample of Transformed Data (First 5 Rows) ---")
    print(df.head())
    print("="*50 + "\n")