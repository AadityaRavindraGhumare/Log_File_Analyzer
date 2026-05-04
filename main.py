def analyze_log(file_path):
    error_count = 0
    warning_count = 0
    info_count = 0

    try:
        with open(file_path, 'r') as file:
            for line in file:
                line = line.strip().lower()  # case-insensitive

                if "error" in line:
                    error_count += 1
                if "warning" in line:
                    warning_count += 1
                if "info" in line:
                    info_count += 1

        return {
            "errors": error_count,
            "warnings": warning_count,
            "info": info_count
        }

    except FileNotFoundError:
        print(" File not found. Please check the path.")
    except Exception as e:
        print(f" Error: {e}")


# Run
file_path = input("Enter log file path: ")
result = analyze_log(file_path)

if result:
    print("\nLog Analysis Result:")
    print(f"Errors   : {result['errors']}")
    print(f"Warnings : {result['warnings']}")
    print(f"Info     : {result['info']}")