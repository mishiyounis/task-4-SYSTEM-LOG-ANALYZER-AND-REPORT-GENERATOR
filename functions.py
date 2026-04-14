import re
import os
from datetime import datetime
import matplotlib.pyplot as plt
from fpdf import FPDF

#   LOAD LOG FILE  

def load_log_file():
    """Load and read log file"""
    filename = input("\nEnter log file path (e.g., sample.log): ").strip()
    
    if not os.path.exists(filename):
        print(f"   File '{filename}' not found!")
        return None
    
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            lines = file.readlines()
        print(f"  Loaded {len(lines)} lines from '{filename}'")
        return filename
    except Exception as e:
        print(f"   Error reading file: {e}")
        return None

                           

 # --------------------------------------------------------------------------

#   PARSE LOG FILE  

def parse_log_file(filename):
    """Parse log file and extract log entries"""
    log_entries = []
    
    # Regex pattern for common log format
    pattern = r'^(\d{4}-\d{2}-\d{2})\s+(\d{2}:\d{2}:\d{2})\s+(ERROR|WARNING|INFO)\s+(.+)$'
    
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            for line_num, line in enumerate(file, 1):
                line = line.strip()
                if not line:
                    continue
                
                match = re.match(pattern, line)
                if match:
                    log_entries.append({
                        'date': match.group(1),
                        'time': match.group(2),
                        'level': match.group(3),
                        'message': match.group(4),
                        'line_num': line_num,
                        'raw': line
                    })
                else:
                    log_entries.append({
                        'date': None,
                        'time': None,
                        'level': 'UNKNOWN',
                        'message': line,
                        'line_num': line_num,
                        'raw': line
                    })
        
        print(f"  Parsed {len(log_entries)} log entries")
        return log_entries
        
    except Exception as e:
        print(f"   Error parsing file: {e}")
        return []

# --------------------------------------------------------------------------

#   ANALYZE LOGS  

def analyze_logs(log_entries):
    """Analyze logs and show statistics"""
    print("\n--- LOG ANALYSIS ---")
    
    if not log_entries:
        print("   No log entries found.")
        return
    
    total = len(log_entries)
    error_count = 0
    warning_count = 0
    info_count = 0
    unknown_count = 0
    
    for entry in log_entries:
        if entry['level'] == 'ERROR':
            error_count += 1
        elif entry['level'] == 'WARNING':
            warning_count += 1
        elif entry['level'] == 'INFO':
            info_count += 1
        else:
            unknown_count += 1
    
    print("\n" + "="*40)
    print("           ANALYSIS REPORT")
    print("="*40)
    print(f"Total Log Entries: {total}")
    print(f"ERROR Count:      {error_count}")
    print(f"WARNING Count:    {warning_count}")
    print(f"INFO Count:       {info_count}")
    print(f"UNKNOWN Count:    {unknown_count}")
    print("="*40)
    
    if total > 0:
        print(f"\nERROR:   {(error_count/total)*100:.1f}%")
        print(f"WARNING: {(warning_count/total)*100:.1f}%")
        print(f"INFO:    {(info_count/total)*100:.1f}%")
    
    # Show last 5 errors/warnings
    print("\n--- LAST 5 ERRORS/WARNINGS ---")
    errors_warnings = [e for e in log_entries if e['level'] in ['ERROR', 'WARNING']]
    for entry in errors_warnings[-5:]:
        print(f"  [{entry['level']}] {entry['message'][:60]}")
    
    if not errors_warnings:
        print("  No errors or warnings found.")
    
    return {'total': total, 'error': error_count, 'warning': warning_count, 'info': info_count, 'unknown': unknown_count}

# --------------------------------------------------------------------------


#   SEARCH LOGS  

def search_logs(log_entries):
    """Search logs by keyword"""
    print("\n--- SEARCH LOGS ---")
    keyword = input("Enter keyword to search: ").strip().lower()
    
    if not keyword:
        print("   Keyword cannot be empty!")
        return
    
    results = []
    for entry in log_entries:
        if keyword in entry['raw'].lower():
            results.append(entry)
    
    if results:
        print(f"\n  Found {len(results)} matching log entries:")
        print("-"*60)
        for entry in results[:20]:
            print(f"[{entry['level']}] {entry['message'][:80]}")
        
        if len(results) > 20:
            print(f"\n... and {len(results)-20} more results.")
    else:
        print(f"   No results found for '{keyword}'")


# --------------------------------------------------------------------------


#   FILTER BY LOG LEVEL  

def filter_by_level(log_entries):
    """Filter logs by level (ERROR/WARNING/INFO)"""
    print("\n--- FILTER BY LOG LEVEL ---")
    print("1. ERROR")
    print("2. WARNING")
    print("3. INFO")
    print("4. ALL")
    
    choice = input("Enter choice (1-4): ")
    
    level_map = {'1': 'ERROR', '2': 'WARNING', '3': 'INFO', '4': None}
    level = level_map.get(choice)
    
    if not level and choice != '4':
        print("   Invalid choice!")
        return
    
    if choice == '4':
        filtered = log_entries
        print(f"\n  Showing ALL {len(filtered)} logs:")
    else:
        filtered = [e for e in log_entries if e['level'] == level]
        print(f"\n  Found {len(filtered)} {level} logs:")
    
    if not filtered:
        print("   No logs found.")
        return
    
    print("-"*60)
    for entry in filtered[:30]:
        print(f"[{entry['level']}] {entry['message'][:80]}")
    
    if len(filtered) > 30:
        print(f"\n... and {len(filtered)-30} more logs.")


