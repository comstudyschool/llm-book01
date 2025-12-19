template = """
[역할] {role}
[요청] {task}
[출력 형식] {format}
[제약] {constraints}

위 조건에 따라 답하시오.
"""

prompt = template.format(
    role="데이터 과학 강사",
    task="정규화(normalization)의 개념을 설명하라.",
    format="1) 개념 2) 예시 3) 적용 상황 4) 주의점",
    constraints="간결하게 작성"
)

print(prompt)
