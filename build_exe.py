import PyInstaller.__main__
import streamlit
import os
import shutil

# 1. Streamlit 경로 찾기
streamlit_path = os.path.dirname(streamlit.__file__)
print(f"✅ Streamlit Path Found: {streamlit_path}")

# 2. PyInstaller 실행
PyInstaller.__main__.run([
    'run_app.py',                  # 런처 스크립트
    '--name=LLM_Judge_v1.4.3',     # 실행 파일 이름
    '--onefile',                   # 단일 파일 생성
    '--clean',                     # 캐시 삭제
    # '--noconsole',               # [디버깅용] 일단 주석 처리 (검은 창 띄워서 에러 확인)
    
    # [핵심] Streamlit 정적 파일 복사 (404 해결)
    f'--add-data={streamlit_path};streamlit',
    
    # 소스 코드 포함
    '--add-data=llm_judge.py;.',
    
    # Metadata 에러 방지
    '--copy-metadata=streamlit',
    '--copy-metadata=tqdm',
    '--copy-metadata=regex',
    '--copy-metadata=requests',
    '--copy-metadata=packaging',
    '--copy-metadata=filelock',
    '--copy-metadata=numpy',
    '--copy-metadata=tokenizers',
    
    # 숨겨진 라이브러리 포함
    '--hidden-import=streamlit',
    '--hidden-import=openai',
    '--hidden-import=pandas',
    '--hidden-import=altair',
    '--hidden-import=pydeck',
    '--hidden-import=rich',
    '--hidden-import=watchdog',
])

print("🎉 Build Complete! Check the 'dist' folder.")