# --------------------------------------------------------------------------


#   FILTER BY DATE  

def filter_by_date(log_entries):
    """Filter logs by date"""
    print("\n--- FILTER BY DATE ---")
    date_str = input("Enter date (YYYY-MM-DD): ").strip()
    
    try:
        datetime.strptime(date_str, '%Y-%m-%d')
    except ValueError:
        print("   Invalid date format! Use YYYY-MM-DD")
        return
    
    filtered = [e for e in log_entries if e.get('date') == date_str]
    
    if filtered:
        print(f"\n  Found {len(filtered)} logs on {date_str}:")
        print("-"*60)
        
        error_count = sum(1 for e in filtered if e['level'] == 'ERROR')
        warning_count = sum(1 for e in filtered if e['level'] == 'WARNING')
        info_count = sum(1 for e in filtered if e['level'] == 'INFO')
        
        print(f"ERROR: {error_count} | WARNING: {warning_count} | INFO: {info_count}")
        print("-"*60)
        
        for entry in filtered[:20]:
            print(f"[{entry['level']}] {entry['message'][:80]}")
        
        if len(filtered) > 20:
            print(f"\n... and {len(filtered)-20} more logs.")
    else:
        print(f"   No logs found on {date_str}")


# --------------------------------------------------------------------------


#   VISUAL CHARTS (Matplotlib)  

def generate_charts(stats):
    """Generate bar chart and pie chart of log statistics"""
    
    levels = ['ERROR', 'WARNING', 'INFO', 'UNKNOWN']
    counts = [stats['error'], stats['warning'], stats['info'], stats['unknown']]
    colors = ['red', 'orange', 'green', 'gray']
    
    # Create a figure with 2 subplots
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
    
    # Bar Chart
    bars = ax1.bar(levels, counts, color=colors)
    ax1.set_title('Log Distribution - Bar Chart', fontsize=14)
    ax1.set_xlabel('Log Level')
    ax1.set_ylabel('Count')
    
    # Add count labels on top of bars
    for bar, count in zip(bars, counts):
        if count > 0:
            ax1.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,
                     str(count), ha='center', va='bottom')
    
    # Pie Chart
    if stats['total'] > 0:
        non_zero_levels = [levels[i] for i in range(4) if counts[i] > 0]
        non_zero_counts = [counts[i] for i in range(4) if counts[i] > 0]
        non_zero_colors = [colors[i] for i in range(4) if counts[i] > 0]
        
        ax2.pie(non_zero_counts, labels=non_zero_levels, colors=non_zero_colors,
                autopct='%1.1f%%', startangle=90)
        ax2.set_title('Log Distribution - Pie Chart', fontsize=14)
    
    ax2.axis('equal')
    
    plt.suptitle(f'Log Analysis Report (Total: {stats["total"]} entries)', fontsize=16)
    plt.tight_layout()
    
    # Save chart as image
    chart_filename = f"log_chart_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
    plt.savefig(chart_filename, dpi=150, bbox_inches='tight')
    print(f"\n  Chart saved to '{chart_filename}'")
    
    # Show chart
    plt.show()
    
    return chart_filename


# --------------------------------------------------------------------------


#   PDF REPORT (FPDF)  

