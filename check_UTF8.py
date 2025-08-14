
import csv
import argparse

def find_invalid_utf8_in_csv(file_path):
    with open(file_path, mode='rb') as file:  # Open as binary
        for line_num, raw_line in enumerate(file, start=1):
            try:
                decoded_line = raw_line.decode('utf-8')  # Try decoding
            except UnicodeDecodeError as e:
                print(f"[Line {line_num}] Invalid UTF-8 sequence: {e}")
                continue

            # Now parse the line as CSV
            reader = csv.reader([decoded_line])
            for row in reader:
                for col_num, cell in enumerate(row, start=1):
                    try:
                        cell.encode('utf-8')  # Check if re-encodable
                    except UnicodeEncodeError:
                        print(f"[Line {line_num}, Column {col_num}] Invalid character in: {repr(cell)}")

def main():
    parser = argparse.ArgumentParser(description='Detect invalid UTF-8 characters in a CSV file.')
    parser.add_argument('file_path', type=str, help='Path to the CSV file')
    args = parser.parse_args()

    find_invalid_utf8_in_csv(args.file_path)

if __name__ == '__main__':
    main()

