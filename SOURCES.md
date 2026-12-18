# Medical Codex · 도메인 치환 원본과 검증

대상 저장소는 [medical-Psychiatry](https://github.com/ai-agent-orchestrator/medical-Psychiatry)입니다. 확인한 원격 작업본에는 티저 브랜치만 있어 공개 원본으로 별도 로컬 작업본을 구성했습니다.

- PostgreSQL 원본 `legal-security-refactor` [`eff41165f6edf8a0f33c483b0f4456cae619d966`](https://github.com/ai-agent-orchestrator/legal-security-refactor/commit/eff41165f6edf8a0f33c483b0f4456cae619d966)
- 문서 검사·마스킹 원본 `legal-security-refactor` [`f99640c433fbc5ddeecb8ead7986d0cebb8ce5af`](https://github.com/ai-agent-orchestrator/legal-security-refactor/commit/f99640c433fbc5ddeecb8ead7986d0cebb8ce5af)
- 입력 정책 기준 `legal-intake-fastapi-lab` [`c351a6511a6a020919702ec5995c1f65c18386bf`](https://github.com/ai-agent-orchestrator/legal-intake-fastapi-lab/commit/c351a6511a6a020919702ec5995c1f65c18386bf)

| 원본 파일 | 원본 Git blob SHA | 적용 위치 또는 증거 |
|---|---|---|
| [`db/pgvector/001_init.sql`](https://github.com/ai-agent-orchestrator/legal-security-refactor/blob/eff41165f6edf8a0f33c483b0f4456cae619d966/db/pgvector/001_init.sql) | `8c04610aa1ee322dbc4a2b1f8de2544571acc262` | `db/001_init.sql` |
| [`integrations/pgvector_rag.py`](https://github.com/ai-agent-orchestrator/legal-security-refactor/blob/eff41165f6edf8a0f33c483b0f4456cae619d966/integrations/pgvector_rag.py) | `5203ca6f541bffbae057e43f15d441946f0be084` | `app/rag/store.py` |
| [`integrations/test_pgvector_rag.py`](https://github.com/ai-agent-orchestrator/legal-security-refactor/blob/eff41165f6edf8a0f33c483b0f4456cae619d966/integrations/test_pgvector_rag.py) | `432e12085e16f53aa61620a574d8d163cf42692d` | `tests/test_store.py`의 청킹·벡터 시험 |
| [`integrations/requirements-pgvector.txt`](https://github.com/ai-agent-orchestrator/legal-security-refactor/blob/eff41165f6edf8a0f33c483b0f4456cae619d966/integrations/requirements-pgvector.txt) | `34dc4d18ed758b720354e498723f5a5efbd89aab` | `requirements.txt`의 psycopg 고정 버전 |
| [`.github/workflows/verify-pgvector.yml`](https://github.com/ai-agent-orchestrator/legal-security-refactor/blob/eff41165f6edf8a0f33c483b0f4456cae619d966/.github/workflows/verify-pgvector.yml) | `eb4c52e6128f0502ce116b8e4dd938ef398af629` | 원본 통합시험 확인 |
| [`integrations/pii_patterns.json`](https://github.com/ai-agent-orchestrator/legal-security-refactor/blob/f99640c433fbc5ddeecb8ead7986d0cebb8ce5af/integrations/pii_patterns.json) | `200dd72a546025327365f6719f649cba2f75babc` | `app/security/pii_patterns.json` |
| [`integrations/reference_policy.py`](https://github.com/ai-agent-orchestrator/legal-security-refactor/blob/f99640c433fbc5ddeecb8ead7986d0cebb8ce5af/integrations/reference_policy.py) | `8abadf192c4c3251ae22d739d9cd75e852d6b964` | `app/security/reference_policy.py` |
| [`integrations/legal_rag.py`](https://github.com/ai-agent-orchestrator/legal-security-refactor/blob/f99640c433fbc5ddeecb8ead7986d0cebb8ce5af/integrations/legal_rag.py) | `d0bfc2648986486cc1beba721e83266059b8fca4` | `app/security/screening.py`의 검사 함수와 상수 |
| [`integrations/legal_rag.patch`](https://github.com/ai-agent-orchestrator/legal-security-refactor/blob/f99640c433fbc5ddeecb8ead7986d0cebb8ce5af/integrations/legal_rag.patch) | `2c69fc8115585e70e046649825242142b8e20b18` | `policy_core.py`에 해당하는 패치 |
| [`integrations/test_legal_rag.py`](https://github.com/ai-agent-orchestrator/legal-security-refactor/blob/f99640c433fbc5ddeecb8ead7986d0cebb8ce5af/integrations/test_legal_rag.py) | `ac8361f59905756b670779fd286b7c0fd242781a` | `tests/test_screening.py`의 문서 검사 시험 4개 |
| [`app/security/policy_core.py`](https://github.com/ai-agent-orchestrator/legal-intake-fastapi-lab/blob/c351a6511a6a020919702ec5995c1f65c18386bf/app/security/policy_core.py) | `63d3b488a5a07a77dc21bb0a56131916edd3f27f` | `app/security/policy_core.py`의 패치 기준 |

입력 정책의 원본 패치 적용 직후 blob SHA는 `6c297bb22f550d61d59a44301244c28ed3a36e83`입니다. [원본 Actions 검증](https://github.com/ai-agent-orchestrator/legal-security-refactor/actions/runs/50199298245)에서 `RAG_TEST_PGVECTOR=1`로 실제 PostgreSQL 등록·벡터 검색 단계가 성공했습니다.

## 로컬 검증 방법

프로젝트 루트에서 Python 3.11 이상을 사용합니다. SQL 초기화는 새 데이터베이스에 한 번 적용합니다. 통합시험은 지정한 DB에 테스트용 스키마를 만들고 시험 후 제거하므로 해당 계정에 스키마 생성 권한이 필요합니다.

```powershell
python -m pip install -r requirements.txt
python -B -m unittest discover -v
$env:RAG_PGVECTOR_DSN = '<테스트 PostgreSQL 연결 문자열>'
$env:RAG_TEST_PGVECTOR = '1'
python -B -m unittest discover -v
```

시드는 `db/001_init.sql`이 적용된 DB를 향하도록 `RAG_PGVECTOR_DSN`을 설정한 후 `python -m scripts.seed`로 실행합니다. 평가 기준은 전체 문서 Top-5에서 기본 12문항 중 10건입니다. `RAG_EVAL_MIN_HITS`로 기준을 지정할 수 있습니다. 기본 `demo-hash-v1` 평가에는 외부 임베딩 API가 사용되지 않습니다.

합성 코퍼스 12건의 저작권 표시는 각 카탈로그 항목의 `CC0-1.0`으로 지정했습니다.

## 이번 작업의 시험 결과

- Windows 네이티브 PostgreSQL 16.15 및 pgvector 0.8.6에서 `RAG_TEST_PGVECTOR=1`과 `RAG_EVAL_MIN_HITS=12`를 지정해 34개 시험을 모두 통과했습니다.
- 문서 12건 등록 및 재시드 중복 0건, 분류 제약, 원본과 동일한 두 테이블의 열 목록, 분류 필터와 전체 코퍼스 Top-5 검색을 검증했습니다. 기대 문서 적중은 12/12였습니다.
- 대상 저장소의 티저 브랜치와 별도로 로컬 작업본을 준비했습니다.
