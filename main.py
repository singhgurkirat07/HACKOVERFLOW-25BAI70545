from issue_manager import create_issue, get_all_issues, update_issue_status

def menu():
    while True:
        print("\n==== Hostel Issue Tracker (CLI) ====")
        print("1. Report Issue")
        print("2. View All Issues")
        print("3. Update Issue Status")
        print("4. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            student_uid = input("Enter student UID: ").strip()
            category = input("Enter category: ").strip()
            description = input("Enter issue description: ").strip()

            issue, error = create_issue(category, description, student_uid)

            if error:
                print("Error:", error)
            else:
                print("Issue created successfully:")
                print(issue)

        elif choice == "2":
            issues = get_all_issues()

            if not issues:
                print("No issues found.")
            else:
                for issue in issues:
                    print(issue)

        elif choice == "3":
            try:
                issue_id = int(input("Enter issue ID: "))
                status = input("Enter new status (Open/In Progress/Resolved): ").strip()

                issue = update_issue_status(issue_id, status)

                if issue:
                    print("Issue updated successfully:")
                    print(issue)
                else:
                    print("Issue not found.")

            except ValueError:
                print("Invalid input.")

        elif choice == "4":
            print("Exiting...")
            break

        else:
            print("Invalid choice!")

if __name__ == "__main__":
    menu()
