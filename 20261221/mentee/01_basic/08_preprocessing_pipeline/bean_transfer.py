"""Dry Bean · 8교시. 실행은 난이도 폴더의 dry_bean.py에서 합니다."""


def select_columns(processed, schema):
    # TODO 20261221-B-08-03 · 전달할 열과 학습에 쓸 열 구분 [필수]
    # 입력 · processed는 sample_id, 16개 측정값, Class 순서의 표입니다. schema의 numeric 목록을 읽어 열 이름과 순서를 정하세요.
    # 수행 · 모든 행에서 해당 열만 같은 순서로 선택한 독립적인 DataFrame을 반환합니다. 원본과 전달 CSV는 그대로 두세요.
    # 확인 · 13,611 × 16입니다. 식별자와 정답이 포함되지 않아야 합니다. 12/23에 넘기는 processed.csv는 여전히 18열입니다.
    # BEGIN 20261221-B-08-03
    # 식별자와 정답 열을 제외하고 스키마의 numeric 순서대로 16개 입력 특성만 독립 복사본으로 선택한다.
    return processed[list(schema["numeric"])].copy()
    # END 20261221-B-08-03
