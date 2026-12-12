import os
import csv

data_path = "data"

for file in os.listdir(data_path):

    if file.endswith(".csv"):

        file_path = os.path.join(data_path, file)

        with open(file_path, "r", encoding="utf-8") as f:

            reader = csv.reader(f)

            columns = next(reader)
            row_count = sum(1 for row in reader)

            print("\nDataset:", file)
            print("Rows:", row_count)
            print("Columns:", len(columns))
            print("Column Names:", columns)