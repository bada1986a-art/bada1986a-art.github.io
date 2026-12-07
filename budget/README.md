# 우리 집 가계부 (`/budget/`)

가족 기록장과 **별개의 앱**입니다. 저장소도 화면도 따로이고, 기록장 데이터(`familyRecord.v1`)는 읽지도 쓰지도 않습니다.

- 주소: https://bada1986a-art.github.io/budget/
- 저장: 이 기기 브라우저의 `localStorage` 키 `budget.v1` (서버로 보내지 않음)
- 화면: 이번 달(예산 게이지·지출 목록) · 고정지출 · 합계 · 결산
- 백업: 설정 → 내보내기 / 불러오기 (JSON)

## 파일

| 파일 | 설명 |
| --- | --- |
| `index.html` | 앱 전체 (HTML·CSS·JS 한 파일) |
| `manifest.webmanifest` | 홈 화면에 추가할 때 쓰는 앱 정보 |
| `sw.js` | 오프라인 캐시 (`budget-v1`) |
| `icon-192.png`, `icon-512.png`, `apple-touch-icon.png` | 앱 아이콘 |
| `tools/make_icons.py` | 아이콘 생성 스크립트 (Pillow) |
| `preview-budget-*.png` | 화면 미리보기 |

## 참고

- 금액은 3자리 콤마로 보여 주고, 입력은 `inputmode="numeric"`으로 숫자 키패드가 뜹니다.
- 예산 게이지는 80%부터 노란색, 예산을 넘기면 빨간색으로 바뀝니다.
- 고정지출 체크는 달마다 따로 저장됩니다. 체크한 금액은 고정지출 화면에서 따로 모아 보여 주고, "이번 달 지출" 합계에는 직접 적은 지출만 들어갑니다.
