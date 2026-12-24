# 📝 To-Do List Desktop Application
A lightweight, intuitive desktop **To-Do List Application** built with **Python** and **Tkinter**. This project demonstrates fundamental GUI development, event-driven programming, and CRUD (Create, Read, Update, Delete) functionality with built-in input validation.

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-FF6F00?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

---

## ✨ Features

- **Add Tasks:** Quickly add new tasks via a clean text input field.
- **Mark as Completed:** Toggle task status between pending `[]` and completed `[✓]` with a single click.
- **Delete Tasks:** Easily remove unwanted or finished tasks from the list.
- **Input Validation & Alerts:** Built-in warning popups (`messagebox`) prevent empty task submissions and alert users when no task is selected for an action.
- **Clean & Lightweight UI:** Minimalist interface using standard Tkinter widgets for fast startup and zero external dependencies.

---

## 🛠️ Tech Stack

- **Language:** Python 3
- **GUI Library:** Tkinter (Python Standard Library)
- **Dialogs/Alerts:** `tkinter.messagebox`

---

## 📸 Preview
![To-Do List App View](image.png)

---

## 🚀 Getting Started
### Prerequisites

Since Tkinter comes pre-installed with Python, you only need **Python 3.x** installed on your system.

### Installation & Running

1. **Clone the repository:**
   ```bash
   https://github.com/nazmulalibiswas/Python.git
   ```

2. **Navigate into the project directory:**
   ```bash
   cd your-project-directory
   ```

3. **Run the application:**
   ```bash
   python to_do_list_app.py
   ```

---

## 💡 How to Use

1. Type your task into the input box.
2. Click **Add** to place it in the task list.
3. Select a task from the list and click **Complete** to toggle its completion status.
4. Select a task and click **Delete Task** to permanently remove it.

---

## 🔮 Future Improvements

I plan to continue enhancing this project with the following features:
- [ ] **Persistent Storage:** Save and load tasks automatically using a local JSON or SQLite database.
- [ ] **Edit Task:** Allow users to modify existing tasks inline.
- [ ] **Keyboard Shortcuts:** Press `Enter` to add a task and `Delete` to remove one.
- [ ] **Modern Styling:** Upgrade the UI using `customtkinter` for dark/light mode support.
- [ ] **Due Dates & Priorities:** Add timestamps and priority labels (High, Medium, Low).

---

## 👤 Author

**Nazmul Ali Biswas**
- GitHub: [@nazmulalibiswas](https://github.com/nazmulalibiswas)

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).