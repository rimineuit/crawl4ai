from fastapi import FastAPI
from pydantic import BaseModel
import subprocess
import json
import sys
import os
import re

app = FastAPI()
env = os.environ.copy()

env["PYTHONIOENCODING"] = "utf-8"
env["PYTHONUTF8"] = "1"

class DB_URL(BaseModel):
    db_url: str

@app.get("/check")
def check_env():
    return {"python_executable": sys.executable}

def run_script(script_name: str, db_url: str = None):
    """Hàm chạy script và xử lý kết quả."""
    try:
        script_path = os.path.abspath(script_name)
        result = subprocess.run(
            [sys.executable, script_path, db_url],
            capture_output=True,
            text=True,
            check=True,
            env=env,
            encoding='utf-8'
        )
        matches = re.findall(r"\[\{.*\]", result.stdout, re.DOTALL)
        json_str = matches[-1] if matches else None
        if not json_str:
            return {
                "error": "Không tìm thấy JSON trong stdout",
                "stdout": result.stdout
            }
        return json.loads(json_str)
    except subprocess.CalledProcessError as e:
        return {"error": "Script lỗi", "details": e.stderr}
    except Exception as e:
        return {"error": "Lỗi không xác định", "details": str(e)}


@app.post("/crawl/fireant")
def crawl_links_fireant(body: DB_URL):
    db_url = body.db_url
    return run_script("fireant.py", db_url)

@app.post("/crawl/vietstock")
def crawl_links_vietstock(body: DB_URL):
    db_url = body.db_url
    return run_script("vietstock.py", db_url)

class EasyCrawlRequest(BaseModel):
    url: str
    type_output: str = "html"
@app.post("/get_cleaned_html")
def crawl_easy(body: EasyCrawlRequest):
    url = body.url
    type_output = body.type_output
    try:
        result = subprocess.run(
            [sys.executable, "get_cleaned_html.py", url, type_output],
            capture_output=True,
            text=True,
            check=True,
            env=env,
            encoding='utf-8'
        )
        matches = re.findall(r"\{.*\}", result.stdout, re.DOTALL)
        json_str = matches[-1] if matches else None
        if not json_str:
            return {
                "error": "Không tìm thấy JSON trong stdout",
                "stdout": result.stdout
            }
        return json.loads(json_str)
    except subprocess.CalledProcessError as e:
        return {"error": "Script lỗi", "details": e.stderr}
    except Exception as e:
        return {"error": "Lỗi không xác định", "details": str(e)}
    