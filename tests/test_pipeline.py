import os
import sys
import pytest
import pandas as pd

# Добавляем корень проекта в путь, чтобы импортировать модули
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from extract import extract
from transform import transform
from load import load


# --- Тесты extract ---

def test_extract_returns_dataframe(tmp_path):
    csv_content = "id,date,customer,amount,category\n1,2026-02-01,Alice,100,Food\n2,2026-02-02,Bob,50,Transport\n"
    csv_file = tmp_path / "test.csv"
    csv_file.write_text(csv_content)

    df = extract(str(csv_file))

    assert isinstance(df, pd.DataFrame)
    assert len(df) == 2
    assert list(df.columns) == ["id", "date", "customer", "amount", "category"]


def test_extract_correct_values(tmp_path):
    csv_content = "id,date,customer,amount,category\n1,2026-02-01,Alice,150.5,Food\n"
    csv_file = tmp_path / "test.csv"
    csv_file.write_text(csv_content)

    df = extract(str(csv_file))

    assert df.iloc[0]["customer"] == "Alice"
    assert df.iloc[0]["amount"] == 150.5


def test_extract_missing_file():
    with pytest.raises(FileNotFoundError):
        extract("data/nonexistent_file.csv")


# --- Тесты transform ---

def test_transform_aggregates_by_category():
    data = {
        "category": ["Food", "Food", "Transport"],
        "amount": [100, 200, 50],
    }
    df = pd.DataFrame(data)

    result = transform(df)

    assert isinstance(result, pd.DataFrame)
    assert set(result.columns) == {"category", "amount"}
    assert len(result) == 2

    food_total = result[result["category"] == "Food"]["amount"].values[0]
    assert food_total == 300.0

    transport_total = result[result["category"] == "Transport"]["amount"].values[0]
    assert transport_total == 50.0


def test_transform_converts_amount_to_float():
    data = {"category": ["Food"], "amount": ["99"]}
    df = pd.DataFrame(data)

    result = transform(df)

    assert result["amount"].dtype == float


def test_transform_single_category():
    data = {"category": ["Shopping", "Shopping"], "amount": [30, 70]}
    df = pd.DataFrame(data)

    result = transform(df)

    assert len(result) == 1
    assert result.iloc[0]["amount"] == 100.0


# --- Тесты load ---

def test_load_creates_file(tmp_path):
    data = {"category": ["Food", "Transport"], "amount": [300.0, 50.0]}
    df = pd.DataFrame(data)
    output_path = str(tmp_path / "output.csv")

    load(df, output_path)

    assert os.path.exists(output_path)


def test_load_writes_correct_data(tmp_path):
    data = {"category": ["Food"], "amount": [300.0]}
    df = pd.DataFrame(data)
    output_path = str(tmp_path / "output.csv")

    load(df, output_path)

    loaded = pd.read_csv(output_path)
    assert len(loaded) == 1
    assert loaded.iloc[0]["category"] == "Food"
    assert loaded.iloc[0]["amount"] == 300.0


def test_load_no_index_column(tmp_path):
    data = {"category": ["Food"], "amount": [100.0]}
    df = pd.DataFrame(data)
    output_path = str(tmp_path / "output.csv")

    load(df, output_path)

    loaded = pd.read_csv(output_path)
    assert "Unnamed: 0" not in loaded.columns
