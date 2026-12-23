"""Dry Bean · 7교시. 난이도 폴더에서 지정한 명령으로 실행합니다."""
from common.storage import require


def check_pair(prev,current):
    # TODO 20261223-B-07-03 · 정답이 다른 동일 측정값 차단 [필수]
    # 입력과 수행 · 같은 측정값을 가진 prev와 current의 Class가 같은지 require로 확인하세요.
    # 판단 기준 · 입력이 같은데 정답이 다르면 먼저 라벨을 검토해야 합니다. 첫 행 선택 정책으로 충돌을 숨기지 않습니다.
    # 확인 · 일치할 때만 한 쌍으로 처리하고 정답 충돌 시 중단합니다.
    # BEGIN 20261223-B-07-03
    # 동일한 16개 측정값에 서로 다른 품종 라벨이 붙은 충돌 데이터를 조용히 숨기지 않고 즉시 차단한다.
    require(prev['Class'] == current['Class'], '동일 측정값에 서로 다른 Class 충돌')
    # END 20261223-B-07-03