def generate_pdf_report(stats, log_entries, filename):
    """Generate PDF report with charts and statistics"""
    
    pdf = FPDF()
    pdf.add_page()
    
    # Title
    pdf.set_font("Arial", "B", 16)
    pdf.cell(200, 10, "SYSTEM LOG ANALYSIS REPORT", ln=True, align='C')
    pdf.ln(10)
    
    # Metadata
    pdf.set_font("Arial", "", 10)
    pdf.cell(200, 8, f"Source File: {filename}", ln=True)
    pdf.cell(200, 8, f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", ln=True)
    pdf.ln(10)
    
    # Summary Statistics
    pdf.set_font("Arial", "B", 12)
    pdf.cell(200, 10, "SUMMARY STATISTICS", ln=True)
    pdf.set_font("Arial", "", 11)
    pdf.cell(200, 8, f"Total Log Entries:  {stats['total']}", ln=True)
    pdf.cell(200, 8, f"ERROR Count:        {stats['error']}", ln=True)
    pdf.cell(200, 8, f"WARNING Count:      {stats['warning']}", ln=True)
    pdf.cell(200, 8, f"INFO Count:         {stats['info']}", ln=True)
    pdf.cell(200, 8, f"UNKNOWN Count:      {stats['unknown']}", ln=True)
    pdf.ln(5)
    
    # Percentages
    if stats['total'] > 0:
        pdf.cell(200, 8, f"ERROR Percentage:   {(stats['error']/stats['total'])*100:.1f}%", ln=True)
        pdf.cell(200, 8, f"WARNING Percentage: {(stats['warning']/stats['total'])*100:.1f}%", ln=True)
        pdf.cell(200, 8, f"INFO Percentage:    {(stats['info']/stats['total'])*100:.1f}%", ln=True)
    pdf.ln(10)
    
    # Top Errors
    pdf.set_font("Arial", "B", 12)
    pdf.cell(200, 10, "TOP 5 MOST COMMON ERRORS", ln=True)
    pdf.set_font("Arial", "", 10)
    
    error_messages = {}
    for entry in log_entries:
        if entry['level'] == 'ERROR':
            msg = entry['message'][:50]
            error_messages[msg] = error_messages.get(msg, 0) + 1
    
    top_errors = sorted(error_messages.items(), key=lambda x: x[1], reverse=True)[:5]
    
    if top_errors:
        for i, (msg, count) in enumerate(top_errors, 1):
            pdf.cell(200, 6, f"{i}. [{count}x] {msg}", ln=True)
    else:
        pdf.cell(200, 6, "No errors found.", ln=True)
    pdf.ln(10)
    
    # Hourly Distribution
    pdf.set_font("Arial", "B", 12)
    pdf.cell(200, 10, "HOURLY DISTRIBUTION", ln=True)
    pdf.set_font("Arial", "", 9)
    
    hour_count = {}
    for entry in log_entries:
        if entry.get('time'):
            hour = entry['time'][:2]
            hour_count[hour] = hour_count.get(hour, 0) + 1
    
    for hour in sorted(hour_count.keys()):
        bar = "#" * min(hour_count[hour] // 5, 30)
        pdf.cell(200, 5, f"  {hour}:00  {bar} ({hour_count[hour]})", ln=True)
    pdf.ln(10)
    
    # Save PDF
    pdf_filename = f"log_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
    pdf.output(pdf_filename)
    print(f"  PDF report saved to '{pdf_filename}'")
    
    return pdf_filename



# --------------------------------------------------------------------------


#   GENERATE REPORT  

def generate_report(log_entries, filename):
    """Generate and save report to file (TXT, CSV, Charts, PDF)"""
    print("\n--- GENERATE REPORT ---")
    
    if not log_entries:
        print("   No log entries to generate report.")
        return
    
    # Calculate statistics
    total = len(log_entries)
    error_count = sum(1 for e in log_entries if e['level'] == 'ERROR')
    warning_count = sum(1 for e in log_entries if e['level'] == 'WARNING')
    info_count = sum(1 for e in log_entries if e['level'] == 'INFO')
    unknown_count = sum(1 for e in log_entries if e['level'] == 'UNKNOWN')
    
    stats = {
        'total': total,
        'error': error_count,
        'warning': warning_count,
        'info': info_count,
        'unknown': unknown_count
    }
    
    # Generate TXT Report
    txt_filename = f"report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    with open(txt_filename, 'w', encoding='utf-8') as file:
        file.write("="*60 + "\n")
        file.write("SYSTEM LOG ANALYSIS REPORT\n")
        file.write("="*60 + "\n")
        file.write(f"Source File: {filename}\n")
        file.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        file.write(f"Total Log Entries:  {total}\n")
        file.write(f"ERROR Count:        {error_count}\n")
        file.write(f"WARNING Count:      {warning_count}\n")
        file.write(f"INFO Count:         {info_count}\n")
        file.write(f"UNKNOWN Count:      {unknown_count}\n")
    print(f"  TXT report saved to '{txt_filename}'")
    
    # Generate CSV Report
    csv_filename = f"report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    with open(csv_filename, 'w', encoding='utf-8') as file:
        file.write("Level,Count,Percentage\n")
        if total > 0:
            file.write(f"ERROR,{error_count},{(error_count/total)*100:.1f}\n")
            file.write(f"WARNING,{warning_count},{(warning_count/total)*100:.1f}\n")
            file.write(f"INFO,{info_count},{(info_count/total)*100:.1f}\n")
            file.write(f"UNKNOWN,{unknown_count},{(unknown_count/total)*100:.1f}\n")
    print(f"  CSV report saved to '{csv_filename}'")
    
    # Generate Visual Charts
    print("\n--- GENERATING VISUAL CHARTS ---")
    chart_filename = generate_charts(stats)
    
    # Generate PDF Report
    print("\n--- GENERATING PDF REPORT ---")
    pdf_filename = generate_pdf_report(stats, log_entries, filename)
    
    # Display summary
    print("\n" + "="*50)
    print("           REPORTS GENERATED SUCCESSFULLY")
    print("="*50)
    print(f"1. TXT Report:  {txt_filename}")
    print(f"2. CSV Report:  {csv_filename}")
    print(f"3. Chart Image: {chart_filename}")
    print(f"4. PDF Report:  {pdf_filename}")
    print("="*50)