import json as js
from datetime import datetime
from pprint import pprint


def load_sessions():
    try:
        with open("study_sessions.json", "r") as file:
            return js.load(file)
    except (FileNotFoundError, js.JSONDecodeError):
        return []


study_sessions = load_sessions()

def add_session(subject, topic, duration, date):

    session = {
        "Id": max([s["Id"] for s in study_sessions], default=0) + 1,
        "Subject": subject.strip().title(),
        "Topic": topic.strip(),
        "Duration": duration,
        # "Date": datetime.now().strftime("%Y-%m-%d %I:%M %p")
        "Date" : date
    }

    study_sessions.append(session)

    with open("study_sessions.json", "w") as file:
        js.dump(study_sessions, file, indent=2)

    print("Study session added successfully!")


def view_sessions():
    with open("study_sessions.json", "r") as file:
        sessions = js.load(file)

    pprint(sessions, sort_dicts=False)


def search_by_subject(subject):
    found = False

    for sub in study_sessions:
        if sub['Subject'] == subject:
            found = True

    if found:
        print(f"{subject} is found!")
    else:
        print(f"Oops you don't added this subject: {subject} so far!")



def study_stats():
    total_sessions = len(study_sessions)

    total_study_mins = 0
    hours = []

    for hour in study_sessions:
        hours.append(hour['Duration'])
        total_study_mins += hour['Duration']

    # subject : hour

    sub_detail = {}
    subjects = []
    
    for sub in study_sessions:
        subjects.append(sub['Subject'])

    for s in study_sessions:
        subject = s['Subject']
        duration = s['Duration']

        sub_detail[subject] = (
            sub_detail.get(subject, 0) + duration
        )

    total_hours = total_study_mins / 60

    print("========== STUDY SUMMARY ==========")
    print()
    print(f"Total Sessions : {total_sessions}")
    print(f"Total Study Hour : {total_hours}")
    print()
    print("Subject Breakdown: ")
    for key, value in sub_detail.items():
        print(f"{key} : {value} Minutes")

    print()
    print("==============================")


def delete_session(session_id):
    global study_sessions

    data = [id for id in study_sessions if id.get("Id") != session_id]

    if len(data) < len(study_sessions):
        study_sessions = data

        with open("study_sessions.json", "w") as file:
            js.dump(study_sessions, file, indent=2)

        print("Session deleted successfully")
    else:
        print("Session ID not found")


def is_valid_date(date_str: str, date_format: str = "%Y/%m/%d") -> bool:
    try:
        datetime.strptime(date_str, date_format)
        return True
    except ValueError:
        return False


# menu

while(True):
    print("================================")
    print("        MY STUDY TRACKER        ")
    print("================================")
    print("1. Add Study Session")
    print("2. View All Sessions")
    print("3. Search by Subject")
    print("4. Study Statistics")
    print("5. Delete Session")
    print("0. Exit")


    try:
        choice = int(input("Choose an option: "))

        if choice == 0:
            print("Thanks for using this tracker | See you again")
            break
        
        if choice == 1:
            sub = input("Subject: ")
            topic = input("Topic: ")
            duration = int(input("Duration (minutes): "))
            date = input("Date (Year/Month/Date): ")
        
            if all(s.strip() for s in [sub, topic]) and is_valid_date(date):
                add_session(subject=sub, topic=topic, duration=duration, date=date)
            else:
                print("Please fill in all fields (no blanks allowed) | Or check your date format")
        
        elif choice == 2:
            print("======Your Study Sessions======")
            view_sessions()
        
        elif choice == 3:
            subject = input("Enter a subject to search: ")
        
            if subject.strip():
                    search_by_subject(subject=subject)
            else:
                print("Please fill in all fields (no blanks allowed).")
        
        elif choice == 4:
            study_stats()
        
        elif choice == 5:
            session_id = int(input("Enter a session ID to delete: "))
        
            delete_session(session_id=session_id)

    except ValueError as v:
        print(v)
