# Smart Study Planner

A project by Nguyen Dong Anh

## 1. Project Abstract

Society is always moving on so people are always going to have to keep on learning new things. As a student I can absolutely appreciate the pressure of studying, with the sheer number of study hours and the mountain of homework that you end up with. It makes it very difficult to find the right balance between studying and actually having a rest. That's why I've created Smart Study Planner to help students (and me in particular) to be able to flexibly plan out an optimal study schedule.

I used to find traditional scheduling a real pain in the neck. It was very difficult to work out what task to do first and whether you had enough time to get it done. Manual study planning was a real pain and took up a huge amount of time. Smart Study Planner that I've created can automatically generate a schedule for you with very little effort on your part. It can also help you allocate your time in a sensible way without going overboard.

With the aim of enabling flexible task management, assisting with decisions on which task to do first, helping students to adapt their study process and providing users with a range of easy to use tools, I think Smart Study Planner will be a useful tool for students.

## 2. Key Features

- Create, edit, and delete academic tasks.
- Automatically calculate task priority scores.
- Recommend the next task to complete.
- Track task completion status.
- Identify overdue tasks.
- Display academic progress and completion statistics.
- Store task information in a relational database.
- Validate user inputs.
- Provide a responsive web interface.

## Application Screenshots

### Home Page

![Home Page](screenshots/home.png)

### Dashboard Overview

![Dashboard Overview](screenshots/dashboard-overview.png)

### Task Management and Prioritization

![Task Management](screenshots/dashboard-tasks.png)

### Create a New Task

![Add Task](screenshots/add-task.png)

### Edit Task

![Edit Task](screenshots/edit-task.png)

## 3. Priority Algorithm

The application implements a rule-based weighted scoring algorithm to evaluate academic tasks according to three factors:

| Factor               | Maximum Score |
| -------------------- | ------------- |
| Deadline urgency     | 60            |
| Task difficulty      | 25            |
| Estimated study time | 15            |
| Total                | 100           |

The final priority score is calculated using the following formula:

Priority Score = Deadline Score + Difficulty Score + Time Score

Tasks are classified into three priority levels:

- High: 75–100 points
- Medium: 40–74 points
- Low: Below 40 points

Unfinished tasks are ranked according to their priority scores, with deadline proximity used as a tie-breaker.

The highest-ranked unfinished task is recommended to the user.

This approach provides a structured and transparent method of evaluating academic priorities.

## 4. System Architecture

The application consists of three main components:

- Frontend: HTML, CSS, and Jinja2 templates provide the user interface.
- Backend: Python and Flask handle application logic, HTTP requests, task prioritization, and data processing.
- Database: SQLite provides persistent storage for academic tasks and their associated information.

These components work together to provide an integrated study management system.

## 5. Technologies and Development Tools

| Technology         | Purpose                            |
| ------------------ | ---------------------------------- |
| Python             | Backend programming and algorithms |
| Flask              | Web application framework          |
| SQLite             | Relational database management     |
| HTML               | Web page structure                 |
| CSS                | User interface design              |
| Jinja2             | Dynamic web templates              |
| unittest           | Automated software testing         |
| Git                | Version control                    |
| GitHub             | Source code management             |
| Visual Studio Code | Development environment            |

## 6. Relevance to Computer Science

Smart Study Planner incorporates several fundamental concepts in Computer Science:

- Programming and computational thinking
- Rule-based algorithms
- Relational database management
- CRUD operations
- Client-server architecture
- Frontend and backend integration
- Input validation
- Software testing
- Version control

The project illustrates how different areas of Computer Science can be integrated to address a practical problem.

## 7. Potential Community Impact

Smart Study Planner is intended to support students who experience difficulties managing their academic responsibilities.

By combining task management, automated prioritization, and progress tracking, the application has the potential to:

- Improve academic organization and time management.
- Help students make more informed decisions about study priorities.
- Reduce the risk of missing important deadlines.
- Encourage independent learning and consistent study habits.
- Reduce unnecessary stress associated with academic workloads.

The project explores how technology can contribute to a more organized and productive learning environment for students.

These intended benefits have not yet been evaluated through formal user studies.

## 8. Project Structure

```
smart-study-planner/
├── static/
├── templates/
├── app.py
├── algorithm.py
├── database.py
├── statistics_utils.py
├── validation.py
├── test_algorithm.py
├── test_statistics.py
├── test_validation.py
├── requirements.txt
├── TESTING.md
├── .gitignore
└── README.md
```

## 9. Installation and Usage

Clone the repository:

```
git clone https://github.com/danhnguyen-cpu/smart-study-planner.git
```

Navigate to the project directory:

```
cd smart-study-planner
```

Create a virtual environment:

```
python -m venv venv
```

Activate the virtual environment on Windows PowerShell:

```
.\venv\Scripts\Activate.ps1
```

Install the required dependencies:

```
python -m pip install -r requirements.txt
```

Run the application:

```
python app.py
```

Open the following address in a web browser:

```
http://127.0.0.1:5000
```

## 10. Software Testing

The project includes automated unit tests covering:

- Task priority calculation
- Study progress statistics
- Input validation

Run the tests using:

```
python -m unittest discover -v
```

## 11. Limitations and Future Improvements

The current version is a local, single-user prototype that uses predefined scoring rules for task prioritization.

Potential future improvements include:

- Personalized study recommendations
- Automatic study scheduling
- Daily study time allocation
- More flexible priority algorithms
- User accounts and data synchronization
- Evaluation based on student feedback

## 12. Learning Experience

This project provided an opportunity to explore how programming, algorithms, databases, and web interfaces can work together to solve practical problems in academic life.

## 13. Project Status

Functional learning prototype.
