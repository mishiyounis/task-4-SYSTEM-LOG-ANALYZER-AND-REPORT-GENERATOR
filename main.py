import os
from functions import *

def main():
    print("\n" + "="*50)
    print("     SYSTEM LOG ANALYZER & REPORT GENERATOR")
    print("="*50)
    
    log_data = None
    filename = None
    
    while True:
        print("\n--- MAIN MENU ---")
        print("1. Load Log File")
        print("2. Analyze Logs")
        print("3. Search Logs")
        print("4. Filter Logs by Level")
        print("5. Filter Logs by Date")
        print("6. Generate Report (TXT + CSV + Chart + PDF)")
        print("7. Exit")
        print("-"*50)
        
        choice = input("Enter your choice (1-7): ")
        
        if choice == "1":
            filename = load_log_file()
            if filename:
                log_data = parse_log_file(filename)
        elif choice == "2":
            if log_data:
                analyze_logs(log_data)
            else:
                print("  Please load a log file first.")
        elif choice == "3":
            if log_data:
                search_logs(log_data)
            else:
                print("  Please load a log file first.")
        elif choice == "4":
            if log_data:
                filter_by_level(log_data)
            else:
                print("  Please load a log file first.")
        elif choice == "5":
            if log_data:
                filter_by_date(log_data)
            else:
                print("  Please load a log file first.")
        elif choice == "6":
            if log_data:
                generate_report(log_data, filename)
            else:
                print("  Please load a log file first.")
        elif choice == "7":
            print("\n   Goodbye!")
            break
        else:
            print("  Invalid choice. Enter 1-7.")

if __name__ == "__main__":
    main()