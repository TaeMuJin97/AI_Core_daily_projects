# Dry Bean 인수인계서 · 01_basic

해당 교시가 끝날 때마다 마지막 칸을 본인의 기록으로 채우세요. 파일만 확인했다면 DB, E5, 롤백에는 `not_run`을 기록하고 `offline_preview`라고 명시하세요. 관찰하지 않은 값을 성공으로 쓰지 마세요.

| 교시 | 확인할 항목 | 근거와 판단 |
|---|---|---|
| 01 | 수신 방식과 원천 버전 | bundled 수신(`outputs/day21/received_sn461uz3`, 1교시 audit `etl__4rm249c`: `verified_files`, 13,611행); UCI Dry Bean Dataset(`Dry_Bean_Dataset.xlsx`, `source_sha256`: `a9efa69741c6c5d95167c962a13da23a456f7e940402a5add12639790e01f714`, CC BY 4.0) |
| 01 | 인계 기록 SHA-256 | `b3391411aa5c0b22a56fbc91f402fc7f589ddb09a15e0ae7d6a7204490c35f15` (`outputs/day21/latest.json` 및 `day28_manifest.json` 일치) |
| 01 | processed.csv SHA-256 | `35728f9ef0d53b1969b6867cbdc16607fd95044ba92f5826ecbdeb39cd980bbd` (13,611행 × 18열, `handoff.json` 및 `day28_manifest.json` 일치) |
| 02 | 원천 → 대상 | `Dry_Bean_Dataset.xlsx`(`source_files` 등록) → `day04_etl.day04_lab.structured_records` (`structured_mode=mapped`, `iris_records` 0건 분리; 2교시 dbcheck `etl_3vnml_yn`: PostgreSQL 18.6, pgvector 0.8.7, 13개 테이블 확인) |
| 03 | 열과 타입 | 18열(`sample_id`: int, 측정값 16열 `Area`~`ShapeFactor4`[`AspectRation` 원천 철자]: float, `Class`: str 7품종; `mapping_sha256`: `d081abd35e1028a50a6e1c68bd114df05cd11838bf2bfa11c5d7ccbc45bbc692`); 3교시 `etl_6gfynhfk`에서 `structured_records` 13,611건 신규 적재(`source_files` inserted 1 / skipped 4) |
| 04·05 | 문서와 정형 데이터의 구분 | E5(`intfloat/multilingual-e5-small`, 384차원 float32, `model_key`: `ee5c2de55efe03f8d1c0ea74ed7c7fe980d4973acccab481eacdcff584f2740c`)는 비정형 문서 청크 427건(PDF 426·HTML 1)만 `chunk_embeddings`에 적재·재사용(5교시 `etl_qfzg763y` 신규 427건, 8교시 skipped 427건); Dry Bean 13,611건은 E5 미전달 |
| 06 | 동일 입력 반복 | 6교시 `etl_zo27t2bo` 및 8교시 `etl_0eexocx5` 모두 `replay.passed=true`; 임시 Key 실험(426→+1→0) 일치, Dry Bean 재실행 시 관계형 전 테이블(`structured_records` 13,611 포함) 및 벡터(427) 모두 `inserted=0`(`attempted=skipped`), `vector_fingerprint`(`4d50e8d867acc6e9a7c919d5a84eb54d0447fb23eed5cff833f22b86cb781839`) 유지 |
| 07 | 저장값·롤백 확인 | 7교시 verify(`etl_i_ksmjyt`: `ETL-001`~`007`·`BEAN-001` pass, 읽기전용 `ETL-008` `not_run`) 및 8교시 `etl_0eexocx5`(`ETL-001`~`008`·`BEAN-001` 전원 pass, `technical_complete=true`, DB `structured_records` 13,611·`chunk_embeddings` 427 일치, 68쌍 라벨 충돌 0건); rollback(`etl_q_q52_5r`·`etl_0eexocx5`: `fk_rejected=true`, parent/child 잔여 0건, pass) |
| 08 | 본인 통합 실행 ID | `etl_0eexocx5` (`08_etl_pipeline/outputs/etl_0eexocx5`, `status=completed`, `verify_outputs.py` 통과; DB run_id: rel `af3674c7191249ceb07a28e568a22bff`, emb `40cf78a1da804233b0460ed24a4964b8`, replay rel `03c9306b6b0d486da4eb3e95f1c71ab2`, replay emb `5f3314772a6541ef99f288d57f138d8d`) |
| 08 | 통합 실행의 첫 적재 통계 | 선행 3·5교시 적재 완료 후 실행되어 첫 적재 전 테이블 `inserted=0`(`attempted=skipped`): `structured_records` 13,611(0/13,611), `source_files` 5(0/5), `document_records` 59(0/59), `document_chunks` 427(0/427), `pdf_table_rows` 41(0/41), `excel_records` 150(0/150), `image_assets` 1(0/1), `iris_records` 0(0/0), `chunk_embeddings` 427(0/427, `encoded=0`) |
| 08 | 후보 사본과 제외 근거 | DB 원본 13,611행 보존; 학습 후보 `dry_bean.csv`는 13,543행 × 17열(측정값 16열+`target`, `sample_id` 제외). 16개 측정값·`Class`가 모두 같은 68쌍(전부 `HOROZ`, 1,928→1,860)에서 최소 `sample_id`만 유지하고 68행 제외(분할 간 동일값 유입 방지 정책, `duplicate_pairs.csv`에 68쌍 기록) |
| 08 | 다음 담당자에게 전달할 값 | `08_etl_pipeline/outputs/etl_0eexocx5/export_review/` 내 `mapped_records.jsonl`(13,611행), `day28/`(`dry_bean.csv`, `duplicate_pairs.csv`, `day28_manifest.json`, `README.md`), `dataset_manifest.json`(`sha256`: `dbb86bc1f08f70b6b85dc7a296d5d59cde217a18633e05cf715f2983c353e401`); 12/28 설정: `DATA_PATH="data/custom/dry_bean.csv"`, `TARGET_COLUMN="target"`, `EXCLUDE_COLUMNS=[]`, `ENCODING="utf-8-sig"`, `TASK_TYPE="classification"`(train만 fit) |
| 08 | dry_bean.csv SHA-256 | `af60566fc5a311f15a3367484232f60efae463cff688e25faf7f3a99a3b14f89` (`day28_manifest.json`·`dataset_manifest.json`·`Dry_Bean_인계.md` 기준 해시 일치) |
| 08 | 수행 범위와 사용 승인 | `mode=live_review`(실제 DB·E5·재실행·롤백·`verify_outputs.py` 완료, `technical_complete=true`); `quality_status=review_required`, `training_approved=false` — 12/28 학습 사용 전 담당자의 이용 조건(CC BY 4.0)·중복 처리·정답 열 최종 검토 및 승인 필요 |

실제 통합 실행은 `etl_report.json`, `quality_report.json`, `incremental_report.json`과 `export_review/day28/`를 대조합니다. 다음 단계에서는 `data/Dry_Bean_인계.md`를 참고합니다.
