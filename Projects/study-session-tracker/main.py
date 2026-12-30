import json as js
from datetime import datetime
from pprint import pprint


now = datetime.now()
formatted_date = now.strftime("%Y-%m-%d %I:%M %p")

def load_sessions():
    try:
        with open("study_session.json", "r") as file:
            return js.load(file)
    except FileNotFoundError:
        return []


study_sessions = load_sessions()

def add_session(subject, topic, duration):

    session = {
        "Subject" : subject,
        "Topic" : topic,
        "Duration" : duration,
        "Date" : formatted_date
    }

    study_sessions.append(session)

    with open("study_sessions.json", "w") as file:
        js.dump(study_sessions, file, indent=2)

    # print("Study session added successfully!")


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


def delete_by_subject(subject):

    for sub in study_sessions:
        if sub['Subject'] == subject:
            sub['Subject'] = None

    print(f"{subject} deleted")


def study_stats():
    total_sessions = len(study_sessions)

    total_study_hours = 0
    hours = []

    for hour in study_sessions:
        hours.append(hour['Duration'])
        total_study_hours += hour['Duration']

    # subject : hour

    sub_detail = {}
    subjects = []
    
    for sub in study_sessions:
        subjects.append(sub['Subject'])

    for s, h in zip(subjects, hours):
        sub_detail[s] = h

    print("========== STUDY SUMMARY ==========")
    print()
    print(f"Total Sessions : {total_sessions}")
    print(f"Total Study Hour : {total_study_hours}")
    print()
    print("Subject Breakdown: ")
    for key, value in sub_detail.items():
        print(f"{key} : {value} Hours")

    print()
    print("===================================")

    

add_session("ML", "SVM", 2)
add_session("Statis", "Data Distribution", 1)
add_session("Python", "Data Structure", 3)
# view_sessions()
# search_by_subject("Statis")
# delete_by_subject("Statis")
# search_by_subject("Statis")

study_stats()