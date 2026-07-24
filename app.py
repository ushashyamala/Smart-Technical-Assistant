from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)


# ================= DATABASE SETUP =================

def create_database():

    conn = sqlite3.connect("chat_history.db")

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS chats (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_message TEXT,
            ai_response TEXT
        )
    """)

    conn.commit()
    conn.close()


create_database()



# ================= LOAD CHAT HISTORY =================

def load_chat_history():

    conn = sqlite3.connect("chat_history.db")

    cursor = conn.cursor()

    cursor.execute(
        "SELECT user_message, ai_response FROM chats"
    )

    chats = cursor.fetchall()

    conn.close()


    history = []

    for chat in chats:

        history.append({
            "user": chat[0],
            "ai": chat[1]
        })

    return history



chat_history = load_chat_history()



# ================= HOME PAGE =================

@app.route('/', methods=['GET', 'POST'])
def home():

    response = ""
    feedback_saved = False
    user_input = ""


    if request.method == "POST":


        # ---------- Feedback ----------

        feedback = request.form.get("feedback")


        if feedback:


            with open("feedback.txt", "a") as file:

                file.write(feedback + "\n")


            feedback_saved = True


            response = request.form.get(
                "previous_response",
                ""
            )



        else:


            user_input = request.form.get(
                "user_input",
                ""
            ).strip()


            action = request.form.get(
                "action",
                ""
            )



            # ================= ANSWER QUESTION =================

            if action == "answer":

                question = user_input.lower()
                question = question.replace("?", "").replace(".", "").replace(",", "")

                if "ai" in question or "artificial intelligence" in question:

                    response = (
                        "Artificial Intelligence (AI) is a branch of computer science "
                        "that enables machines to perform tasks requiring human intelligence, "
                        "such as learning, reasoning, decision-making, and problem-solving."
                    )

                elif "machine learning" in question or "ml" in question:

                    response = (
                        "Machine Learning (ML) is a subset of Artificial Intelligence that "
                        "allows computers to learn patterns from data and improve their "
                        "performance without being explicitly programmed."
                    )

                elif "python" in question:

                    response = (
                        "Python is a high-level, easy-to-learn programming language widely "
                        "used in web development, Artificial Intelligence, automation, "
                        "data science, and software development."
                    )

                elif "java" in question:

                    response = (
                        "Java is an object-oriented programming language used for desktop "
                        "applications, Android development, enterprise software, and web applications."
                    )

                elif "oops" in question or "object oriented" in question:

                    response = (
                        "Object-Oriented Programming (OOP) organizes programs using classes "
                        "and objects. Its four main principles are Encapsulation, "
                        "Inheritance, Polymorphism, and Abstraction."
                    )

                elif "dsa" in question or "data structure" in question:

                    response = (
                        "Data Structures and Algorithms (DSA) help organize data efficiently "
                        "and solve problems using techniques such as arrays, linked lists, "
                        "trees, graphs, sorting, and searching."
                    )

                elif "flask" in question:

                    response = (
                        "Flask is a lightweight Python web framework used to build web "
                        "applications and REST APIs quickly and efficiently."
                    )

                elif "html" in question:

                    response = (
                        "HTML (HyperText Markup Language) is the standard markup language "
                        "used to create the structure of web pages."
                    )

                elif "css" in question:

                    response = (
                        "CSS (Cascading Style Sheets) is used to style HTML pages by "
                        "controlling colors, fonts, layouts, and responsiveness."
                    )

                elif "javascript" in question:

                    response = (
                        "JavaScript is a scripting language used to make websites interactive "
                        "through animations, forms, dynamic content, and event handling."
                    )

                elif "sql" in question:

                    response = (
                        "SQL (Structured Query Language) is used to create, retrieve, update, "
                        "and manage data stored in relational databases."
                    )

                elif "dbms" in question or "database management system" in question:

                    response = (
                        "DBMS (Database Management System) is software used to create, "
                        "store, organize, and manage databases efficiently. "
                        "Examples include MySQL, Oracle, PostgreSQL, and SQLite."
                    )

                elif "operating system" in question or question == "os":

                    response = (
                        "An Operating System (OS) manages computer hardware, software, "
                        "memory, files, and processes. Examples include Windows, Linux, and macOS."
                    )

                elif "computer network" in question or "network" in question:

                    response = (
                        "A Computer Network is a collection of connected devices that "
                        "communicate and share data using communication protocols such as TCP/IP."
                    )

                elif "git" in question and "github" not in question:

                    response = (
                        "Git is a distributed version control system that tracks code changes "
                        "and allows developers to collaborate efficiently."
                    )

                elif "github" in question:

                    response = (
                        "GitHub is a cloud platform that hosts Git repositories and enables "
                        "developers to collaborate, manage projects, and maintain version history."
                    )

                elif "cloud" in question:

                    response = (
                        "Cloud Computing provides computing services such as servers, "
                        "storage, databases, networking, and software over the internet."
                    )

                elif "linux" in question:

                    response = (
                        "Linux is a secure, open-source operating system widely used in "
                        "servers, cloud computing, cybersecurity, and software development."
                    )

                elif "iot" in question or "internet of things" in question:

                    response = (
                        "The Internet of Things (IoT) connects physical devices to the internet "
                        "so they can collect, exchange, and process data automatically."
                    )

                elif "data science" in question:

                    response = (
                        "Data Science combines statistics, programming, and machine learning "
                        "to analyze data and extract meaningful insights."
                    )

                elif "prompt engineering" in question:

                    response = (
                        "Prompt Engineering is the process of designing effective prompts "
                        "that help AI models generate accurate and useful responses."
                    )

                elif "cyber security" in question or "cybersecurity" in question:

                    response = (
                        "Cyber Security protects computer systems, networks, and digital "
                        "information from cyber attacks and unauthorized access."
                    )

                elif "encryption" in question:

                    response = (
                        "Encryption converts readable information into unreadable ciphertext "
                        "to protect sensitive data from unauthorized users."
                    )

                elif "firewall" in question:

                    response = (
                        "A Firewall monitors incoming and outgoing network traffic and "
                        "blocks unauthorized access based on predefined security rules."
                    )

                elif "phishing" in question:

                    response = (
                        "Phishing is a cyber attack that tricks users into revealing "
                        "passwords, banking details, or other sensitive information."
                    )

                elif "malware" in question:

                    response = (
                        "Malware is malicious software designed to damage systems, "
                        "steal information, or disrupt computer operations."
                    )

                elif "blockchain" in question:

                    response = (
                        "Blockchain is a decentralized digital ledger that securely records "
                        "transactions across multiple computers."
                    )

                elif "api" in question:

                    response = (
                        "An API (Application Programming Interface) enables different "
                        "software applications to communicate and exchange information."
                    )

                elif "nlp" in question or "natural language processing" in question:

                    response = (
                        "Natural Language Processing (NLP) is a branch of AI that enables "
                        "computers to understand, interpret, and generate human language."
                    )

                else:

                    response = (
                        "Sorry, I don't have information on that topic yet.\n\n"
                        "Try asking about AI, Machine Learning, Python, Java, HTML, CSS, "
                        "JavaScript, SQL, DBMS, Operating System, Computer Networks, "
                        "Git, GitHub, Cloud Computing, Linux, IoT, Cyber Security, "
                        "Blockchain, APIs, NLP, Encryption, Firewall, Malware, or Phishing."
                    )




            # ================= SUMMARY =================

            elif action == "summary":

                text = user_input.strip()

                words = text.split()

                if len(words) < 20:
                    response = "Please enter a longer paragraph to summarize."

                else:
                    important = []

                    for sentence in text.split("."):
                        sentence = sentence.strip()

                        if len(sentence.split()) > 5:
                            important.append(sentence)

                    if len(important) >= 2:
                        response = (
                            "📄 Summary:\n\n"
                            + important[0] + ". "
                            + important[-1] + "."
                        )
                    elif len(important) == 1:
                        response = (
                            "📄 Summary:\n\n"
                            + important[0] + "."
                        )
                    else:
                        response = (
                            "📄 Summary:\n\n"
                            + " ".join(words[:25]) + "..."
                        )



            # ================= STORY GENERATION =================

            elif action == "story":

                topic = user_input.strip().lower()

                if "space" in topic or "planet" in topic or "astronaut" in topic:

                    response = (
                        "📖 Story\n\n"
                        "A young astronaut dreamed of exploring the universe. "
                        "During the mission, the crew discovered a hidden planet filled with glowing forests. "
                        "Their courage and teamwork helped them safely return to Earth with an amazing discovery."
                    )

                elif "robot" in topic or "ai" in topic:

                    response = (
                        "📖 Story\n\n"
                        "A friendly robot named Nova was created to help people. "
                        "Every day it learned something new and solved difficult problems. "
                        "Soon, Nova became a trusted companion for everyone in the city."
                    )

                elif "forest" in topic or "animal" in topic:

                    response = (
                        "📖 Story\n\n"
                        "Deep inside a green forest, a curious child found a lost baby deer. "
                        "With kindness and patience, the child reunited it with its family and learned the importance of protecting nature."
                    )

                elif "school" in topic or "student" in topic:

                    response = (
                        "📖 Story\n\n"
                        "A hardworking student never gave up despite many challenges. "
                        "By studying every day and helping classmates, the student achieved great success and inspired others."
                    )

                else:

                    response = (
                        f"📖 Story about {user_input}\n\n"
                        f"One day, an exciting journey began around {user_input}. "
                        f"Along the way, new challenges, friendships, and opportunities appeared. "
                        f"In the end, the experience became an unforgettable adventure filled with valuable life lessons."
                    )





            # ================= SAVE CHAT =================

            if response:


                chat_history.append({

                    "user": user_input,

                    "ai": response

                })



                conn = sqlite3.connect(
                    "chat_history.db"
                )


                cursor = conn.cursor()


                cursor.execute(

                    """
                    INSERT INTO chats
                    (user_message, ai_response)
                    VALUES (?, ?)
                    """,

                    (
                        user_input,
                        response
                    )

                )


                conn.commit()

                conn.close()





    return render_template(

        "index.html",

        response=response,

        feedback_saved=feedback_saved,

        chat_history=chat_history

    )





# ================= CLEAR CHAT =================

@app.route('/clear')

def clear_chat():


    chat_history.clear()



    conn = sqlite3.connect(
        "chat_history.db"
    )


    cursor = conn.cursor()


    cursor.execute(
        "DELETE FROM chats"
    )


    conn.commit()

    conn.close()



    return redirect('/')





# ================= RUN APP =================

if __name__ == "__main__":

    app.run(debug=True)