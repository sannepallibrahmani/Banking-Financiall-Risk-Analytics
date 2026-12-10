import pandas as pd
import numpy as np
from faker import Faker
import random
 
# -----------------------
# Reproducibility
# -----------------------
 
random.seed(42)
np.random.seed(42)
Faker.seed(42)
 
fake = Faker("en_IN")
 
# -----------------------
# Branch Dataset
# -----------------------
 
cities = [
    "Hyderabad",
    "Mumbai",
    "Delhi",
    "Bengaluru",
    "Chennai",
    "Pune",
    "Kolkata",
    "Ahmedabad"
]
 
regions = [
    "South",
    "West",
    "North",
    "East"
]
 
branches = []
 
for i in range(1, 21):
    branches.append({
        "Branch_ID": f"BR{i:03}",
        "Branch_Name": f"Fictional Branch {i}",
        "City": random.choice(cities),
        "Region": random.choice(regions)
    })
 
branch_df = pd.DataFrame(branches)
 
# -----------------------
# Customer Dataset
# -----------------------
 
employment_types = [
    "Salaried",
    "Self-Employed",
    "Business Owner",
    "Government Employee",
    "Freelancer"
]
 
customers = []
 
for i in range(1, 501):
 
    customers.append({
        "Customer_ID": f"CUST{i:04}",
        "Customer_Name": fake.name(),
        "Age": random.randint(21, 65),
        "Employment_Type": random.choice(employment_types),
        "Monthly_Income": round(random.uniform(15000, 250000), 2),
        "City": random.choice(cities),
        "Branch_ID": random.choice(branch_df["Branch_ID"].tolist())
    })
 
customer_df = pd.DataFrame(customers)
 
print("\nCustomer Dataset")
print(customer_df.head())
 
print("\nTotal Customers:")
print(len(customer_df))
print("\nUnique Customer IDs:")
print(customer_df["Customer_ID"].nunique())
print("\nValid Branch IDs Assigned:")
 
print(
    customer_df["Branch_ID"]
    .isin(branch_df["Branch_ID"])
    .all()
)
 
# -----------------------
# Loan Dataset
# -----------------------
 
loan_types = [
    "Personal",
    "Home",
    "Vehicle"
]
 
loan_statuses = [
    "Approved",
    "Rejected",
    "Pending"
]
 
loans = []
 
for i in range(1, 701):
 
    customer = customer_df.sample(1).iloc[0]
 
    loan_amount = round(
        random.uniform(50000, 5000000),
        2
    )
 
    interest_rate = round(
        random.uniform(6.5, 18.0),
        2
    )
 
    tenure = random.choice([
        12, 24, 36, 48, 60, 84, 120, 180, 240
    ])
 
    emi = round(
        loan_amount / tenure,
        2
    )
 
    loans.append({
        "Loan_ID": f"LN{i:06}",
        "Customer_ID": customer["Customer_ID"],
        "Loan_Type": random.choice(loan_types),
        "Loan_Amount": loan_amount,
        "Interest_Rate": interest_rate,
        "Loan_Tenure_Months": tenure,
        "EMI_Amount": emi,
        "Application_Date": fake.date_between(
            start_date="-4y",
            end_date="today"
        ),
        "Loan_Status": random.choice(loan_statuses),
        "Branch_ID": customer["Branch_ID"]
    })
 
loan_df = pd.DataFrame(loans)
 
print("\nLoan Dataset")
print(loan_df.head())
print("\nTotal Loans:")
print(len(loan_df))
print("\nUnique Loan IDs:")
print(loan_df["Loan_ID"].nunique())
valid_customer_ids = loan_df["Customer_ID"].isin(
    customer_df["Customer_ID"]
).all()
 
print("\nAll Loans Have Valid Customers:")
print(valid_customer_ids)
 
valid_branch_ids = loan_df["Branch_ID"].isin(
    branch_df["Branch_ID"]
).all()
 
