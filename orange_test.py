def is_safe_report(levels):

    if len(levels) < 2:
        return True
    
    differences = []
    for i in range(len(levels) - 1):
        diff = levels[i + 1] - levels[i]
        differences.append(diff)
    
    all_increasing = all(diff > 0 for diff in differences)
    all_decreasing = all(diff < 0 for diff in differences)
    
    if not (all_increasing or all_decreasing):
        return False
    
    for diff in differences:
        abs_diff = abs(diff)
        if abs_diff < 1 or abs_diff > 3:
            return False
    
    return True


def count_safe_reports(data):

    lines = data.strip().split('\n')
    reports = []
    for line in lines:
        levels = list(map(int, line.split()))
        reports.append(levels)
    
    safe_count = 0
    for i, report in enumerate(reports, 1):
        is_safe = is_safe_report(report)
        status = "✅ SAFE" if is_safe else "❌ UNSAFE"
        print(f"Report {i}: {report} → {status}")
        if is_safe:
            safe_count += 1
    
    return safe_count


example_data = """7 6 4 2 1
1 2 7 8 9
9 7 6 2 1
1 3 2 4 5
8 6 4 4 1
1 3 6 7 9"""

result = count_safe_reports(example_data)
print(f"Number of safe reports in example: {result}")
print()

