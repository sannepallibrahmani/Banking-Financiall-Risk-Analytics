import pandas as pd
import random
from faker import Faker
from datetime import timedelta

fake = Faker()

# =========================
# BRANCH DETAILS (20)
# =========================

regions = ["North", "South", "East", "West"]

cities = [
    "Hyderabad",
    "Bengaluru",
    "Chennai",
    "Mumbai",
    "Delhi",
    "Pune",
    "Kolkata",
    "Ahmedabad"
]

branch_records = []

for i in range(1, 21):
    branch_records.append({
        "Branch_ID": f"BR{i:03d}",
        "Branch_Name": f"Prime Branch {i}",
        "City": random.choice(cities),
        "Region": random.choice(regions)
    })

branch_df = pd.DataFrame(branch_records)

# =========================
# CUSTOMER DETAILS (500)
# =========================

employment_types = [
    "Salaried",
    "Business",
    "Self-Employed",
    "Government Employee"
]

customer_records = []

for i in range(1, 501):
    customer_records.append({
        "Customer_ID": f"CUST{i:05d}",
        "Customer_Name": fake.name(),
        "Age": random.randint(21, 65),
        "Employment_Type": random.choice(employment_types),
        "Monthly_Income": random.randint(25000, 200000),
        "City": random.choice(cities),
        "Branch_ID": random.choice(branch_df["Branch_ID"].tolist())
    })

customer_df = pd.DataFrame(customer_records)

# =========================
# LOAN APPLICATIONS (700)
# =========================

loan_types = [
    "Home Loan",
    "Car Loan",
    "Personal Loan",
    "Education Loan",
    "Business Loan"
]

loan_statuses = [
    "Approved",
    "Pending",
    "Rejected"
]

loan_records = []

for i in range(1, 701):

    loan_amount = random.randint(50000, 2000000)

    interest_rate = round(
        random.uniform(6.5, 15.5),
        2
    )

    tenure = random.choice([
        12, 24, 36, 48, 60, 84, 120
    ])

    emi = round(
        (loan_amount * (1 + interest_rate / 100))
        / tenure,
        2
    )

    loan_records.append({
        "Loan_ID": f"LN{i:05d}",
        "Customer_ID": random.choice(
            customer_df["Customer_ID"].tolist()
        ),
        "Loan_Type": random.choice(loan_types),
        "Loan_Amount": loan_amount,
        "Interest_Rate": interest_rate,
        "Loan_Tenure_Months": tenure,
        "EMI_Amount": emi,
        "Application_Date": fake.date_between(
            start_date="-3y",
            end_date="today"
        ),
        "Loan_Status": random.choice(
            loan_statuses
        ),
        "Branch_ID": random.choice(
            branch_df["Branch_ID"].tolist()
        )
    })

loan_df = pd.DataFrame(loan_records)

# =========================
# REPAYMENT HISTORY (3000)
# =========================

repayment_records = []

loan_ids = loan_df["Loan_ID"].tolist()

for i in range(1, 3001):

    loan_id = random.choice(loan_ids)

    due_date = fake.date_between(
        start_date="-2y",
        end_date="today"
    )

    amount_due = random.randint(
        5000,
        50000
    )

    payment_status = random.choice([
        "Paid",
        "Late",
        "Missed"
    ])

    if payment_status == "Paid":
        amount_paid = amount_due
        payment_date = due_date

    elif payment_status == "Late":
        amount_paid = amount_due
        payment_date = due_date + timedelta(
            days=random.randint(1, 15)
        )

    else:
        amount_paid = 0
        payment_date = None

    repayment_records.append({
        "Repayment_ID": f"RP{i:06d}",
        "Loan_ID": loan_id,
        "Due_Date": due_date,
        "Payment_Date": payment_date,
        "Amount_Due": amount_due,
        "Amount_Paid": amount_paid,
        "Payment_Status": payment_status
    })

repayment_df = pd.DataFrame(repayment_records)

# =========================
# CREATE EXCEL WORKBOOK
# =========================

output_file = "Banking_Risk_Dataset.xlsx"

with pd.ExcelWriter(
    output_file,
    engine="openpyxl"
) as writer:

    customer_df.to_excel(
        writer,
        sheet_name="Customer_Details",
        index=False
    )

    loan_df.to_excel(
        writer,
        sheet_name="Loan_Applications",
        index=False
    )

    repayment_df.to_excel(
        writer,
        sheet_name="Repayment_History",
        index=False
    )

    branch_df.to_excel(
        writer,
        sheet_name="Branch_Details",
        index=False
    )

print("=" * 50)
print("BANKING DATASET CREATED SUCCESSFULLY")
print("=" * 50)
print("Customer_Details :", len(customer_df))
print("Loan_Applications :", len(loan_df))
print("Repayment_History :", len(repayment_df))
print("Branch_Details :", len(branch_df))
print("=" * 50)
print("Excel File Saved As:", output_file)
print("=" * 50)