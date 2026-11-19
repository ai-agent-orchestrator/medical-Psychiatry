synthetic

# 비동기 비용설계 — GraphRAG 적재 개발안

2026-11-19 · 설계 초안 · 실행 코드 구현 전 D1–D7 검토 대상

## 1. 목적과 기존 설계의 연결

대량 문서를 검수 전용 지식그래프로 변환하면서 동시 요청, 토큰 지출, 중복 적재, 부분 실패를 통제한다. [HITL GraphRAG 개발안](HITL_GRAPHRAG_DEVELOPMENT_PLAN.md)의 적재·승인 경계를 구체화한다. [시장 포지셔닝](MARKET_POSITIONING.md)의 검수·비용 전략과 연결하며, 실제 환자 자료는 이 저장소에 넣지 않는다. 의료진 판단·진단·예측·처방 변경을 자동화하지 않는다.

### 원안에서 바로잡을 전제

| 원안 | 개발 기준 |
| --- | --- |
| Semaphore(5)이 모든 API·DB 작업을 보호 | 프로세스·이벤트 루프 내 공유 한도다. LLM·임베딩·DB 각각 제한하고 여러 Worker의 전역 한도도 둔다. |
| run_async 1회 = 조문 수만큼 호출 | 청킹·스키마 추출·재시도·임베딩 배치 등에 따라 다르다. 실제 하위 호출을 계측한다. |
| 조문 35개 = 35회·1분 | 특정 환경에서 검증할 가설이다. 문서·토큰·청크·배치·모델·지연을 기록해 측정한다. |
| 재실행 전 DB 초기화 필수 | 운영은 고유 키와 차등 적재가 기본이다. 초기화는 별도 합성 테스트 DB에서만 허용한다. |
| 한도 초과 시 로컬 우회 | 보안·품질·모델 사용 권한·자원 예산이 승인된 경로에서만 가능하다. 승인·비용 게이트를 우회하지 않는다. |

## 2. Java 21 + Python 역할 분담

```text
Spring Boot / Java 21
  인증·기관/대상 ACL → PRE/POST 승인 검사 → 예산 예약
  → job + outbox 원자적 저장 → 202 + job_id 반환
                    ↓ 인증된 내부 작업 전달
영속 작업 큐 [용량·테넌트 할당·작업 lease]
                    ↓
Python AI Worker
  문서 해시/버전 대조 → 청킹 → LLM 추출 → 검수
  → 임베딩 → Neo4j 검수 영역 적재 → 완전성 검사
  → 검토 대기 → 전문가 승인 → 운영 검색 판본 전환
                    ↓
호출별 비용 정산·감사·실패 복구
```

가상 스레드는 요청당 스레드 비용을 줄이는 선택지다. 큐·DB 풀·모델 처리량·기관별 예산을 늘려주지는 않는다. Spring에도 동시 접수·대기열 상한을 둔다. 과부하 시 명시적인 재시도 응답을 제공하며 모델 작업을 웹 요청 수명에 묶지 않는다.

PRE_RETAINER/PRE_CONSULTATION에서는 기존 정책대로 로컬 포함 LLM 호출 0회다. 분석 승인·자료 사용 권한·예산 승인 이후에만 작업을 실행한다. Neo4j 연결 라이브러리·Java/Spring 버전은 구현 시 고정한다.

## 3. 동시성 상한과 역압력

| 자원 | 초기 설정 예시 | 보호 단위 |
| --- | --- | --- |
| 문서 작업 | INGEST_JOB_CONCURRENCY=2 | 한 Worker의 실행 문서 수 |
| LLM 추출 | LLM_CONCURRENCY=5 | 실제 외부 추출 요청 |
| 임베딩 | EMBEDDING_CONCURRENCY=2 | 실제 임베딩 API 요청 |
| DB 쓰기 | NEO4J_WRITE_CONCURRENCY=2 | 짧은 쓰기 트랜잭션 |
| 청크 대기열 | CHUNK_QUEUE_CAPACITY=100 | 대기 중 청크 수; 메모리 바이트 상한도 별도 적용 |
| 테넌트 공정성 | 기관별 실행·대기 상한 | 한 고객의 전체 자원 독점 방지 |

숫자는 성능 보장이 아니라 실험 시작값이다. 설정은 .env.example에 비밀값 없이 문서화하고 1 이상의 정수·허용 최대값을 시작 시 검증한다. 한도 초과 작업 생성 전부터 큐가 생산자를 기다리게 한다.

