import csv

with open("access_review.csv") as f:
    reader = csv.DictReader(f)

    print("ACCESS REVIEW REPORT")
    print("=" * 40)

    for user in reader:
        fullname = user["firstname"] + " " + user["lastname"]

        print(f"User: {fullname}")
        print(f"Role: {user['role']}")
        print(f"Access: {user['access']}")
        print(f"Decision: {user['decision']}")

        if user["decision"] == "Remove":
            print("Action Required: Revoke Access")
        else:
            print("Action Required: No Change")

        print("-" * 40)