import os
import math
import requests
import time
import platform
from datetime import datetime
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage
from langchain.agents import create_agent

from fs_tools import read_file, list_files, write_file, search_in_file

# ----------------------------------
# 🔐 ENV
# ----------------------------------
load_dotenv(dotenv_path=".env", override=True)

# ----------------------------------
# 📁 BASE DIR
# ----------------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# ----------------------------------
# 🧠 LLM (FAST CONFIG)
# ----------------------------------
llm = ChatGroq(
    api_key=os.getenv("GROQ_API_KEY"),
    model="llama-3.3-70b-versatile",
    temperature=0.1,
    max_retries=2
)

# ----------------------------------
# 🛠️ BASIC TOOLS
# ----------------------------------

@tool
def get_time() -> str:
    """Return current time."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


@tool
def system_info() -> str:
    """Return system information."""
    return f"""
OS: {platform.system()}
Version: {platform.version()}
Processor: {platform.processor()}
"""


# ----------------------------------
# 📂 FILE TOOLS
# ----------------------------------

@tool
def read_file_tool(filepath: str) -> str:
    """Read file content."""
    return str(read_file(os.path.join(BASE_DIR, filepath)))


@tool
def list_files_tool(directory: str) -> str:
    """List files in directory."""
    return str(list_files(os.path.join(BASE_DIR, directory)))


# ----------------------------------
# 🔥 SMART RESUME ENGINE (FAST)
# ----------------------------------

def load_all_resumes():
    folder = os.path.join(BASE_DIR, "resumes")

    if not os.path.exists(folder):
        return None, "❌ resumes folder not found"

    files = os.listdir(folder)
    if not files:
        return None, "❌ No resumes found"

    data = []

    for f in files:
        path = os.path.join(folder, f)

        if not os.path.isfile(path):
            continue

        file_data = read_file(path)
        content = file_data.get("content", "") if isinstance(file_data, dict) else str(file_data)

        if content.strip():
            data.append(f"FILE: {f}\n{content[:1200]}")

    return data, None


@tool
def summarize_resumes() -> str:
    """Summarize ALL resumes at once (FAST)."""
    resumes, err = load_all_resumes()
    if err:
        return err

    prompt = f"""
Summarize each resume in SHORT format:

For each candidate give:
- Name
- Skills
- Experience
- Strength

Resumes:
{chr(10).join(resumes)}
"""

    response = llm.invoke(prompt)
    return response.content


@tool
def rank_resumes() -> str:
    """Rank candidates and pick best."""
    resumes, err = load_all_resumes()
    if err:
        return err

    prompt = f"""
You are a hiring expert.

1. Rank all candidates
2. Select BEST candidate for SOFTWARE/AI role
3. Give short reason

Resumes:
{chr(10).join(resumes)}

Output format:

🏆 BEST:
Reason:

📊 Ranking:
1.
2.
3.
"""

    response = llm.invoke(prompt)
    return response.content


# ----------------------------------
# 🧰 TOOLS
# ----------------------------------
tools = [
    get_time,
    system_info,
    read_file_tool,
    list_files_tool,
    summarize_resumes,
    rank_resumes
]

agent_executor = create_agent(llm, tools)

# ----------------------------------
# 💬 CHAT ENGINE
# ----------------------------------
chat_history = []

def chat_with_agent(user_input: str):
    global chat_history

    print(f"\n🧑 You: {user_input}")
    text = user_input.lower()

    try:
        # 🔥 DIRECT FAST ROUTING

        if "resume" in text and "summar" in text:
            print("\n🤖 Assistant:\n")
            print(summarize_resumes.invoke({}))
            return

        if "resume" in text and ("best" in text or "rank" in text):
            print("\n🤖 Assistant:\n")
            print(rank_resumes.invoke({}))
            return

        # 👉 fallback LLM
        chat_history.append(HumanMessage(content=user_input))

        result = agent_executor.invoke({
            "messages": chat_history
        })

        chat_history = result["messages"]
        print(f"\n🤖 Assistant: {chat_history[-1].content}")

    except Exception as e:
        print(f"\n❌ Error: {e}")


# ----------------------------------
# 🚀 RUN
# ----------------------------------
if __name__ == "__main__":
    print("=" * 60)
    print("🤖 FINAL LLM FILE ASSISTANT (ULTRA FAST 🚀)")
    print("Type 'exit' to quit")
    print("=" * 60)

    while True:
        query = input("\nAsk: ")

        if query.lower() in ["exit", "quit"]:
            print("👋 Exiting...")
            break

        chat_with_agent(query)