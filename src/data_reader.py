import pandas as pd
from pathlib import Path

class DataReader:
    def __init__(self, excel_file_path):
        if not Path(excel_file_path).exists():
            raise FileNotFoundError(f"Data file {excel_file_path} not found")

        self.sensor_data_table = pd.read_excel(excel_file_path)
        self.current_row_index = 0

    def get_next_record(self):
        if self.current_row_index < len(self.sensor_data_table):
            row_data = self.sensor_data_table.iloc[self.current_row_index]
            self.current_row_index += 1
            return row_data
        else:
            return None   # no more rows