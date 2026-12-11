

\# 🛡️ CyberNews – Cybersecurity Intelligence Dashboard



\## Project Overview



CyberNews is a web-based cybersecurity news dashboard designed to display and manage cybersecurity news articles.



The application allows users to explore cybersecurity news, search articles, filter by category, and manage news content through an administrator account.



\## Features



\- Cybersecurity news dashboard

\- Search articles by title, source, and content

\- Category-based filtering

\- Individual article pages

\- Add new articles

\- Edit existing articles

\- Delete articles

\- User registration

\- Secure password hashing

\- User login and logout

\- Session management

\- Role-based administrator access

\- SQLite database integration



\## Technologies Used



| Technology | Purpose |

|---|---|

| HTML | Website structure |

| CSS | Website styling |

| JavaScript | Search and category filtering |

| Python | Backend programming |

| Flask | Web framework |

| SQLite | Database |

| Werkzeug | Password hashing |



\## Project Structure



```text

cybernews\_tracker/

│

├── app.py

├── cybernews.db

├── create\_db.py

├── README.md

│

├── templates/

│   ├── index.html

│   ├── article.html

│   ├── malware.html

│   ├── phishing.html

│   ├── ai-security.html

│   ├── add\_article.html

│   ├── edit\_article.html

│   ├── register.html

│   └── login.html

│

├── static/

│   ├── style.css

│   └── script.js

│

└── evidence/

&#x20;   └── Project screenshots

```



\## Installation and Setup



\### 1. Clone the project



```bash

git clone YOUR\_GITHUB\_REPOSITORY\_URL

```



\### 2. Open the project folder



```bash

cd cybernews\_tracker

```



\### 3. Create a virtual environment



```bash

python -m venv venv

```



\### 4. Activate the virtual environment



Windows:



```cmd

venv\\Scripts\\activate

```



\### 5. Install Flask



```bash

pip install flask

```



\### 6. Start the application



```bash

python app.py

```



Open the application in your browser:



http://127.0.0.1:5000



\## Security Features



\- Passwords are stored as hashes instead of plaintext.

\- SQL queries use parameterized statements.

\- User sessions manage authentication.

\- Administrator routes require the admin role.

\- Normal users cannot access protected article-management routes.



\## Testing



The following functionality was tested:



\- Homepage display

\- Search and category filtering

\- Article creation, editing, and deletion

\- User registration

\- User login and logout

\- Administrator access

\- Normal-user access restrictions



\## Project Evidence



Screenshots demonstrating the application's features are available in the `evidence` folder.



\## Learning Objectives



This project provided practical experience with:



\- Frontend web development

\- Python and Flask

\- SQL and database operations

\- Authentication and authorization

\- Password hashing

\- Web application security

\- Full-stack application development



\---



\*\*Project:\*\* CyberNews – Cybersecurity Intelligence Dashboard



\*\*Status:\*\* Core functionality implemented.



