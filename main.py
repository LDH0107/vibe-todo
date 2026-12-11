# 할 일 관리 프로그램
# 할 일 목록은 todos.json 파일에 저장하고, 시작할 때 다시 불러옵니다.

# json: 데이터를 파일에 저장하고 불러오는 도구
# Path: 파일 경로를 다루기 쉽게 해 주는 도구
# 둘 다 파이썬에 기본으로 들어 있어서 따로 설치할 필요가 없습니다.
import json
from pathlib import Path

# rich: 터미널에 표와 색깔을 예쁘게 그려 주는 패키지 (uv add rich로 설치)
# Console은 화면에 출력하는 도구, Table은 표를 만드는 도구,
# Text는 글자를 꾸밈 명령 없이 그대로 보여 주는 도구입니다.
from rich.console import Console
from rich.table import Table
from rich.text import Text

# 화면 출력에 쓸 Console을 하나 만들어 둡니다.
console = Console()

# 저장할 파일 위치: 이 main.py 파일과 같은 폴더의 todos.json
# (어느 폴더에서 실행하든 항상 같은 파일을 쓰도록 합니다.)
TODO_FILE = Path(__file__).parent / "todos.json"


def load_todos():
    """todos.json 파일에서 할 일 목록을 불러옵니다.
    파일이 없으면 빈 목록을 돌려줍니다."""
    if not TODO_FILE.exists():
        return []

    # encoding="utf-8"은 한글이 깨지지 않게 해 줍니다.
    with open(TODO_FILE, "r", encoding="utf-8") as file:
        # json.load()는 파일 내용을 파이썬 리스트/딕셔너리로 바꿔 줍니다.
        return json.load(file)


def save_todos(todos):
    """할 일 목록을 todos.json 파일에 저장합니다."""
    with open(TODO_FILE, "w", encoding="utf-8") as file:
        # ensure_ascii=False: 한글을 그대로 저장합니다.
        # indent=2: 사람이 읽기 좋게 줄을 바꾸고 들여쓰기합니다.
        json.dump(todos, file, ensure_ascii=False, indent=2)


def show_todos(todos, numbers=None, title="할 일 목록"):
    """할 일 목록을 번호, 상태, 할 일 세 칸짜리 표로 보여 줍니다.
    numbers에 번호 목록(1부터 시작)을 주면 그 번호의 할 일만 보여 줍니다.
    (검색 결과를 보여 줄 때 원래 번호를 그대로 쓰기 위해서입니다.)"""
    if not todos:
        print("할 일이 없습니다.")
        return

    # numbers를 주지 않았으면 모든 번호(1, 2, 3, ...)를 보여 줍니다.
    if numbers is None:
        numbers = range(1, len(todos) + 1)

    # 표를 만들고 맨 위에 제목을 붙입니다.
    table = Table(title=title)
    # 표의 칸(열)을 왼쪽부터 차례로 만듭니다. justify는 글자 정렬 방향입니다.
    table.add_column("번호", justify="right")
    table.add_column("상태", justify="center")
    table.add_column("할 일")

    for number in numbers:
        # 사람은 1번부터 세지만, 리스트는 0번부터 세므로 1을 뺍니다.
        todo = todos[number - 1]
        # [green]...[/green] 사이의 글자는 초록색으로 보입니다.
        if todo["done"]:
            status = "[green]완료[/green]"
        else:
            status = "미완료"
        # 표에 한 줄(행)을 추가합니다. 표에는 글자(문자열)만 넣을 수 있어서
        # 번호는 str()로 바꿔 줍니다.
        # 제목에 [ ] 글자가 들어 있으면 색깔 명령으로 잘못 읽힐 수 있어서,
        # 제목은 Text로 감싸 적힌 글자 그대로 보여 줍니다.
        table.add_row(str(number), status, Text(todo["title"]))

    console.print(table)


