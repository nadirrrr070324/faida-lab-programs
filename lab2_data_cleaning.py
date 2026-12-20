"""
Lab 2: Data Cleaning & Manipulation with NumPy and Pandas
Student: Nadir Hussain
Roll No: 25MVCSER0415
Subject: Fundamentals of Artificial Intelligence & Data Analytics Lab
"""

import numpy as np
import pandas as pd
import time
from typing import Tuple


def load_and_inspect_data() -> pd.DataFrame:
    """Load dataset and inspect its structure."""
    # Create a sample dataset (simulating retail sales data)
    data = {
        'product_id': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15],
        'product_name': ['Laptop', 'Mouse', 'Keyboard', 'Monitor', 'Headphones',
                        'Laptop', 'Mouse', 'Webcam', 'Speaker', 'USB Hub',
                        'Mouse', 'Monitor', 'Keyboard', 'Laptop', 'Headphones'],
        'category': ['Electronics', 'Electronics', 'Electronics', 'Electronics', 'Electronics',
                    'Electronics', 'Electronics', 'Electronics', 'Electronics', 'Electronics',
                    'Electronics', 'Electronics', 'Electronics', 'Electronics', 'Electronics'],
        'price': [999.99, 29.99, 79.99, 299.99, 59.99,
                 999.99, 29.99, 89.99, 49.99, 19.99,
                 29.99, 299.99, 79.99, 999.99, 59.99],
        'quantity': [10, 50, 30, 15, 25,
                    10, 50, 20, 35, 40,
                    50, 15, 30, 10, 25],
        'rating': [4.5, 4.2, 4.0, 4.7, 3.9,
                 4.5, 4.2, 4.1, 3.8, 4.3,
                 4.2, 4.7, 4.0, 4.5, 3.9],
        'discount': [10, 5, 8, 12, 3,
                    10, 5, 7, 4, 2,
                    5, 12, 8, 10, 3]
    }
    
    df = pd.DataFrame(data)
    
    # Introduce some data quality issues for cleaning demonstration
    df.loc[2, 'price'] = np.nan  # Missing value
    df.loc[5, 'rating'] = 5.5  # Invalid rating (should be <= 5)
    df.loc[8, 'quantity'] = -5  # Invalid quantity (negative)
    df.loc[10:12, 'price'] = 'invalid'  # Wrong data type
    
    return df


def inspect_structure(df: pd.DataFrame):
    """Inspect the structure of the DataFrame."""
    print("=== Data Structure Inspection ===\n")
    print("First 5 rows:")
    print(df.head())
    print("\nDataFrame Info:")
    print(df.info())
    print("\nData Types:")
    print(df.dtypes)
    print("\nMissing Values:")
    print(df.isnull().sum())
    print("\nDescriptive Statistics:")
    print(df.describe())
    print()


def handle_missing_values(df: pd.DataFrame) -> pd.DataFrame:
    """Handle missing values in the dataset."""
    print("=== Handling Missing Values ===\n")
    
    # Fill missing numeric values with mean
    df['price'] = pd.to_numeric(df['price'], errors='coerce')
    mean_price = df['price'].mean()
    df['price'] = df['price'].fillna(mean_price)
    print(f"Filled {df['price'].isnull().sum()} missing price values with mean: {mean_price:.2f}")
    
    return df


def handle_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    """Handle duplicate rows in the dataset."""
    print("\n=== Handling Duplicates ===\n")
    
    duplicates = df.duplicated().sum()
    print(f"Found {duplicates} duplicate rows")
    
    if duplicates > 0:
        df = df.drop_duplicates()
        print(f"Removed {duplicates} duplicate rows")
    
    return df


