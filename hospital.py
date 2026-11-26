
import mysql.connector
from datetime import datetime

class Hospital_db:

    def __init__(self):
        try:
            self.con = mysql.connector.connect(
                user="root",
                password="root",
                host="localhost",
                database="hospital_management"
            )
            print("Database Connected Successfully")
        except:
            self.con = None
            print("Connection failed")

    def create(self, name, age, phone, department, doctor, date):
        try:
            cursor = self.con.cursor()

            query = """INSERT INTO patients
            (patient_name, age, phone, department, doctor_name, appointment_date)
            VALUES (%s,%s,%s,%s,%s,%s)"""

            data = (name, age, phone, department, doctor, date)

            cursor.execute(query, data)
            self.con.commit()

            print("Patient Registered Successfully")
            cursor.close()

        except:
            print("Failed to Register Patient")


    def read(self, start, end):
        try:
            cursor = self.con.cursor()

            query = """SELECT * FROM patients
            WHERE appointment_date BETWEEN %s AND %s
            ORDER BY appointment_date"""

            data = (start, end)

            cursor.execute(query, data)
            records = cursor.fetchall()

            if records:
                for row in records:
                    print(row)
            else:
                print("No Records Found")

            cursor.close()

        except:
            print("Failed to Read")


    def retrieve(self, search):
        try:
            cursor = self.con.cursor()

            query = """SELECT * FROM patients
            WHERE CAST(patient_id AS CHAR) LIKE %s
            OR patient_name LIKE %s
            OR doctor_name LIKE %s"""

            data = ("%" + search + "%",
                    "%" + search + "%",
                    "%" + search + "%")

            cursor.execute(query, data)
            records = cursor.fetchall()

            if records:
                for row in records:
                    print(row)
            else:
                print("No Records Found")

            cursor.close()

        except:
            print("Failed to Search")


    def update(self, id, date):
        try:
            cursor = self.con.cursor()

            query = "UPDATE patients SET appointment_date=%s WHERE patient_id=%s"
            data = (date, id)

            cursor.execute(query, data)
            self.con.commit()

            if cursor.rowcount > 0:
                print("Appointment Updated Successfully")
            else:
                print("No Record Found")

            cursor.close()

        except:
            print("Failed to Update")


    def delete(self, id):
        try:
            cursor = self.con.cursor()

            query = "DELETE FROM patients WHERE patient_id=%s"
            data = (id,)

            cursor.execute(query, data)
            self.con.commit()

            if cursor.rowcount > 0:
                print("Patient Deleted Successfully")
            else:
                print("No Record Found")

            cursor.close()

        except:
            print("Failed to Delete")


    def summary(self):
        try:
            cursor = self.con.cursor()

            query = "SELECT COUNT(*), AVG(age) FROM patients"
            cursor.execute(query)

            result = cursor.fetchone()

            print("Total Patients:", result[0])
            print("Average Age:", result[1])

            query = """SELECT department, COUNT(*)
            FROM patients GROUP BY department"""

            cursor.execute(query)
            records = cursor.fetchall()

            print("Department Summary:")

            for row in records:
                print(row)

            cursor.close()

        except:
            print("Failed to Display Summary")



p = Hospital_db()

if p.con is None:
    exit()

while(1):

    print("\n----- HOSPITAL PATIENT MANAGEMENT -----")
    print("1. Register Patient")
    print("2. View Appointments")
    print("3. Search Patient")
    print("4. Update Appointment Date")
    print("5. Delete Patient Record")
    print("6. Department Summary")
    print("7. Exit")

    ch = int(input("Enter your choice:"))

    if ch == 1:

        n = input("Enter patient name:")
        a = int(input("Enter age:"))

        if a <= 0 or a > 120:
            print("Invalid Age")
            continue

        ph = input("Enter phone:")
        d = input("Enter department:")
        doc = input("Enter doctor name:")
        date = input("Enter appointment date (YYYY-MM-DD):")

        try:
            datetime.strptime(date, "%Y-%m-%d")
            p.create(n, a, ph, d, doc, date)
        except ValueError:
            print("Invalid Date Format")

    elif ch == 2:

        start = input("Enter start date (YYYY-MM-DD):")
        end = input("Enter end date (YYYY-MM-DD):")

        try:
            datetime.strptime(start, "%Y-%m-%d")
            datetime.strptime(end, "%Y-%m-%d")

            if start > end:
                print("Invalid Date Range")
            else:
                p.read(start, end)

        except ValueError:
            print("Invalid Date Format")

    elif ch == 3:

        s = input("Enter Patient ID or Patient Name or Doctor Name:")
        p.retrieve(s)

    elif ch == 4:

        i = int(input("Enter Patient ID:"))
        date = input("Enter New Appointment Date (YYYY-MM-DD):")

        try:
            datetime.strptime(date, "%Y-%m-%d")
            p.update(i, date)
        except ValueError:
            print("Invalid Date Format")

    elif ch == 5:

        i = int(input("Enter Patient ID:"))
        confirm = input("Are you sure you want to delete? (yes/no):")

        if confirm.lower() == "yes":
            p.delete(i)
        else:
            print("Deletion Cancelled")

    elif ch == 6:

        p.summary()

    elif ch == 7:

        p.con.close()
        print("Thank You")
        break

    else:
        print("Invalid Input")
