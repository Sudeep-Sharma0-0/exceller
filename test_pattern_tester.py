import pandas as pd
import re

class ExcelValidator:
    def __init__(self, file_path: str):
        self.file_path = file_path
        self.errors = []
        self.excel_reader = pd.ExcelFile(self.file_path)
        self.sheet_names = self.excel_reader.sheet_names

    def is_valid_korean(self, text) -> bool:
        if pd.isna(text) or not isinstance(text, str):
            return False
        return bool(re.search(r'[가-힣]+', text))

    def process_sequentially(self):
        print(f"[VERBOSE] File contains {len(self.sheet_names)} sheets.")
        
        reference_header = None
        first_sheet_name = self.sheet_names[0]

        for name in self.sheet_names:
            print(f"\n--- Processing Sheet: {name} ---")
            
            # Read ONLY this specific sheet into memory
            df = self.excel_reader.parse(name, header=None)
            
            # 1. Title Test
            self.check_title(df, name)
            
            # 2. Header Consistency
            if reference_header is None:
                reference_header = self.get_header_slice(df)
                print(f"[INFO] Header template set from '{name}'")
            else:
                self.check_header(df, name, reference_header, first_sheet_name)

    def get_header_slice(self, df):
        return df.iloc[3:5].fillna("").astype(str).map(lambda x: x.strip())

    def check_title(self, df, name, row=2, col=0):
        if df.shape[0] <= row or df.shape[1] <= col:
            self.errors.append(f"[{name}] Sheet dimensions too small.")
            return
            
        val = df.iloc[row, col]
        if self.is_valid_korean(val):
            print(f"[PASS] Title: '{val}'")
        else:
            msg = f"[{name}] Invalid Korean Title: '{val}'"
            print(f"[FAIL] {msg}")
            self.errors.append(msg)

    def check_header(self, df, name, ref, ref_name):
        current = self.get_header_slice(df)
        if ref.equals(current):
            print(f"[PASS] Header matches {ref_name}")
        else:
            msg = f"[{name}] Header mismatch"
            print(f"[FAIL] {msg}")
            self.errors.append(msg)

    def report(self):
        print("\n" + "="*40)
        print(f"RESULTS: {len(self.errors)} issues found.")
        for err in self.errors:
            print(f" - {err}")
        print("="*40)
