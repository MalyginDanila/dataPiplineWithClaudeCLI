import pandas as pd
import os


def transform(df):
    """Простейшая трансформация: суммируем расходы по категориям"""
    df['amount'] = df['amount'].astype(float)
    summary = df.groupby('category')['amount'].sum().reset_index()
    print("[transform] Трансформация завершена")
    return summary


if __name__ == "__main__":
    input_file = os.getenv("EXTRACTED_FILE", "data/extracted.csv")
    output_file = os.getenv("TRANSFORMED_FILE", "data/transformed.csv")
    df = pd.read_csv(input_file)
    result = transform(df)
    result.to_csv(output_file, index=False)
    print(f"[transform] Сохранено в {output_file}")
