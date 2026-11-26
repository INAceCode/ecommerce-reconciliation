import csv
import json
import logging
from pathlib import Path

logger = logging.getLogger(__name__)


class StorageManager:
    REQUIRED_COLUMNS = ["transaction_id", "amount", "email", "status"]
    REJECTED_COLUMNS = ["transaction_id", "amount", "email", "status", "rejection_reason"]

    def read_raw_transactions(self, file_path: Path) -> list[dict]:
        try:
            with open(file_path, mode="r", encoding="utf-8", newline="") as file:
                reader = csv.DictReader(file)

                # Caso 1: Archivo de 0 bytes (totalmente vacío)
                if not reader.fieldnames:
                    logger.warning("El archivo %s está completamente vacío.", file_path)
                    return []

                # Caso 2: Faltan columnas obligatorias en el encabezado
                missing_columns = set(self.REQUIRED_COLUMNS) - set(reader.fieldnames)
                if missing_columns:
                    logger.error("Faltan columnas obligatorias en %s: %s", file_path, missing_columns)
                    raise ValueError(f"Missing required columns: {missing_columns}")

                rows = list(reader)

                # Caso 3: Tiene encabezados, pero 0 filas de datos
                if not rows:
                    logger.warning("El archivo %s no contiene transacciones.", file_path)
                    return []

                logger.info("Se leyeron %d filas desde %s.", len(rows), file_path)
                return rows

        except FileNotFoundError:
            logger.error("Archivo de entrada no encontrado: %s", file_path)
            raise
    
    def save_clean_transactions(self, file_path: Path, transactions: list[dict]) -> None:
        try:
            with open(file_path, mode="w", encoding="utf-8", newline="") as file:
                writer = csv.DictWriter(
                    file,
                    fieldnames=self.REQUIRED_COLUMNS,
                    extrasaction="ignore",
                )
                writer.writeheader()
                writer.writerows(transactions)

            logger.info("Se guardaron %d transacciones limpias en %s.", len(transactions), file_path)
        except OSError as e:
            logger.error("Error al guardar transacciones limpias en %s: %s", file_path, e)
            raise
        
    def save_rejected_transactions(self, file_path: Path, rejected: list[dict]) -> None:
        try:
            with open(file_path, mode="w", encoding="utf-8", newline="") as file:
                writer = csv.DictWriter(
                    file,
                    fieldnames=self.REJECTED_COLUMNS,
                    extrasaction="ignore",
                )
                writer.writeheader()
                writer.writerows(rejected)

            logger.info("Se registraron %d transacciones rechazadas en %s.", len(rejected), file_path)
        except OSError as e:
            logger.error("Error al guardar transacciones rechazadas en %s: %s", file_path, e)
            raise

    def save_summary_report(self, file_path: Path, summary: dict) -> None:
        try:
            with open(file_path, mode="w", encoding="utf-8") as file:
                json.dump(summary, file, indent=4, ensure_ascii=False)

            logger.info("Se guardó el informe de resumen en %s.", file_path)
        except OSError as e:
            logger.error("Error al guardar el informe de resumen en %s: %s", file_path, e)
            raise