import sys
import os
import webbrowser
import threading
import time
from streamlit.web import cli as stcli

def resolve_path(path):
    if getattr(sys, "frozen", False):
        basedir = sys._MEIPASS
    else:
        basedir = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(basedir, path)

def start_browser():
    # 서버가 켜지는 시간을 충분히 기다림 (2초)
    time.sleep(2) 
    webbrowser.open("http://localhost:8501")

if __name__ == "__main__":
    script_path = resolve_path("llm_judge.py")
    
    # 별도 스레드에서 브라우저 실행 예약
    threading.Thread(target=start_browser, daemon=True).start()
    
    # Streamlit 서버 시작
    sys.argv = [
        "streamlit",
        "run",
        script_path,
        "--global.developmentMode=false",
        "--server.headless=true",
        "--server.port=8501",
        "--server.address=localhost"
    ]
    
    sys.exit(stcli.main())