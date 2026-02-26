import pandas as pd

def extract_data(file_path):
    print(f"\n[START] Opening: {file_path}")
    
    reader = pd.ExcelFile(file_path)
    
    columns = ["No.", "학과", "이름", "연락처", "주소", "학번"]
    all_rows = []
    counter = 1

    for sheet_name in reader.sheet_names:
        print(f"  > Processing Sheet: {sheet_name}")
        
        sheet_data = reader.parse(sheet_name, header=None)
        
        if sheet_data.shape[0] < 6:
            continue

        dprt = sheet_data.iloc[2, 0]
        data_body = sheet_data.iloc[5::2]

        for _, row in data_body.iterrows():
            if pd.isna(row[0]) or "소속별 계" in str(row[0]):
                continue

            mobile = str(row[6]).strip() if pd.notna(row[6]) else ""
            home = str(row[5]).strip() if pd.notna(row[5]) else ""
            contact = mobile if mobile else home

            new_row = {
                "No.": counter,
                "학과": dprt,
                "이름": row[1], # 성명
                "연락처": contact, # 연락처
                "주소": row[3], # 주소
                "학번": row[0]  # 학번
            }
            all_rows.append(new_row)
            counter += 1
            
        print(f"    - Current Total Rows Extracted: {len(all_rows)}")

    final_df = pd.DataFrame(all_rows, columns=columns)
    
    print(f"\n[FINISH] Extraction complete. Total rows: {len(final_df)}")
    output_file = "./data/output.xlsx"
    print(f"\n[SAVE] Saving the data to: {output_file}")
    final_df.to_excel(output_file, index=False)
