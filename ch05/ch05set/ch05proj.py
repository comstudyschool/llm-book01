# crud_console.py
from typing import List, Dict

# ------------------------------
# 데이터 및 유틸
# ------------------------------
contents: List[Dict] = [
    {"title": "AI 뉴스", "views": 120, "likes": 45, "tags": ["AI", "News"]},
    {"title": "Python 강의", "views": 300, "likes": 120, "tags": ["Python", "Edu"]},
    {"title": "Media Talk", "views": 180, "likes": 65, "tags": ["Media", "Talk"]},
]

def to_int(s: str, default: int = 0) -> int:
    try:
        return int(s)
    except (TypeError, ValueError):
        return default

def input_nonempty(prompt: str) -> str:
    s = input(prompt).strip()
    if not s:
        print("입력이 비어 있다.")
    return s

def normalize_tags(s: str) -> List[str]:
    # 쉼표로 구분된 태그 문자열을 세트로 정리 후 사전순 리스트로 변환
    if not s.strip():
        return []
    tags = [t.strip() for t in s.split(",") if t.strip()]
    return sorted(set(tags))

# ------------------------------
# CRUD: Create
# ------------------------------
def create_item():
    print("\n[입력] 새 콘텐츠를 추가한다.")
    title = input_nonempty("제목: ")
    if not title:
        return
    views = to_int(input("조회수(정수): "), 0)
    likes = to_int(input("좋아요(정수): "), 0)
    tags = normalize_tags(input("태그(쉼표 구분, 예: AI,Python): "))

    contents.append({"title": title, "views": views, "likes": likes, "tags": tags})
    print("추가 완료.")

# ------------------------------
# CRUD: Read All
# ------------------------------
def read_all():
    print("\n[출력] 전체 콘텐츠 목록")
    if not contents:
        print("데이터가 없다.")
        return
    for i, c in enumerate(contents):
        print(f"{i:02d} | {c['title']} | views={c['views']} | likes={c['likes']} | tags={c['tags']}")

# ------------------------------
# Search
# ------------------------------
def search_by_title(q: str) -> List[int]:
    q = q.lower()
    return [i for i, c in enumerate(contents) if q in c["title"].lower()]

def search_menu():
    print("\n[검색] 제목에 포함된 키워드로 검색한다.")
    q = input_nonempty("검색어: ")
    if not q:
        return
    idxs = search_by_title(q)
    if not idxs:
        print("검색 결과가 없다.")
        return
    for i in idxs:
        c = contents[i]
        print(f"{i:02d} | {c['title']} | views={c['views']} | likes={c['likes']} | tags={c['tags']}")

# ------------------------------
# CRUD: Update
# ------------------------------
def update_item():
    print("\n[수정] 인덱스로 항목을 수정한다.")
    read_all()
    if not contents:
        return
    i = to_int(input("수정할 인덱스: "), -1)
    if i < 0 or i >= len(contents):
        print("유효하지 않은 인덱스이다.")
        return
    item = contents[i]
    print(f"현재: {item}")

    new_title = input("제목(그대로 두려면 Enter): ").strip()
    new_views = input("조회수(정수, Enter=유지): ").strip()
    new_likes = input("좋아요(정수, Enter=유지): ").strip()
    new_tags = input("태그(쉼표 구분, Enter=유지): ").strip()

    if new_title:
        item["title"] = new_title
    if new_views:
        item["views"] = to_int(new_views, item["views"])
    if new_likes:
        item["likes"] = to_int(new_likes, item["likes"])
    if new_tags:
        item["tags"] = normalize_tags(new_tags)

    print("수정 완료.")

# ------------------------------
# CRUD: Delete
# ------------------------------
def delete_item():
    print("\n[삭제] 인덱스로 항목을 삭제한다.")
    read_all()
    if not contents:
        return
    i = to_int(input("삭제할 인덱스: "), -1)
    if i < 0 or i >= len(contents):
        print("유효하지 않은 인덱스이다.")
        return
    removed = contents.pop(i)
    print(f"삭제 완료: {removed['title']}")

# ------------------------------
# Report (요약 지표)
# ------------------------------
def report():
    print("\n[리포트] 요약 지표")
    if not contents:
        print("데이터가 없다.")
        return
    n = len(contents)
    avg_views = sum(c["views"] for c in contents) / n
    top = max(contents, key=lambda x: x["likes"])
    print(f"- 항목 수: {n}")
    print(f"- 평균 조회수: {avg_views:.1f}")
    print(f"- 최고 좋아요: {top['title']} ({top['likes']})")

# ------------------------------
# Main Loop
# ------------------------------
def main():
    while True:
        print("\n=== 메뉴 ===")
        print("1) 입력  2) 출력  3) 검색  4) 수정  5) 삭제  6) 리포트  0) 종료")
        choice = input("번호 선택: ").strip()
        if choice == "1":
            create_item()
        elif choice == "2":
            read_all()
        elif choice == "3":
            search_menu()
        elif choice == "4":
            update_item()
        elif choice == "5":
            delete_item()
        elif choice == "6":
            report()
        elif choice == "0":
            print("프로그램을 종료한다.")
            break
        else:
            print("유효하지 않은 선택이다.")

if __name__ == "__main__":
    # 자동 실행 방지용
    # 외부의 다른 파일에서 모듈로 등록 했을 경우 실행하지 않음.
    main()
