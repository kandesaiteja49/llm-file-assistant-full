# 🤖 LLM File Assistant (Advanced - Groq + LangChain)

A powerful AI-powered file assistant that can read, analyze, and manage files using **LLM tool calling**.
Built with **LangChain + Groq (LLaMA 3.3 70B)**, this project demonstrates real-world usage of AI agents with structured tools.

---

## 🚀 Features

### 📂 File System Operations

* List files in any directory
* Read file content (TXT, PDF, DOCX supported via `fs_tools`)
* Write content to files
* Search keywords inside files

### 🧠 AI Capabilities

* Natural language interaction with files
* Smart tool selection using LangChain agents
* Wikipedia + Web search integration

### 📄 Resume Intelligence (🔥 Highlight Feature)

* Summarize all resumes in a folder
* Analyze multiple resumes
* Rank candidates based on skills & experience
* Identify best candidate automatically

### ⚡ Performance

* Uses **Groq API (ultra-fast inference)**
* Optimized to avoid infinite loops & rate limits
* Hybrid design (direct tool execution + agent fallback)

---

## 🛠️ Tech Stack

* **Python**
* **LangChain (Agents + Tools)**
* **Groq API (LLaMA 3.3 70B)**
* **dotenv (environment management)**

---

## 📦 Setup

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd llm-file-assistant
```

### 2. Create virtual environment (recommended)

```bash
python -m venv .venv
source .venv/Scripts/activate   # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Add your API Key

Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key_here
```

---

## ▶️ Run the Project

```bash
python llm_file_assistant.py
```

---

## 💬 Example Queries

### 📂 File Operations

* `List all files in resumes`
* `Read resumes/resume_john_doe.txt`
* `Search Python in resumes/resume_john_doe.txt`
* `Write a summary to output.txt`

### 📄 Resume Features

* `Summarize resumes`
* `Show all resumes`
* `Which resume is best`
* `Rank candidates`

### 🌐 General Queries

* `What is AI?`
* `Search web for LangChain`
* `What is current time`

---

## 📁 Project Structure

```bash
llm-file-assistant/
│
├── llm_file_assistant.py   # Main agent
├── fs_tools.py             # File handling tools
├── resumes/                # Resume dataset
│   ├── resume1.txt
│   ├── resume2.txt
│   └── ...
├── .env                    # API key
├── requirements.txt
└── README.md
```

---

## ⚠️ Important Notes

* Ensure `resumes/` folder exists with files inside
* Avoid exceeding API rate limits (handled in code)
* Supports extensible tool architecture
* Designed to prevent infinite tool loops

---

## 💡 Future Improvements

* Extract structured data (skills, experience, education)
* Match resumes with job descriptions
* Build recruiter dashboard UI
* Add vector database (RAG for resumes)

---

## 🏁 Conclusion

This project demonstrates:

* Real-world **LLM tool integration**
* Intelligent **file system automation**
* Practical **AI-powered resume analysis**

Perfect for:

* 📚 Academic submissions
* 💼 AI/ML portfolio projects
* 🎯 Interview demonstrations

---

## 👨‍💻 Author

Sai Teja

---

## ⭐ If you like this project

Give it a star ⭐ and use it as a base for advanced AI systems!