Semaphore는 RPM·TPM 제한기가 아니다. 제공자·계정·모델별 요청/토큰 버킷을 별도로 두고, 여러 프로세스·서버에서는 전역 토큰 예약 또는 중앙 스케줄러를 사용한다. Worker마다 5개면 Worker 4개에서 최대 20개가 될 수 있다.

SimpleKGPipeline 바깥의 문서 Semaphore만으로 내부 청크 호출을 제한했다고 판단하지 않는다. 라이브러리 내부 LLM·임베딩·writer 병렬화를 확인하고 실제 호출 어댑터에서 공유 제한기를 적용한다. 파이프라인 인스턴스의 재진입 안전성을 확인하기 전에는 동시 공유하지 않는다. API 문서에는 임베딩 컴포넌트 자체의 max_concurrency도 있으므로 중첩 병렬화를 검증한다. [Neo4j GraphRAG API](https://neo4j.com/docs/neo4j-graphrag-python/current/api.html)

### gather와 Semaphore 사용 원칙

다음은 구현 계약을 보여주는 의사 코드다. 외부 함수의 실제 구현·검증이 필요하며 복사 실행용 코드가 아니다.

```python
# synthetic: pseudocode; shared once per worker event loop
llm_slots = asyncio.Semaphore(5)
embedding_slots = asyncio.Semaphore(2)
write_slots = asyncio.Semaphore(2)

async def extract_one(chunk):
    await reserve_call_budget_and_rate_tokens(chunk)
    async with llm_slots:
        async with asyncio.timeout(60):
            return await tracked_llm_extract(chunk)

async def process_one(chunk):
    # Reuse successful extraction after a DB failure; do not call LLM again.
    candidate = await load_or_extract_checkpoint(chunk, extract_one)
    await validate_candidate(candidate)
    async with embedding_slots:
        embedding = await load_or_embed_with_budget(candidate)
    async with write_slots:
        await write_staging_in_short_transaction(candidate, embedding)

async def process_bounded_batch(batch):
    # batch itself is bounded; production ingestion uses a bounded queue.
    results = await asyncio.gather(
        *(process_one(chunk) for chunk in batch),
        return_exceptions=True,
    )
    await persist_each_result_and_failures(batch, results)
```

대규모 전체 청크를 gather에 한 번에 넣지 않는다. 제한된 배치 또는 asyncio.Queue(maxsize=...)와 고정 소비자를 사용한다. gather의 예외 기본 동작은 다른 태스크 전체 취소가 아니므로, 위 방식은 결과별 실패를 빠짐없이 기록한다. 작업 취소는 전파하고 외부 과금 결과가 불명확한 호출은 UNKNOWN으로 정산한다. 중단 시 함께 취소해야 하는 단계는 TaskGroup을 검토한다. [Python 비동기 태스크](https://docs.python.org/3/library/asyncio-task.html), [Semaphore](https://docs.python.org/3/library/asyncio-sync.html)

LLM·임베딩 호출 중 DB 트랜잭션을 열어두지 않는다. AsyncDriver는 수명주기에서 관리하고 동시 작업마다 별도 세션을 사용한다. 연결 풀에 읽기·승인 업무 여유를 남긴다. 자동 재시도되는 DB 트랜잭션 함수 안에서 외부 LLM을 호출하지 않는다. [Neo4j 동시 실행](https://neo4j.com/docs/python-manual/current/concurrency/), [트랜잭션과 재시도](https://neo4j.com/docs/python-manual/current/transactions/)

## 4. 6중 비용 제어

| 게이트 | 실행 규칙 | 차단·보류 조건 |
| --- | --- | --- |
| 1. 업무 승인 | PRE 모델 호출 0회; 분석 목적·ACL·승인 확인 | 승인·자료 사용 권한 없음 |
| 2. 사전 산출 | 조문·청크·예상 입력/출력 토큰·임베딩·검수·재시도 포함 | 문서 크기·건수·예상 비용 상한 초과 |
| 3. 예산 예약 | 기관/일/작업 예산을 원자적으로 예약 | 가용 예산 부족; 승인 대기 |
| 4. 호출 통제 | 요청·토큰 한도, 타임아웃, 최대 출력, 허용 모델 라우팅 | 호출 전 예산·RPM·TPM 부족 |
| 5. 재사용·재시도 | 해시·버전 캐시; 변경 청크만 처리; 재시도 상한 | 영구 오류·전체 마감시간 초과 |
| 6. 계측·정산 | 실제 usage·중복 시도·취소 호출 정산, 잔여 예약 해제 | 누적 지출·실측 오차 초과 시 신규 호출 중단 |

```text
예상 비용 = Σ모델(예상 입력 토큰 × 입력 단가
                     + 최대 출력 토큰 × 출력 단가)
          + 임베딩 예상 비용 + 검수 예상 비용 + 재시도 여유
```

단가 단위·통화·가격 기준일·모델 버전을 기록한다. OCR/STT·로컬 GPU·저장·서버 비용은 별도 운영비로 산출한다. 로컬 모델도 무료가 아니며 RAM/VRAM·큐·시간 상한을 둔다. 동시 작업의 예산 예약은 원자적으로 수행해 각각 예산 검사를 통과한 뒤 합계가 초과하는 상황을 막는다. 과금 정보가 늦게 도착하면 보수적으로 예약을 유지하고 사후 대사한다.

로컬/상용 라우팅 키: 자료 전송 정책, 승인 상태, 작업 유형, 품질 검증 버전, 가용 자원. 외부 전송 금지 자료는 상용 모델로 폴백하지 않는다. 로컬 품질 부족 시 전문가 검토로 보류한다.

## 5. 멱등성과 그래프 스키마

| 대상 | 키·메타데이터 |
| --- | --- |
| Document | tenant_id, document_id, source_version, source_type, source_uri, title, content_hash, collected_at, valid_from/to |
| Article | document_key, article_no, chapter, title, 원문 좌표; 조문 번호는 문서 내에서 식별 |
| Chunk | chunk_key, document_key, article_no, chunk_index, text_hash, 원문 좌표, chunker_version |
| IngestionJob | job_key, pipeline_version, schema_version, model_version, 상태, lease, attempt, 비용 예약 ID |
| 추출 후보·관계 | source_chunk_key, 추출 버전, predicate, 출발/도착 ID, 조건·시점·검토 상태 |

키는 필드 경계를 보존하는 정규화 직렬화와 해시로 만든다. document_key는 tenant + document_id + source_version, chunk_key는 document_key + chunker_version + 위치 + text_hash, job_key는 문서 키 + 원문 해시 + pipeline/schema/model 버전으로 계산한다. 입력 조건이 같은 작업은 같은 키를 가져야 한다. 동일 source_version에 다른 해시가 들어오면 덮어쓰지 않고 판본 충돌로 격리한다.

고유 제약 마이그레이션은 적재보다 먼저 수행한다. 기존 중복 검사·복구가 선행돼야 한다. 아래는 설치 Neo4j 버전에서 확인할 Cypher 예시다.

```cypher
CREATE CONSTRAINT document_key_unique IF NOT EXISTS
FOR (d:Document) REQUIRE d.document_key IS UNIQUE;
CREATE CONSTRAINT chunk_key_unique IF NOT EXISTS
FOR (c:Chunk) REQUIRE c.chunk_key IS UNIQUE;
CREATE CONSTRAINT job_key_unique IF NOT EXISTS
FOR (j:IngestionJob) REQUIRE j.job_key IS UNIQUE;
```

키는 필수로 검증하며 고유 제약만으로 누락 키를 차단했다고 가정하지 않는다. writer가 실제로 결정적 ID와 MERGE를 쓰도록 어댑터를 검증한다. 제약만 추가해도 랜덤 ID 기반 적재 중복이 사라지는 것은 아니다. 관계도 결정적 식별과 MERGE 정책을 갖추고 동시 재실행으로 검증한다. 이름만 같은 개체는 자동 병합하지 않는다.

동일 작업 키는 원자적 claim·lease·heartbeat로 한 Worker만 소유한다. lease 만료 뒤 복구할 때 이전 Worker가 늦게 쓰지 못하도록 fencing token 또는 원자적 소유권 버전 검사를 적용한다. 변경 청크는 새 판본에 적재하고, 삭제된 청크는 새 운영 판본에서 제외한다. 모든 필수 단계 성공·전문가 승인 후 활성 판본 포인터를 전환한다. 이전 승인 판본은 그때까지 유지한다.

운영 전체 삭제는 재실행 절차에 넣지 않는다. 합성 테스트 DB 초기화는 고정 allowlist·환경·DB명 확인과 별도 권한으로 제한한다. Night Coder는 작업 manifest·해시·버전을 확인해 완료 단계는 건너뛰고 실패 단계만 재개하며 초기화를 자동 선택하지 않는다.

## 6. 실패 복구와 상태 전이

```text
RECEIVED → ESTIMATED → RESERVED → QUEUED → RUNNING
 → STAGED → REVIEW_PENDING → APPROVED → PUBLISHED

분기: APPROVAL_PENDING / RETRY_WAIT / FAILED / QUARANTINED / CANCELLED
```

- 429·일시적 5xx: Retry-After와 지수 백오프·jitter, 재시도 비용·횟수·전체 마감시간 제한. 대기 중 호출 슬롯은 반납한다.
- 권한·스키마·잘못된 입력: 반복 재시도하지 않고 격리한다.
- DB 일시 오류: 보관된 추출·임베딩 결과로 쓰기만 재시도한다.
- 결과가 불명확한 네트워크 타임아웃: 작업 키로 DB 반영 여부를 조회하고 모델 과금은 별도 대사한다.
- Worker 중단·승인 철회: 신규 호출을 중지하고 체크포인트·예약·lease를 복구한다. 완료된 모델 호출 비용은 취소로 없어지지 않는다.
- 부분 성공: 운영 검색에 노출하지 않고 검수 전용 영역에 유지한다. 검토 완료와 게시 완료는 별도 상태다.

## 7. eval/ 평가와 인수 기준

| 평가 | 검증 방법 | 합격 기준 |
| --- | --- | --- |
| retrieval_hit@k | 검색한 (문서 ID, 판본, 조문 ID)와 골든셋 허용 근거 집합 대조 | 질문별 하나 이상 적중 여부; 승인된 별도 목표 적용 |
| evidence_recall@k | 필수 근거 집합 중 회수한 비율 | 복수 조문·예외 누락을 hit와 별도 측정 |
| path 검증 | 연결·방향·시점·원문·ACL 대조 | 존재만 하는 경로를 정답으로 인정하지 않음 |
| 동시성 | 가짜 API/DB로 in-flight 계측, 다중 Worker 포함 | 설정된 전역·자원별 한도 초과 0건 |
| 멱등성 | 같은 입력 반복·동시 재실행·중단 재개 | 논리 Document/Chunk/관계 중복 0건 |
| 판본 변경 | 수정·삭제·재청킹·동일 버전 해시 충돌 | 승인 전 운영 판본 유지, 충돌 격리 |
| 비용 | 다중 작업 예약 경쟁·타임아웃·중복 재시도 | 미승인 호출 0건, 예산 소진 후 신규 호출 0건 |
| 장애 | 429·DB 락·Worker 종료·승인 철회 주입 | 재시도 상한 준수, 부분 결과 운영 노출 0건 |
| 격리 | 타 기관 캐시·그래프·근거 접근 시도 | 교차 접근 성공 0건 |

조문 문자열만 비교하면 다른 법령·판본의 같은 번호를 정답으로 오인한다. 골든셋에 문서·판본·원문 좌표와 복수 허용 근거를 보존한다. 검색 적중은 답변 정확성이나 임상 유효성을 대신하지 않는다. 평가 자료는 모두 합성으로 만든다.

35조문 실험은 입력 길이·청크 수·실제 호출·토큰·동시성·재시도·모델·환경을 고정해 수행한다. 처리시간 P50/P95, 큐 대기, 429, DB 락 대기, 캐시 적중, 토큰·비용 오차를 기록한다. 미측정 값을 성능 실적으로 제시하지 않는다.

## 8. 구현 순서와 산출물

1. 입력·승인·자료 전송 정책, 키·판본·비용 단위를 확정한다.
2. job/outbox·예산 예약·lease·전역 제한기와 설정 계약을 설계한다.
3. 고정 라이브러리 버전에서 내부 병렬화와 writer ID 정책을 확인한다.
4. 제한된 청크 큐·호출 계측·추출 캐시·검수 전용 writer 어댑터를 구현한다.
5. 장애·재실행·비용 경쟁·근거 검색 합성 평가를 통과한다.
6. 전문가 승인과 활성 판본 전환·복원 절차를 검증한다.

산출물: 비밀값 없는 환경 설정 예시, 키·상태 명세, 제약 마이그레이션, 비용 manifest, 합성 평가셋, 장애 보고서, 운영·복구 절차. 이 문서 추가는 구현 또는 성능 검증 완료를 뜻하지 않는다.

## 9. 공식 참고 자료

- [Python asyncio 태스크·gather·TaskGroup](https://docs.python.org/3/library/asyncio-task.html)
- [Python asyncio Semaphore](https://docs.python.org/3/library/asyncio-sync.html)
- [Neo4j GraphRAG 파이프라인](https://neo4j.com/docs/neo4j-graphrag-python/current/user_guide_pipeline.html)
- [Neo4j KG Builder](https://neo4j.com/docs/neo4j-graphrag-python/current/user_guide_kg_builder.html)
- [Neo4j GraphRAG API](https://neo4j.com/docs/neo4j-graphrag-python/current/api.html)
- [Neo4j Python 동시 트랜잭션](https://neo4j.com/docs/python-manual/current/concurrency/)
- [Neo4j Python 트랜잭션](https://neo4j.com/docs/python-manual/current/transactions/)
