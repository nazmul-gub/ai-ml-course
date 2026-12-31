# Study Session Tracker 📚

A simple terminal-based Study Session Tracker built with Python. This project helps users record their daily study sessions, manage learning activities, and track their study progress using JSON for data persistence.

## ✨ Features

- **Add Study Sessions:** Record subject, topic, duration, and date.
- **View All Sessions:** Display previously recorded study sessions.
- **Search by Subject:** Find study sessions by subject.
- **Study Statistics:** Calculate total sessions, study duration, and subject-wise study breakdown.
- **Delete Sessions:** Remove a specific study session using its ID.
- **Automatic Session IDs:** Generate unique session identifiers.
- **JSON Storage:** Store study records locally for future use.
- **Date Validation:** Validate the date format before saving a session.

## 🛠️ Technologies Used

- Python 3
- JSON
- Datetime
- Pretty Print (`pprint`)


## 💻 Application Menu

```text
================================
       MY STUDY TRACKER
================================
1. Add Study Session
2. View All Sessions
3. Search by Subject
4. Study Statistics
5. Delete Session
0. Exit
```

## 📊 Example Study Session

```json
{
    "Id": 1,
    "Subject": "Machine Learning",
    "Topic": "Support Vector Machine",
    "Duration": 120,
    "Date": "2026/12/31"
}
```

## 🧠 What I Learned

Building this project helped me practice:

- Python functions and modular programming.
- Lists and dictionaries.
- List comprehensions.
- File handling and JSON serialization.
- Working with dates using the datetime module.
- Input validation and exception handling.
- Basic CRUD operations.
- Managing application data and persistence.

## 🔮 Future Improvements

- Add weekly and monthly study reports.
- Implement subject-wise filtering.
- Improve error handling and input validation.
- Add a study streak tracking feature.
- Introduce a graphical user interface.

## 👨‍💻 Author

**Nazmul Hasan**

Learning Python, Machine Learning, and building projects along the way.

GitHub: https://github.com/nazmul-gub

---

*Built as a beginner-friendly Python learning project.*