def add_todo(todos):
    """새 할 일을 입력받아 목록에 추가합니다."""
    # strip()은 앞뒤 공백을 지워 줍니다.
    title = input("할 일 제목: ").strip()
    if not title:
        print("제목이 비어 있어서 추가하지 않았습니다.")
        return

    # 할 일 하나는 제목(title)과 완료 여부(done)를 담은 딕셔너리입니다.
    todos.append({"title": title, "done": False})
    save_todos(todos)  # 바뀐 목록을 바로 저장합니다.
    print(f"'{title}'을(를) 추가했습니다.")


def ask_number(todos):
    """할 일 번호를 입력받아 목록의 위치(0부터 시작)를 돌려줍니다.
    잘못 입력하면 None을 돌려줍니다."""
    if not todos:
        print("할 일이 없습니다.")
        return None

    show_todos(todos)
    text = input("번호: ").strip()

    # 숫자가 아닌 글자를 입력하면 안내하고 끝냅니다.
    if not text.isdigit():
        print("숫자를 입력해 주세요.")
        return None

    number = int(text)
    # 1부터 목록 길이까지만 올바른 번호입니다.
    if number < 1 or number > len(todos):
        print("없는 번호입니다.")
        return None

    # 사람은 1번부터 세지만, 리스트는 0번부터 셉니다.
    return number - 1


def complete_todo(todos):
    """고른 할 일을 완료로 표시합니다."""
    index = ask_number(todos)
    if index is None:
        return

    todos[index]["done"] = True
    save_todos(todos)  # 바뀐 목록을 바로 저장합니다.
    print(f"'{todos[index]['title']}'을(를) 완료했습니다.")


def delete_todo(todos):
    """고른 할 일을 목록에서 지웁니다."""
    index = ask_number(todos)
    if index is None:
        return

    # pop()은 그 위치의 항목을 꺼내면서 목록에서 지웁니다.
    removed = todos.pop(index)
    save_todos(todos)  # 바뀐 목록을 바로 저장합니다.
    print(f"'{removed['title']}'을(를) 삭제했습니다.")


def search_todos(todos):
    """검색어를 입력받아, 제목에 그 검색어가 들어간 할 일만 보여 줍니다."""
    if not todos:
        print("할 일이 없습니다.")
        return

    keyword = input("검색어: ").strip()
    if not keyword:
        print("검색어가 비어 있습니다.")
        return

    # 검색어가 들어간 할 일의 번호(1부터 시작)를 모읍니다.
    # lower()로 둘 다 소문자로 바꿔서 영어 대소문자를 구분하지 않고 찾습니다.
    found = []
    for number, todo in enumerate(todos, start=1):
        if keyword.lower() in todo["title"].lower():
            found.append(number)

    if not found:
        print(f"'{keyword}'이(가) 들어간 할 일이 없습니다.")
        return

    show_todos(todos, numbers=found, title=f"'{keyword}' 검색 결과")


def main():
    # 시작할 때 파일에서 할 일 목록을 불러옵니다. (파일이 없으면 빈 목록)
    todos = load_todos()

    # 5번(종료)을 고를 때까지 계속 반복합니다.
    while True:
        print()
        print("===== 할 일 관리 =====")
        print("1. 목록 보기  2. 추가  3. 완료  4. 삭제  5. 종료  6. 검색")
        choice = input("메뉴를 고르세요: ").strip()

        if choice == "1":
            show_todos(todos)
        elif choice == "2":
            add_todo(todos)
        elif choice == "3":
            complete_todo(todos)
        elif choice == "4":
            delete_todo(todos)
        elif choice == "5":
            print("프로그램을 종료합니다.")
            break  # while 반복문을 빠져나갑니다.
        elif choice == "6":
            search_todos(todos)
        else:
            print("1부터 6 사이의 숫자를 입력해 주세요.")


# 이 파일을 직접 실행했을 때만 main()을 부릅니다.
if __name__ == "__main__":
    main()
