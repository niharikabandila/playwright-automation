import json
import csv
import pandas as pd
import os

class DataReader:
    @staticmethod
    def read_json(file_path: str):
        """Read data from JSON file."""
        with open(file_path, 'r') as file:
            return json.load(file)

    @staticmethod
    def read_csv(file_path: str):
        """Read data from CSV file."""
        with open(file_path, 'r') as file:
            return list(csv.DictReader(file))

    @staticmethod
    def read_excel(file_path: str, sheet_name: str = 0):
        """Read data from Excel file."""
        return pd.read_excel(file_path, sheet_name=sheet_name).to_dict('records')

    @staticmethod
    def get_test_data(file_name: str, data_type: str = 'json'):
        """Get test data based on type."""
        base_path = os.path.join(os.getcwd(), 'test_data')
        file_path = os.path.join(base_path, file_name)

        if data_type == 'json':
            return DataReader.read_json(file_path)
        elif data_type == 'csv':
            return DataReader.read_csv(file_path)
        elif data_type == 'excel':
            return DataReader.read_excel(file_path)
        else:
            raise ValueError(f"Unsupported data type: {data_type}")