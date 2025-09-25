# 📄 Official Document Generator (AI-Powered RAG Application)

![Python](https://img.shields.io/badge/Python-3.10-blue?logo=python)
![Django](https://img.shields.io/badge/Web-Django-092E20?logo=django)
![LangChain](https://img.shields.io/badge/Framework-LangChain-yellow)
![RAG](https://img.shields.io/badge/Method-RAG-purple)
![Azure](https://img.shields.io/badge/Cloud-Azure-blue?logo=microsoftazure)
![Gemini](https://img.shields.io/badge/LLM-Gemini-green)

---

## 🌟 Overview

The **Official Document Generator** is an **AI-powered enterprise web application** that automates the creation of official documents (proposals, memos, HR letters, event announcements, policy drafts, etc.).

Using **Retrieval-Augmented Generation (RAG)** and **LLMs (Gemini)**, the system retrieves knowledge from company documents and policies stored in **Azure’s Vector Database**, then generates **context-aware, professional documents** with just a prompt.

💡 Designed as a **real-world AI + MLOps solution** that integrates:

- **RAG pipelines** for precise, policy-compliant responses
- **Generative AI (Gemini LLM)** for natural, human-quality writing
- **Django Web Framework** for user-friendly access and management
- **MLOps concepts** (logging, monitoring, scalability, API integration)

---

## 🖥️ Features

- 📚 **Company Knowledge Integration** – Upload and index all policies, manuals, and docs in Azure Vector DB
- 🤖 **RAG-based Response Generation** – AI retrieves relevant knowledge chunks and drafts context-specific content
- ✍️ **Official Document Templates** – Auto-generate proposals, memos, HR letters, policies, and event announcements
- 🔐 **User Authentication** – Role-based access with secure login (default: `admin/admin`)
- 💾 **History & Logs** – Track all generated documents and monitor model performance
- ☁️ **Azure + Gemini Integration** – Enterprise-grade AI deployment with monitoring and scalability
- ⚡ **Web Interface (Django)** – Easy-to-use dashboard for employees/managers
- 🔄 **Extendable Architecture** – Add new templates, integrate APIs, or plug in different LLMs

---

## 🏗️ Tech Stack

- **Backend:** Django, Python
- **Frontend:** Django Templates, Bootstrap (extendable to Streamlit/React)
- **AI/ML:** LangChain, RAG pipelines, Gemini LLM
- **Vector Database:** Azure AI Search
- **MLOps:** Logging, Monitoring, Environment Management, API Integration
- **Deployment:** Localhost (extendable to Docker / Azure App Service / Kubernetes)

---

## ⚙️ Installation & Setup

### 1️⃣ Extract Project

Unzip the `doc.rar` file and move the `doc` folder to your desktop.

### 2️⃣ Open in VS Code

```bash
cd Desktop/doc
```

### 3️⃣ Setup Environment

Create and activate a virtual environment:

```bash
python -m venv myenv
.\myenv\Scripts\activate
```

### 4️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 5️⃣ Run the Project

```bash
cd aitool
python manage.py runserver
```

### 6️⃣ Login Credentials

```bash
Username: admin
Password: admin
```

---

## 🚀 Usage

1. Login with your credentials
2. Select the type of document you want to generate (proposal, memo, policy, event letter, etc.)
3. Enter a short description or context
4. The AI retrieves relevant company knowledge + generates a professional document draft
5. Review, edit, and export your document

---

## 📊 Future Enhancements

- 🔹 Add **multi-LLM support** (Gemini, GPT-4, Claude, etc.)
- 🔹 Integrate **real-time collaboration** on document drafts
- 🔹 Deploy on **Azure App Service with CI/CD pipelines**
- 🔹 Enhance with **LangGraph for complex workflows**
- 🔹 Add **document approval workflows** for enterprise use

---

## 👨‍💻 Author

**Adeel Hamid** – _AI | Data Science | MLOps Engineer_

🔗 [LinkedIn](https://www.linkedin.com/in/adeelhamid)
🌐 [Portfolio](https://adeelhamid.github.io/)
🎥 [YouTube](https://youtu.be/nUX3nl81mlI?si=hIU24PYltmeCZxL-)

---

✨ _If this project inspires you, don’t forget to ⭐ star the repo!_
