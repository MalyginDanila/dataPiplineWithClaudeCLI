import pandas as pd
import os


def extract(file_path="data/raw_transactions.csv"):
    """Чтение CSV с сырыми данными"""
    df = pd.read_csv(file_path)
    print(f"[extract] Извлечено {len(df)} строк")
    return df


if __name__ == "__main__":
    input_file = os.getenv("INPUT_FILE", "data/raw_transactions.csv")
    output_file = os.getenv("EXTRACTED_FILE", "data/extracted.csv")
    df = extract(input_file)
    df.to_csv(output_file, index=False)
    print(f"[extract] Сохранено в {output_file}")
