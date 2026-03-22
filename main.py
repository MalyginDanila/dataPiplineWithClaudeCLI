import logging
import os
from extract import extract
from transform import transform
from load import load

# Общий лог — всё (INFO и выше)
log_file = os.getenv("LOG_FILE", "pipeline.log")
error_log_file = os.getenv("ERROR_LOG_FILE", "errors.log")

logger = logging.getLogger("pipeline")
logger.setLevel(logging.DEBUG)

formatter = logging.Formatter("%(asctime)s [%(levelname)s] %(message)s")

# Хендлер для всех событий
general_handler = logging.FileHandler(log_file)
general_handler.setLevel(logging.INFO)
general_handler.setFormatter(formatter)

# Хендлер только для ошибок
error_handler = logging.FileHandler(error_log_file)
error_handler.setLevel(logging.ERROR)
error_handler.setFormatter(formatter)

logger.addHandler(general_handler)
logger.addHandler(error_handler)


def notify_error(msg):
    print(f"[ALERT] {msg}")  # можно расширить через email/Slack


if __name__ == "__main__":
    input_file = os.getenv("INPUT_FILE", "data/raw_transactions.csv")
    output_file = os.getenv("OUTPUT_FILE", "data/processed_transactions.csv")

    try:
        logger.info("Pipeline started")
        df = extract(input_file)
        df_transformed = transform(df)
        load(df_transformed, output_file)
        logger.info("Pipeline finished successfully")
    except Exception as e:
        logger.error(f"Pipeline failed: {e}")
        notify_error(str(e))