def handle_incorrect_data_types(df: pd.DataFrame) -> pd.DataFrame:
    """Handle incorrect data types."""
    print("\n=== Handling Incorrect Data Types ===\n")
    
    # Ensure numeric columns are correct type
    df['price'] = pd.to_numeric(df['price'], errors='coerce')
    df['quantity'] = pd.to_numeric(df['quantity'], errors='coerce')
    df['rating'] = pd.to_numeric(df['rating'], errors='coerce')
    df['discount'] = pd.to_numeric(df['discount'], errors='coerce')
    
    print("Converted columns to appropriate numeric types")
    print(df.dtypes)
    
    return df


def filter_sort_group_aggregate(df: pd.DataFrame):
    """Filter, sort, group, and aggregate data."""
    print("\n=== Filtering, Sorting, Grouping, and Aggregation ===\n")
    
    # Filter: Products with price > 50
    expensive_products = df[df['price'] > 50]
    print("Products with price > $50:")
    print(expensive_products[['product_name', 'price']])
    print()
    
    # Sort: Products by rating (descending)
    sorted_by_rating = df.sort_values('rating', ascending=False)
    print("Products sorted by rating (highest first):")
    print(sorted_by_rating[['product_name', 'rating']].head())
    print()
    
    # Group: By category and aggregate
    category_stats = df.groupby('category').agg({
        'price': ['mean', 'min', 'max'],
        'quantity': 'sum',
        'rating': 'mean'
    }).round(2)
    print("Category statistics:")
    print(category_stats)
    print()
    
    # Calculate total revenue per product
    df['total_revenue'] = df['price'] * df['quantity'] * (1 - df['discount']/100)
    print("Total revenue per product:")
    print(df[['product_name', 'total_revenue']].sort_values('total_revenue', ascending=False))


def compare_numpy_vs_loop(df: pd.DataFrame) -> Tuple[float, float]:
    """Compare NumPy vectorized calculation with Python loop."""
    print("\n=== NumPy Vectorized vs Python Loop Comparison ===\n")
    
    prices = df['price'].values
    quantities = df['quantity'].values
    discounts = df['discount'].values
    
    # NumPy vectorized calculation
    start_time = time.time()
    numpy_result = prices * quantities * (1 - discounts/100)
    numpy_time = time.time() - start_time
    print(f"NumPy vectorized calculation time: {numpy_time:.6f} seconds")
    
    # Python loop calculation
    start_time = time.time()
    loop_result = []
    for i in range(len(prices)):
        loop_result.append(prices[i] * quantities[i] * (1 - discounts[i]/100))
    loop_time = time.time() - start_time
    print(f"Python loop calculation time: {loop_time:.6f} seconds")
    
    # Speedup factor
    speedup = loop_time / numpy_time if numpy_time > 0 else 0
    print(f"\nNumPy is {speedup:.2f}x faster than Python loop")
    
    # Verify results are the same
    print(f"Results match: {np.allclose(numpy_result, loop_result)}")
    
    return numpy_time, loop_time


def main():
    """Main function to execute Lab 2."""
    print("=== FAIDA Lab 2: Data Cleaning & Manipulation with NumPy and Pandas ===\n")
    
    # Step 1: Load and inspect data
    print("Step 1: Loading and inspecting dataset...")
    df = load_and_inspect_data()
    inspect_structure(df)
    
    # Step 2: Handle missing values
    print("Step 2: Handling missing values...")
    df = handle_missing_values(df)
    
    # Step 3: Handle duplicates
    print("Step 3: Handling duplicates...")
    df = handle_duplicates(df)
    
    # Step 4: Handle incorrect data types
    print("Step 4: Handling incorrect data types...")
    df = handle_incorrect_data_types(df)
    
    # Step 5: Filter, sort, group, and aggregate
    print("Step 5: Filtering, sorting, grouping, and aggregating...")
    filter_sort_group_aggregate(df)
    
    # Step 6: Compare NumPy vs Python loop
    print("Step 6: Comparing NumPy vectorized calculation with Python loop...")
    compare_numpy_vs_loop(df)
    
    print("\n=== Lab 2 Complete ===")


if __name__ == "__main__":
    main()
