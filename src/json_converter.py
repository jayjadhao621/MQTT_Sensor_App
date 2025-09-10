import json
from datetime import datetime
#import pandas as pd

class JsonConverter:

    @staticmethod
    def row_to_json(row_data):
        if row_data is None:
            return None

        row_to_dict = row_data.to_dict()
        #print("Row data: ", row_to_dict)

        for key, value in row_to_dict.items():
            if isinstance(value, datetime):            #pd.Timestamp):
                row_to_dict[key] = value.strftime('%m-%d-%Y %H:%M:%S')

        dict_to_json = json.dumps(row_to_dict)
        return dict_to_json