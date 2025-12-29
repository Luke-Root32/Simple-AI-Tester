import PyInstaller.__main__
import streamlit
import os

# 1. Streamlit 경로 찾기
streamlit_path = os.path.dirname(streamlit.__file__)
print(f"✅ Streamlit Path Found: {streamlit_path}")

# 2. PyInstaller 실행 (디버그 모드: 콘솔창 띄움)
PyInstaller.__main__.run([
    'run_app.py',                  
    '--name=LLM_Judge_Debug',      # 파일명에 Debug 표시
    '--onefile',                   
    '--clean',                     
    '--console',                   # [핵심] 검은 창을 띄워서 에러를 보여줌!
    
    # Streamlit 정적 파일 복사
    f'--add-data={streamlit_path};streamlit',
    
    # 소스 코드 포함
    '--add-data=llm_judge.py;.',
    
    # 필수 메타데이터 복사
    '--copy-metadata=streamlit',
    '--copy-metadata=tqdm',
    '--copy-metadata=regex',
    '--copy-metadata=requests',
    '--copy-metadata=packaging',
    '--copy-metadata=filelock',
    '--copy-metadata=numpy',
    '--copy-metadata=tokenizers',
    
    # 숨겨진 라이브러리 강제 포함
    '--hidden-import=streamlit',
    '--hidden-import=openai',
    '--hidden-import=pandas',
    '--hidden-import=altair',
    '--hidden-import=pydeck',
    '--hidden-import=rich',
    '--hidden-import=watchdog',
    '--hidden-import=tqdm',
])

print("🎉 Debug Build Complete! Check 'dist/LLM_Judge_Debug.exe'")