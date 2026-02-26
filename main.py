import sys
from data_extractor import extract_data
from test_pattern_tester import ExcelValidator

def main():
    if len(sys.argv) < 2 or len(sys.argv) > 2:
        raise Exception("인수가 잘 못 되어있습니다!")
    file_path = sys.argv[1]

    # tester = ExcelValidator(file_path)
    # tester.process_sequentially()
    # tester.report()

    extract_data(file_path)

if __name__ == "__main__":
    main()
