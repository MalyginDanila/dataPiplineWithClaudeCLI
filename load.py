import pandas as pd
import os


def load(df, output_path="data/processed_transactions.csv"):
    """Сохраняем обработанные данные"""
    df.to_csv(output_path, index=False)
    print(f"[load] Загружено {len(df)} строк в {output_path}")


if __name__ == "__main__":
    input_file = os.getenv("TRANSFORMED_FILE", "data/transformed.csv")
    output_file = os.getenv("OUTPUT_FILE", "data/processed_transactions.csv")
    df = pd.read_csv(input_file)
    load(df, output_file)
