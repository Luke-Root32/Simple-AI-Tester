# ⚖️ S.A.I.T (Simple AI Tester)

**The Pathway between User and AI** A simple, automated tool for benchmarking On-Device AI (Local LLMs).

---

### 🌍 Language Select
**[ 🇺🇸 English ](#english)** | **[ 🇰🇷 한국어 ](#korean)**

---

<div id="english"></div>

## 🇺🇸 English

### Introduction
**S.A.I.T** is a tool designed to allow anyone to easily test and evaluate the performance of On-Device AI (Local LLMs) without complex procedures. It automates the entire process of **[Take Exam → AI Grading → History Recording]**, helping users efficiently verify and utilize various local models.

### 🚀 Quick Start Guide (Ready in 3 Mins)

**0. Prerequisites**
* **LM Studio Users:** Click `Start Server` in the Developer tab.
* **Ollama Users:** Ensure Ollama is running.
* **Source Code Users:** Run `pip install -r requirements.txt` then `streamlit run llm_judge.py`.

**1. Connect 🔌**
1. Run `sait.exe`.
2. Select **[API Provider]** (LM Studio / Ollama) on the left sidebar.
3. Click **[Check Connection]**. Verify status is **🟢 Connected**.

**2. Take Exam ✍️**
1. Go to **[Take Exam]** tab.
2. Click **[Start Generating]**. The AI will answer 20 benchmark questions.

**3. Grading & Results 💯**
1. Go to **[Grading]** tab.
2. Select a **[Select Detected Model]** (We recommend selecting an AI model with higher performance and capability than the model used for the test).
3. Click **[Start Evaluation]**.
4. Check reports in the **[History]** tab.

### 📦 Installation
* **Windows User:** Download the latest `s.a.i.t_v2.1.3.zip` from the **[Releases]** section on the right.
* **Developer:**

    git clone https://github.com/LukeRoot/SAIT.git
    pip install -r requirements.txt
    streamlit run llm_judge.py

### ⚠️ License & Disclaimer
* **Free for Personal & Non-Profit Use Only.**
* **Commercial use and unauthorized redistribution are strictly prohibited.**
* OpenAI API costs are the user's responsibility.

---
### Developed by **Luke·Root** (Assisted by Google Gemini)
📧 **E-Mail:** [25l0403r1206@gmail.com](mailto:25l0403r1206@gmail.com)
📝 **Blog:** [lrdirectory.tistory.com](https://lrdirectory.tistory.com)

---
<br>
<br>
<br>

<div id="korean"></div>

## 🇰🇷 Korean

### 소개 (Introduction)
**사잇(S.A.I.T)**은 복잡한 과정 없이 **[시험 응시 → AI 채점 → 결과 기록]**의 전 과정을 자동화하여, 사용자가 다양한 로컬 모델(Local LLM)을 효율적으로 검증하고 활용할 수 있도록 돕는 도구입니다.

### 🚀 퀵 스타트 가이드 (3분 완성)

**0. 준비 사항**
* **LM Studio:** 좌측의 [개발자] 메뉴에서 [Status: Running]을 On하여 녹색으로 활성화 합니다.
* **Ollama:** 프로그램이 실행 중이어야 합니다.

**1. 연결 (Connect) 🔌**
1. `sait.exe`를 실행합니다.
2. 좌측 메뉴에서 **[API 제공자]**를 선택합니다.
3. 좌측 메뉴 중 [사용 모델 선택]에서 시험에 응시할 AI 모델을 선택 합니다.
4. 파란색 **[연결 확인]** 버튼을 눌러 **🟢 Connected** 상태를 확인합니다.

**2. 시험 응시 (Take Exam) ✍️**
1. 상단 **[시험 응시]** 탭으로 이동합니다.
2. **[답변 생성 시작]** 버튼을 클릭하면 AI가 20문항에 대한 답안을 작성합니다.

**3. 채점 및 결과 (Grading & Result) 💯**
1. **[채점 하기]** 탭으로 이동합니다.
2. 채점을 담당할 심사 AI 모델을 좌측의 [사용 모델 선택]에서 선택하세요. (시험 응시 했던 AI 모델보다 성능과 완성도가 높은 AI 모델 선택을 추천합니다)
3. **[AI 채점 시작]**을 누르면 채점이 진행됩니다.
4. **[결과 기록]** 탭에서 성적표를 확인하고 다운로드하세요.

### 📦 설치 및 실행
* **실행 파일(Windows):** 우측 **Releases** 메뉴에서 최신 버전(`zip`)을 다운로드하여 실행하세요.
* **소스 코드 실행(Developer):**

    git clone https://github.com/LukeRoot/SAIT.git
    pip install -r requirements.txt
    streamlit run llm_judge.py

### ⚠️ 라이선스 및 주의사항 (License)
* 본 소프트웨어는 **개인 및 비영리 목적**으로 누구나 무료로 사용할 수 있습니다.
* **영리 목적의 상업적 이용 및 무단 재배포를 금지**합니다.
* 상업적 사용 문의는 개발자에게 연락 바랍니다.

---
### Developed by **Luke·Root** (Assisted by Google Gemini)
📧 **E-Mail:** [25l0403r1206@gmail.com](mailto:25l0403r1206@gmail.com)
📝 **Blog:** [lrdirectory.tistory.com](https://lrdirectory.tistory.com)