# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 프로젝트 개요

`todo`는 터미널에서 메뉴로 쓰는 할 일 관리 프로그램입니다. `uv init --no-package`로 만든 Python 앱 프로젝트이고, 진입점은 [main.py](main.py)의 `main()`입니다.

- Python 버전: 3.15 이상 ([.python-version](.python-version), `pyproject.toml`의 `requires-python`)
- 패키지 관리: uv (`uv.lock`으로 의존성 버전 고정)
- 의존성: `rich` (목록을 표와 색깔로 출력)
- `--no-package` 프로젝트이므로 빌드 백엔드와 `src/` 레이아웃이 없습니다. 프로젝트 자체는 설치되지 않고, 스크립트를 바로 실행하는 방식으로 씁니다.

## 기능

`main()`이 메뉴 `1. 목록 보기  2. 추가  3. 완료  4. 삭제  5. 종료  6. 검색`을 5번을 고를 때까지 반복합니다. 메뉴 번호마다 함수가 하나씩 있습니다.

- `show_todos(todos, numbers=None, title=...)`: rich `Table`로 번호·상태·할 일 3열 표를 출력합니다. 완료는 초록색 "완료"로 표시합니다. 제목은 `Text()`로 감싸서 제목 속 `[ ]`가 rich 마크업으로 해석되지 않게 합니다. `numbers`(1부터 세는 번호 목록)를 주면 그 할 일만 원래 번호 그대로 보여 줍니다.
- `search_todos()`: 검색어를 입력받아 제목에 그 검색어가 들어간 할 일만 표로 보여 줍니다. 영어 대소문자는 구분하지 않습니다.
- `add_todo()`: 제목을 입력받아 추가합니다. 빈 제목은 거절합니다.
- `complete_todo()`, `delete_todo()`: 공통 함수 `ask_number()`로 표를 보여 주고 번호를 입력받습니다. `ask_number()`는 1부터 세는 번호를 리스트 인덱스(0부터)로 바꿔 돌려주고, 잘못된 입력이면 `None`을 돌려줍니다.

## 파일 구조

- [main.py](main.py): 프로그램 전체 (저장·불러오기, 화면 출력, 메뉴 처리)
- `todos.json`: 할 일 데이터 파일. 프로그램이 처음 저장할 때 자동으로 만들어집니다.
- `pyproject.toml`, `uv.lock`: 프로젝트 설정과 의존성 버전

## 데이터 저장 (todos.json)

- 위치: `main.py`와 같은 폴더 (`TODO_FILE = Path(__file__).parent / "todos.json"`). 어느 폴더에서 실행해도 같은 파일을 씁니다.
- 형식: 할 일 객체의 리스트. 각 객체는 `title`(문자열)과 `done`(true/false)을 가집니다.
  ```json
  [
    { "title": "장보기", "done": false }
  ]
  ```
- 시작할 때 `load_todos()`로 불러옵니다. 파일이 없으면 빈 목록으로 시작합니다.
- 추가·완료·삭제할 때마다 `save_todos()`로 목록 전체를 바로 덮어씁니다 (`utf-8`, `ensure_ascii=False`, `indent=2`).
- JSON 형식이 깨진 파일은 처리하지 않습니다. 이 경우 시작할 때 오류가 납니다.

## 자주 쓰는 명령

```powershell
uv run main.py            # 가상환경(.venv)을 자동으로 맞춘 뒤 실행
uv add <패키지>           # 런타임 의존성 추가 (pyproject.toml과 uv.lock 갱신)
uv add --dev <패키지>     # 개발용 의존성 추가 (예: pytest, ruff)
uv sync                   # uv.lock 기준으로 .venv 동기화
```

아직 테스트와 린터가 설정되어 있지 않습니다. 추가할 때는 `uv add --dev`로 설치하고 `uv run pytest`, `uv run pytest tests/test_x.py::test_name`(단일 테스트), `uv run ruff check .`처럼 `uv run`을 통해 실행하세요.

## 규칙

- 나는 코딩 초보자야. 설명은 쉬운 한국어로 해 줘.
- 코드에는 한국어 주석을 달아 줘.
- 새 패키지를 설치하기 전에 왜 필요한지 먼저 알려 줘.
- 파이썬 실행은 `uv run`을, 패키지 설치는 `uv add`를 사용해.
- 사용자 입력을 받는 프로그램은 네가 실행하지 말고, 내가 실행할 명령만 알려 줘.
- `pyproject.toml`을 직접 고쳤다면 `uv lock`으로 잠금 파일을 갱신해.
- 커밋 메시지는 한국어로, 무엇을 했는지 한 줄로 써 줘.
- 기능이 완성되고 동작을 확인하면 커밋할지 나에게 물어봐 줘.
