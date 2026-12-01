# samverse234-ai-python
=================================================
1. Git Bash를 기본 터미널로 설정
1) VS Code에서 Ctrl + Shift + P를 누릅니다.
2) 아래 명령어를 검색합니다.

Terminal: Select Default Profile
=================================================


=================================================
1. 로컬 서버 실행
python -m uvicorn app:app --reload

정상적으로 실행되면 다음과 같은 메시지가 나타납니다.
INFO: Uvicorn running on http://127.0.0.1:8000
INFO: Started reloader process
INFO: Started server process
INFO: Application sta
=================================================
2. 브라우저에서 접속
로컬 개발 서버
http://localhost:8000

app.py 기준 화면입니다.
=================================================
3. 로컬 및 운영 서버 주소
구분	로컬 개발 환경	실제 운영 환경
홈페이지	localhost:8000	samversecore.com
Swagger	localhost:8000/docs	samversecore.com/docs
ReDoc	localhost:8000/redoc	samversecore.com/redoc
API 상태	localhost:8000/api/health	samversecore.com/api/health
=================================================
4. 자주 사용하는 서버 명령어
기능	명령어
개발 서버 실행	python -m uvicorn app:app --reload
포트 변경	python -m uvicorn app:app --reload --port 5040
서버 종료	Ctrl + C
가상환경 활성화	conda activate venv
가상환경 종료	conda deactivate
=================================================
5. React·Next.js와 Python 비교
구분	Next.js	Python FastAPI
개발 서버 실행	npm run dev	python -m uvicorn app:app --reload
기본 포트	3000	8000 (Uvicorn)
패키지 설치	npm install	python -m pip install
의존성 관리	package.json	requirements.txt
코드 수정 자동 반영	지원	--reload 옵션으로 지원