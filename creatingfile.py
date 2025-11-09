import csv
import random
from datetime import datetime, timedelta

def generate_data():
    
    first_names = ['John', 'Jane', 'Michael', 'Emily', 'David', 'Sarah', 'Robert', 'Lisa']
    last_names = ['Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Garcia', 'Miller']
    positions = ['Developer', 'Manager', 'Analyst', 'Designer', 'HR Specialist']
    
    employees = []
    
    for i in range(1, 51):
        employee = {
            'ID': i,
            'Name': f'{random.choice(first_names)} {random.choice(last_names)}',
            'Age': random.randint(23, 60),
            'Position': random.choice(positions),
            'Salary': random.randint(40000, 100000),
            'HireDate': (datetime.now() - timedelta(days=random.randint(1, 1825))).strftime('%Y-%m-%d')
        }
        employees.append(employee)
    
    with open('employees.csv', 'w', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames=employees[0].keys())
        writer.writeheader()
        writer.writerows(employees)
    
    print("File created")

if __name__ == "__main__":
    generate_data()