print("\nAll Loans Have Valid Branches:")
print(valid_branch_ids)
 
# -----------------------
# Repayment Dataset
# -----------------------
 
repayments = []
 
payment_statuses = [
    "Paid",
    "Partially Paid",
    "Missed",
    "Pending"
]
 
for i in range(1, 3001):
 
    loan = loan_df.sample(1).iloc[0]
 
    amount_due = round(
        loan["EMI_Amount"],
        2
    )
 
    status = random.choice(payment_statuses)
 
    if status == "Paid":
        amount_paid = amount_due
 
    elif status == "Partially Paid":
        amount_paid = round(
            amount_due * random.uniform(0.30, 0.90),
            2
        )
 
    else:
        amount_paid = 0
 
    due_date = fake.date_between(
        start_date="-2y",
        end_date="today"
    )
 
    if status == "Paid":
        payment_date = due_date + pd.Timedelta(
            days=random.randint(-2, 15)
        )
 
    elif status == "Partially Paid":
        payment_date = due_date + pd.Timedelta(
            days=random.randint(5, 30)
        )
 
    else:
        payment_date = pd.NaT
 
    repayments.append({
        "Repayment_ID": f"RP{i:06}",
        "Loan_ID": loan["Loan_ID"],
        "Due_Date": due_date,
        "Payment_Date": payment_date,
        "Amount_Due": amount_due,
        "Amount_Paid": amount_paid,
        "Payment_Status": status
    })
 
repayment_df = pd.DataFrame(repayments)
 
print("\nRepayment Dataset")
print(repayment_df.head())
 
print("\nTotal Repayments:")
print(len(repayment_df))
 
print("\nUnique Repayment IDs:")
print(repayment_df["Repayment_ID"].nunique())
valid_loans = repayment_df["Loan_ID"].isin(
    loan_df["Loan_ID"]
).all()
 
print("\nAll Repayment Loan IDs Valid:")
print(valid_loans)
 
print("\nRepayment Validation")
 
print("Total Repayments:")
print(len(repayment_df))
 
print("\nUnique Repayment IDs:")
print(repayment_df["Repayment_ID"].nunique())
 
print("\nValid Loan References:")
print(
    repayment_df["Loan_ID"]
    .isin(loan_df["Loan_ID"])
    .all()
)
    #Missing Income values
customer_df.loc[
    customer_df.sample(10, random_state=42).index,
    "Monthly_Income"
] = np.nan
    #Missing city values
customer_df.loc[
    customer_df.sample(5, random_state=21).index,
    "City"
] = np.nan
    #Duplicate customers
duplicate_rows = customer_df.sample(
    5,
    random_state=8
)
   
customer_df = pd.concat(
    [customer_df, duplicate_rows],
    ignore_index=True
)
    #Inconsistent Loan Status labels
loan_df.loc[
    loan_df.sample(5, random_state=9).index,
    "Loan_Status"
] = "approved"
 
loan_df.loc[
    loan_df.sample(5, random_state=10).index,
    "Loan_Status"
] = "APPROVED"
 
    #Unusual Income Values
customer_df.loc[
    customer_df.sample(3, random_state=55).index,
    "Monthly_Income"
] = 9999999
    #Missing payment Dates
repayment_df.loc[
    repayment_df.sample(20, random_state=7).index,
    "Payment_Date"
] = pd.NaT
 
print("\nDATA QUALITY ISSUES CREATED")
 
print("Missing Income Values:",
      customer_df["Monthly_Income"].isnull().sum())
 
print("Missing City Values:",
      customer_df["City"].isnull().sum())
 
print("Duplicate Customer Records:",
      customer_df.duplicated(
          subset=["Customer_ID"]
      ).sum())
 
print("Missing Payment Dates:",
      repayment_df["Payment_Date"].isnull().sum())
 
output_file = "Banking_Risk_Analysis_Raw.xlsx"
 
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
 
print("\nWorkbook Created Successfully")
print(output_file)
 