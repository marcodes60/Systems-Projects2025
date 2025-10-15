import csv
from datetime import datetime
import os

ATTENDANCE_FILE = "attendance.csv"

def load_attendance():
    """Load attendance records from CSV file"""
    if not os.path.exists(ATTENDANCE_FILE):
        return []
    
    with open(ATTENDANCE_FILE, 'r') as f:
        reader = csv.reader(f)
        return list(reader)

def save_attendance(records):
    """Save attendance records to CSV file"""
    with open(ATTENDANCE_FILE, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerows(records)

def check_in():
    """Record check-in time for a user"""
    name = input("Enter your name: ").strip().title()
    now = datetime.now()
    date = now.strftime("%Y-%m-%d")
    time_in = now.strftime("%H:%M:%S")
    
    records = load_attendance()
    records.append([name, date, time_in, ""])
    save_attendance(records)
    print(f"Checked in {name} at {time_in}")

def check_out():
    """Record check-out time for a user"""
    name = input("Enter your name: ").strip().title()
    records = load_attendance()
    now = datetime.now().strftime("%H:%M:%S")
    
    # Find latest check-in without check-out
    for row in reversed(records):
        if row[0] == name and row[3] == "":
            row[3] = now
            save_attendance(records)
            print(f"Checked out {name} at {now}")
            return
    
    print(f"No active check-in found for {name}")

def view_attendance():
    """Display all attendance records"""
    records = load_attendance()
    if not records:
        print("No attendance records found")
        return
    
    print("\nAttendance Records:")
    print("{:<20} {:<12} {:<10} {:<10}".format(
        "Name", "Date", "Check-in", "Check-out"))
    
    for row in records:
        checkout = row[3] if row[3] else "N/A"
        print("{:<20} {:<12} {:<10} {:<10}".format(
            row[0], row[1], row[2], checkout))

def main():
    while True:
        print("\nAttendance System")
        print("1. Check-in")
        print("2. Check-out")
        print("3. View Attendance")
        print("4. Exit")
        
        choice = input("Enter choice (1-4): ").strip()
        
        if choice == '1':
            check_in()
        elif choice == '2':
            check_out()
        elif choice == '3':
            view_attendance()
        elif choice == '4':
            print("Exiting system...")
            break
        else:
            print("Invalid choice. Please enter 1-4")

if __name__ == "__main__":
    main()
bz