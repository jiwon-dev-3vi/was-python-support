# Python Support WAS

Flask와 MariaDB로 구성된 기본 단일 구조 프로젝트입니다.
DB 접속 정보는 별도 config 없이 `app.py`에 하드코딩되어 있습니다.

```powershell
docker compose up -d
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

- API: `GET/POST http://localhost:8083/api/tickets`
- MariaDB: `localhost:33062`, DB `support`
