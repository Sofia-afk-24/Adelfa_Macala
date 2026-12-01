def get_valid_score(prompt):
    while True:
        score = int(input(prompt))
        if 0 <= score <= 10:
            return score
        print("Invalid score! Enter a score from 0 to 10.")

scores = []

for i in range(1, 6):
    valid_score = get_valid_score(f"Enter Score {i}: ")
    scores.append(valid_score)

print(f"Original Scores: {scores}")

backup_scores = scores.copy()
print("Backup successfully created.")

while True:
    print("\n===== JACKSTONES SCORE MENU =====")
    print("1. Display Scores")
    print("2. Add Score")
    print("3. Insert Score")
    print("4. Remove Score")
    print("5. Remove Last Score")
    print("6. Search Score")
    print("7. Generate Statistics")
    print("8. Sort Scores")
    print("9. Reverse Scores")
    print("10. Clear Scores")
    print("11. Restore Original Scores")
    print("12. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        print(f"Current Scores: {scores}")

    elif choice == 2:
        new_score = get_valid_score("Enter score to add: ")
        scores.append(new_score)
        print(f"Updated Scores: {scores}")

    elif choice == 3:
        new_score = get_valid_score("Enter score to insert: ")
        while True:
            idx = int(input(f"Enter index (0 to {len(scores)}): "))
            if 0 <= idx <= len(scores):
                scores.insert(idx, new_score)
                print(f"Updated Scores: {scores}")
                break
            print(f"Invalid index! Enter an index from 0 to {len(scores)}.")

    elif choice == 4:
        if len(scores) == 0:
            print("The score list is empty.")
        else:
            target = int(input("Enter score to remove: "))
            if target in scores:
                scores.remove(target)
                print(f"Updated Scores: {scores}")
            else:
                print("Score not found.")

    elif choice == 5:
        if len(scores) == 0:
            print("The score list is empty.")
        else:
            removed = scores.pop()
            print(f"Removed Last Score: {removed}")
            print(f"Updated Scores: {scores}")

    elif choice == 6:
        if len(scores) == 0:
            print("The score list is empty.")
        else:
            target = int(input("Enter score to search: "))
            count = scores.count(target)
            if count > 0:
                print(f"Number of Occurrences: {count}")
                print(f"First Index: {scores.index(target)}")
            else:
                print("Score not found.")

    elif choice == 7:
        if len(scores) == 0:
            print("No scores available to generate statistics.")
        else:
            count = len(scores)
            total = sum(scores)
            average = total / count
            print("===== SCORE STATISTICS =====")
            print(f"Scores: {scores}")
            print(f"Number of Scores: {count}")
            print(f"Total Score: {total}")
            print(f"Average Score: {average:.2f}")
            print(f"Highest Score: {max(scores)}")
            print(f"Lowest Score: {min(scores)}")

    elif choice == 8:
        if len(scores) == 0:
            print("The score list is empty.")
        else:
            print("[A] Ascending")
            print("[D] Descending")
            order = input("Enter sorting order: ").strip().upper()
            if order == "A":
                scores.sort()
                print(f"Sorted Scores: {scores}")
            elif order == "D":
                scores.sort(reverse=True)
                print(f"Sorted Scores: {scores}")
            else:
                print("Invalid sorting order!")

    elif choice == 9:
        if len(scores) == 0:
            print("The score list is empty.")
        else:
            scores.reverse()
            print(f"Reversed Scores: {scores}")

    elif choice == 10:
        scores.clear()
        print("All scores have been cleared.")
        print(f"Current Scores: {scores}")

    elif choice == 11:
        scores = backup_scores.copy()
        print("Original scores successfully restored.")
        print(f"Current Scores: {scores}")

    elif choice == 12:
        print("Thank you for using the system!")
        break

    else:
        print("Invalid menu choice! Please enter a number from 1 to 12.")
