synthetic: 실제 자료 없음. 모듈 목록과 규칙만.
# 모듈 보관함 (module shelf)

다시 쓸 수 있는 부품은 **모듈 하나 = 브랜치 하나**로 쌓아 둔다. 보관 브랜치는 main에 머지하지 않는다. 필요할 때 그 브랜치의 `modules/<이름>/` 폴더를 가져다 쓴다(복사 또는 `pip install git+…@<브랜치>#subdirectory=modules/<이름>`).

## 규칙
1. 브랜치 이름: `claude/module-<이름>` (main에서 갈라 `modules/<이름>/`만 추가)
2. 폴더: `pyproject.toml` · `src/<패키지>/` · `tests/` · `README.md`(출처 저장소·커밋, 공개 API, 시험 결과, 이 저장소에서 쓸 때 주의, 한계)
3. 시험은 폴더 안에서 혼자 돌아야 한다: `cd modules/<이름> && python -m pytest -q`. 시험 글은 첫 줄 `synthetic`.
4. 원본을 고치면 같은 커밋 기준으로 다시 복사하고 README 출처 줄을 갱신한다(모듈 쪽에서 로직을 따로 고치지 않는다).
5. 비밀값·실자료·마스킹 사전은 넣지 않는다. 새 모듈을 만들면 아래 표에 한 줄 추가한다.

## 목록
| 모듈 | 브랜치 | 패키지 | 출처 | 시험 | 이 저장소 적용 |
|---|---|---|---|---|---|
| security-guard | `claude/module-security-guard` | `guard_core` | legal-intake-fastapi-lab `packages/intake_guard` @ `4fc98d52fa26` | 20 passed | 법률용 주제 판정·LEGAL_ABUSE 분리 필요, 의료 마스킹 부족 |
| marketing-answer | `claude/module-marketing-answer` | `marketing_guard` | 같은 곳 | 12 passed | 의료 광고 규칙 묶음 필요(규제 확인 후) |

## 다음 후보
- rra `guard/injection_check.py`(검색 글 안의 주입 문장 검사)
- 정본 마스킹 `redact.py`(R-007)와 security-guard 마스킹 통합본
