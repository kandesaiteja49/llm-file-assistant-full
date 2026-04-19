import os
from datetime import datetime
from typing import Optional, List, Dict

# Optional imports (graceful fallback)
try:
    import PyPDF2
except ImportError:
    PyPDF2 = None

try:
    import docx
except ImportError:
    docx = None


# ---------------------------------------------------
# 📄 READ FILE
# ---------------------------------------------------
def read_file(filepath: str) -> Dict:
    """
    Reads content from TXT, PDF, DOCX files
    Returns structured response with metadata
    """
    try:
        if not os.path.exists(filepath):
            return {"status": "error", "message": "File not found"}

        if not os.path.isfile(filepath):
            return {"status": "error", "message": "Not a file"}

        ext = os.path.splitext(filepath)[1].lower()
        content = ""

        # ---------------- TXT ----------------
        if ext == ".txt":
            with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
                content = f.read()

        # ---------------- PDF ----------------
        elif ext == ".pdf":
            if not PyPDF2:
                return {"status": "error", "message": "PyPDF2 not installed"}

            with open(filepath, "rb") as f:
                reader = PyPDF2.PdfReader(f)
                pages = []
                for page in reader.pages:
                    text = page.extract_text()
                    if text:
                        pages.append(text)
                content = "\n".join(pages)

        # ---------------- DOCX ----------------
        elif ext == ".docx":
            if not docx:
                return {"status": "error", "message": "python-docx not installed"}

            doc = docx.Document(filepath)
            content = "\n".join([para.text for para in doc.paragraphs])

        else:
            return {"status": "error", "message": f"Unsupported file type: {ext}"}

        return {
            "status": "success",
            "content": content.strip(),
            "metadata": {
                "filename": os.path.basename(filepath),
                "extension": ext,
                "size_bytes": os.path.getsize(filepath),
                "last_modified": datetime.fromtimestamp(
                    os.path.getmtime(filepath)
                ).strftime("%Y-%m-%d %H:%M:%S"),
            },
        }

    except Exception as e:
        return {"status": "error", "message": str(e)}


# ---------------------------------------------------
# 📂 LIST FILES
# ---------------------------------------------------
def list_files(directory: str, extension: Optional[str] = None) -> List[Dict]:
    """
    Lists files in a directory with metadata
    Optional filtering by extension (e.g., '.txt')
    """
    try:
        if not os.path.exists(directory) or not os.path.isdir(directory):
            return []

        results = []

        for file in os.listdir(directory):
            path = os.path.join(directory, file)

            if os.path.isfile(path):
                ext = os.path.splitext(file)[1].lower()

                # FIX: avoid modifying input param inside loop
                if extension:
                    ext_filter = extension if extension.startswith(".") else f".{extension}"
                    if ext != ext_filter.lower():
                        continue

                results.append({
                    "name": file,
                    "path": path,
                    "extension": ext,
                    "size_bytes": os.path.getsize(path),
                    "last_modified": datetime.fromtimestamp(
                        os.path.getmtime(path)
                    ).strftime("%Y-%m-%d %H:%M:%S"),
                })

        return results

    except Exception:
        return []


# ---------------------------------------------------
# ✍️ WRITE FILE
# ---------------------------------------------------
def write_file(filepath: str, content: str) -> Dict:
    """
    Writes content to a file, creates directories if needed
    """
    try:
        directory = os.path.dirname(filepath)

        if directory:
            os.makedirs(directory, exist_ok=True)

        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)

        return {
            "status": "success",
            "path": filepath,
            "size_bytes": len(content)
        }

    except Exception as e:
        return {"status": "error", "message": str(e)}


# ---------------------------------------------------
# 🔍 SEARCH IN FILE
# ---------------------------------------------------
def search_in_file(filepath: str, keyword: str) -> Dict:
    """
    Case-insensitive keyword search with context
    Returns surrounding lines
    """
    try:
        data = read_file(filepath)

        if data.get("status") != "success":
            return data

        content = data.get("content", "")
        lines = content.split("\n")

        keyword_lower = keyword.lower()
        matches = []

        for i, line in enumerate(lines):
            if keyword_lower in line.lower():
                start = max(0, i - 1)
                end = min(len(lines), i + 2)
                context = "\n".join(lines[start:end])
                matches.append(context)

        return {
            "status": "success",
            "keyword": keyword,
            "match_count": len(matches),
            "matches": matches,
        }

    except Exception as e:
        return {"status": "error", "message": str(e)}