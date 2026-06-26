# src/preprocess.py

import pandas as pd


def load_and_preprocess_data(filepath):
    """
    Load and preprocess the Goodreads dataset.
    """

    # Load dataset
    df = pd.read_csv(filepath, on_bad_lines='skip')

    # Remove extra spaces from column names
    df.columns = df.columns.str.strip()

    # Fill missing values
    df = df.fillna('')

    # Remove duplicate titles
    df = df.drop_duplicates(subset='title')

    # Create tags column
    df['tags'] = (
        df['title'].astype(str) + ' ' +
        df['authors'].astype(str) + ' ' +
        df['publisher'].astype(str) + ' ' +
        df['language_code'].astype(str)
    )

    # Keep only necessary columns
    df = df[
        [
            'bookID',
            'title',
            'authors',
            'average_rating',
            'ratings_count',
            'tags'
        ]
    ]

    return df
  