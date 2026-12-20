"""
Lab 1: Python Essentials — Files, APIs & JSON
Student: Nadir Hussain
Roll No: 25MVCSER0415
Subject: Fundamentals of Artificial Intelligence & Data Analytics Lab
"""

import csv
import json
import requests
from typing import List, Dict, Any


def read_student_records(csv_file: str) -> List[Dict[str, Any]]:
    """Read student records from CSV file."""
    students = []
    with open(csv_file, 'r', newline='', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            students.append(row)
    return students


def compute_totals_and_grades(students: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Compute per-student totals and assign grades."""
    for student in students:
        # Convert marks to integers
        marks = {
            'python': int(student.get('python', 0)),
            'math': int(student.get('math', 0)),
            'data_science': int(student.get('data_science', 0)),
            'ai': int(student.get('ai', 0))
        }
        
        # Calculate total
        total = sum(marks.values())
        student['total'] = total
        
        # Calculate percentage
        percentage = (total / 400) * 100
        student['percentage'] = round(percentage, 2)
        
        # Assign grade
        if percentage >= 90:
            student['grade'] = 'A+'
        elif percentage >= 80:
            student['grade'] = 'A'
        elif percentage >= 70:
            student['grade'] = 'B+'
        elif percentage >= 60:
            student['grade'] = 'B'
        elif percentage >= 50:
            student['grade'] = 'C'
        else:
            student['grade'] = 'F'
    
    return students


def fetch_supplementary_data() -> Dict[str, Any]:
    """Fetch supplementary data from a public REST API."""
    try:
        # Using JSONPlaceholder as a sample public API
        response = requests.get('https://jsonplaceholder.typicode.com/users')
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        print(f"Error fetching API data: {e}")
        return []


def combine_and_save(students: List[Dict[str, Any]], api_data: List[Dict[str, Any]], output_file: str):
    """Combine student records with API data and save to JSON."""
    # Create combined data structure
    combined_data = {
        'students': students,
        'supplementary_data': api_data[:5],  # Limit to first 5 records for brevity
        'metadata': {
            'total_students': len(students),
            'api_source': 'JSONPlaceholder',
            'lab': 'FAIDA Lab 1'
        }
    }
    
    # Save to JSON file
    with open(output_file, 'w', encoding='utf-8') as file:
        json.dump(combined_data, file, indent=2)
    
    print(f"Combined data saved to {output_file}")


def main():
    """Main function to execute Lab 1."""
    print("=== FAIDA Lab 1: Python Essentials — Files, APIs & JSON ===\n")
    
    # Step 1: Read student records
    print("Step 1: Reading student records from CSV...")
    students = read_student_records('students.csv')
    print(f"Read {len(students)} student records.\n")
    
    # Step 2: Compute totals and grades
    print("Step 2: Computing totals and grades...")
    students = compute_totals_and_grades(students)
    print("Computation complete.\n")
    
    # Display results
    print("Student Results:")
    print("-" * 70)
    for student in students:
        print(f"{student['name']}: Total={student['total']}, "
              f"Percentage={student['percentage']}%, Grade={student['grade']}")
    print()
    
    # Step 3: Fetch supplementary data from API
    print("Step 3: Fetching supplementary data from API...")
    api_data = fetch_supplementary_data()
    print(f"Fetched {len(api_data)} records from API.\n")
    
    # Step 4: Combine and save to JSON
    print("Step 4: Combining data and saving to JSON...")
    combine_and_save(students, api_data, 'student_results.json')
    print("Process complete!")


if __name__ == "__main__":
    main()
