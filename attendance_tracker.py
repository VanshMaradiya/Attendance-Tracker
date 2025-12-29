import psycopg2

REPORT_FILE = "attendance_report.txt"


# DATABASE CONFIG

DB_CONFIG = {
    "host": "localhost",
    "database": "employee_attendance",
    "user": "postgres",
    "password": "1234"
}


def get_db_connection():
    return psycopg2.connect(**DB_CONFIG)



# TAKE USER INPUT

def take_user_input():
    employees = []

    while True:
        emp_id = input("Enter Employee ID (or 'q' to quit): ")
        if emp_id.lower() == "q":
            break

        name = input("Enter Employee Name: ")

        status = input("Enter Status (Present/Absent): ").strip().lower()
        if status not in ("present", "absent"):
            print("Invalid status. Use Present or Absent.")
            continue

        employees.append((emp_id, name, status))

    return employees



# SAVE TO DATABASE

def save_to_database(employees):
    conn = get_db_connection()
    cursor = conn.cursor()

    query = """
        INSERT INTO employee_attendance (emp_id, name, status)
        VALUES (%s, %s, %s)
    """

    for emp in employees:
        cursor.execute(query, emp)

    conn.commit()
    cursor.close()
    conn.close()



# READ FROM DATABASE

def read_from_database():
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT emp_id, name, status FROM employee_attendance")
    data = cursor.fetchall()

    cursor.close()
    conn.close()
    return data



# PROCESS ATTENDANCE

def process_attendance(data):
    total = len(data)
    present = 0
    absent = 0
    present_names = []

    for emp_id, name, status in data:
        if status == "present":
            present += 1
            present_names.append(name)
        else:
            absent += 1

    return total, present, absent, present_names



# WRITE REPORT FILE

def write_report(total, present, absent, present_names):
    with open(REPORT_FILE, "w") as file:
        file.write(f"Total Employees: {total}\n")
        file.write(f"Present: {present}\n")
        file.write(f"Absent: {absent}\n\n")

        file.write("Present Employees:\n")
        for name in present_names:
            file.write(f"- {name}\n")



# MAIN

def main():
    employees = take_user_input()

    if not employees:
        print("No data entered.")
        return

    save_to_database(employees)

    data = read_from_database()
    total, present, absent, present_names = process_attendance(data)

    write_report(total, present, absent, present_names)

    print("\nAttendance stored in PostgreSQL")
    print("Report generated in attendance_report.txt")


if __name__ == "__main__":
    main()
