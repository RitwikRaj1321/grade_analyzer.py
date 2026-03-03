def process_scores(students):
    """Task 1: Calculate the average score for each student."""
    averages = {}
    for name, scores in students.items():
        # Calculate average and round to 2 decimal places
        avg = sum(scores) / len(scores) if scores else 0
        averages[name] = round(float(avg), 2)
    return averages

def classify_grades(averages):
    """Task 2: Assign a letter grade based on thresholds."""
    # Defining thresholds inside the function as requested
    grade_scale = {
        'A': 90,
        'B': 75,
        'C': 60
    }
    
    classified = {}
    for name, avg in averages.items():
        if avg >= grade_scale['A']:
            grade = 'A'
        elif avg >= grade_scale['B']:
            grade = 'B'
        elif avg >= grade_scale['C']:
            grade = 'C'
        else:
            grade = 'F'
        
        classified[name] = (avg, grade)
    return classified

def generate_report(classified, passing_avg=70):
    """Task 3: Print a formatted report and return the number of passing students."""
    print(f"{'='*5} Student Grade Report {'='*5}")
    
    passed_count = 0
    total_students = len(classified)
    
    for name, (avg, grade) in classified.items():
        # Determine status based on the passing_avg threshold
        status = "PASS" if avg >= passing_avg else "FAIL"
        if status == "PASS":
            passed_count += 1
            
        # Format: Name | Avg: 00.00 | Grade: X | Status: XXXX
        print(f"{name:<10} | Avg: {avg:>6.2f} | Grade: {grade} | Status: {status}")
        
    print("=" * 32)
    print(f"Total Students : {total_students}")
    print(f"Passed         : {passed_count}")
    print(f"Failed         : {total_students - passed_count}")
    
    return passed_count

if __name__ == "__main__":
    
    student_data = {
        "ritwik": [85, 90, 82, 88], # Average: 86.25
        "raj": [60, 65, 60, 65],   # Average: 62.50
        "kohli": [95, 98, 92, 100] # Average: 96.25
    }
    
    # Sequence of function calls
    avg_scores = process_scores(student_data)
    graded_data = classify_grades(avg_scores)
    pass_total = generate_report(graded_data, passing_avg=60)