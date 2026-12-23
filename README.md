# Smart Technical Assistant

## Overview

Smart Technical Assistant is a web-based application developed using Python and Flask. It allows users to ask technical questions, summarize text, generate topic-based stories, store chat history using SQLite, and provide feedback through a simple and interactive interface.

---

## Features

- Answer technical questions using keyword-based matching
- Summarize user-provided text using extractive summarization
- Generate topic-based stories using predefined content and templates
- Store chat history using SQLite
- Collect user feedback
- Clear chat history

---

## Technologies Used

- Python
- Flask
- HTML
- CSS
- SQLite

---

## Project Structure

```text
Smart-Technical-Assistant/
│
├── app.py
├── chat_history.db
├── feedback.txt
├── templates/
│   └── index.html
├── static/
│   ├── style.css
│   └── script.js
└── README.md
```

---

## Installation

1. Clone the repository:

```bash
git clone https://github.com/ushashyamala/Smart-Technical-Assistant.git
```

2. Navigate to the project folder:

```bash
cd Smart-Technical-Assistant
```

3. Install Flask:

```bash
pip install flask
```

4. Run the application:

```bash
python app.py
```

5. Open your browser and visit:

```text
http://127.0.0.1:5000
```

---

## Project Functions

### Question Answering

Provides predefined answers to technical questions using keyword-based matching across programming, cybersecurity, databases, and other technical topics.

### Text Summarization

Extracts selected sentences from user-provided text to generate a concise summary.

### Story Generation

Generates simple topic-based stories using predefined content and templates.

---

## Future Enhancements

- Integrate advanced AI APIs
- Voice-based interaction
- User authentication
- Improved text summarization
- Expanded technical knowledge base

---

## Developer

**Usha Shyamala**

B.Tech – Computer Science and Engineering (Cyber Security)

---

## License

This project is developed for educational and learning purposes.
