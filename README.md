# 🚀 GitHub Connector API (FastAPI)

A simple backend service built using FastAPI that integrates with the GitHub API to perform actions like fetching repositories and creating issues.

---

## 📌 Features

* Fetch repositories of a GitHub user
* Create an issue in a repository
* Secure authentication using GitHub Personal Access Token (PAT)
* Clean and modular project structure

---

## ⚙️ Prerequisites

Make sure you have the following installed:

* Python 3.8+
* Git
* pip (Python package manager)

---

## 📥 Clone the Repository

```bash
git clone https://github.com/Jayank-Tiwari/github-connector.git
cd github-connector
```

---

## 🐍 Create Virtual Environment

```bash
python -m venv venv
```

### Activate it:

**Windows:**

```bash
venv\Scripts\activate
```

**Mac/Linux:**

```bash
source venv/bin/activate
```

---

## 📦 Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔐 Setup Environment Variables

1. Create a `.env` file from the example:

```bash
copy .env.example .env   # Windows
# OR
cp .env.example .env     # Mac/Linux
```

2. Add your GitHub Personal Access Token:

```env
GITHUB_TOKEN=your_token_here
```

---

## ▶️ Run the Application

```bash
uvicorn app.main:app --reload
```

---

## 🌐 API Documentation

Once the server is running, open:

* Swagger UI: http://127.0.0.1:8000/docs

---

## 📡 Available Endpoints

### 🔹 Get User Repositories

```http
GET /repos/{username}
```

Example:

```bash
http://localhost:8000/repos/octocat
```

---

### 🔹 Create Issue

```http
POST /create-issue
```

Sample Request Body:

```json
{
  "owner": "your-username",
  "repo": "your-repo",
  "title": "Test Issue",
  "body": "This is a test issue"
}
```

---

## 🛠 Tech Stack

* Python
* FastAPI
* Requests
* GitHub REST API

---

## 👨‍💻 Author

Jayank Tiwari
