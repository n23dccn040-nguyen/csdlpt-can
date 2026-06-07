# core/data_manager.py
import pandas as pd
import random

def generate_uniform_data(n, start_id):
    data = []
    for i in range(n):
        data.append({
            'product_id': f"P{start_id+i:04d}",
            'x': random.uniform(0, 99.9),
            'y': random.uniform(0, 99.9),
            'name': f"Product {start_id+i}",
            'price': random.uniform(10, 1000),
            'rating': random.uniform(1, 5)
        })
    return pd.DataFrame(data)

def add_random_records(df, nodes, n):
    start_id = len(df) + 1
    new_df = generate_uniform_data(n, start_id)
    return pd.concat([df, new_df], ignore_index=True)