# 음식 배달 수수료 계산기

FastAPI를 사용한 음식 배달 플랫폼별 수수료 비교 계산기입니다.

## 기능

### 두잇 (Doit) 수수료 계산
- **투데이**: 30% (중개수수료 + 배달료) + 3% (카드수수료)
- **스페셜 (~9,900원)**: 6.8% (중개수수료) + 3% (카드수수료) + 2,900원 (배달료)
- **스페셜 (10,000원~)**: 9.8% (중개수수료) + 3% (카드수수료) + 2,900원 (배달료)
- **일반 두잇**: 9.8% (중개수수료) + 3% (카드수수료) + 2,900원 (배달료)

### 쿠팡이츠, 배달의민족 수수료 계산
- **중개수수료**: 7.8% (상위 35% 기준)
- **결제수수료**: 3%
- **배달비**: 3,400원

### VAT 계산
모든 수수료에 대해 부가세 10% 별도 계산 (중개수수료 + 카드수수료 + 배달료) * 1.1

## 설치 및 실행

### 1. 필요한 패키지 설치
```bash
pip install -r requirements.txt
```

### 2. 서버 실행
```bash
python main.py
```
또는
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### 3. 웹 브라우저에서 접속
- 메인 페이지: http://localhost:8000
- API 문서: http://localhost:8000/docs
- 커스텀 API 정보: http://localhost:8000/api/docs

### 4. 로그인 정보 : 문의 spellrain@naver.com
- **아이디**: 문의
- **비밀번호**: 문의

> 처음 접속 시 브라우저에서 로그인 창이 나타납니다.

## API 사용법

### POST /calculate
음식 총액을 입력받아 각 플랫폼별 수수료를 계산합니다.

**요청 예시:**
```json
{
    "total_price": 15000
}
```

**응답 예시:**
```json
{
    "original_price": 15000,
    "doit": {
        "투데이": {
            "broker_fee": 4500,
            "card_fee": 450,
            "delivery_fee": 0,
            "vat": 495,
            "total_fee": 5445,
            "final_price": 20445
        },
        "스페셜(~9,900)": {
            "broker_fee": 1020,
            "card_fee": 450,
            "delivery_fee": 2900,
            "vat": 437,
            "total_fee": 4807,
            "final_price": 19807
        },
        "스페셜(10,000~)": {
            "broker_fee": 1470,
            "card_fee": 450,
            "delivery_fee": 2900,
            "vat": 482,
            "total_fee": 5302,
            "final_price": 20302
        },
        "일반두잇": {
            "broker_fee": 1470,
            "card_fee": 450,
            "delivery_fee": 2900,
            "vat": 482,
            "total_fee": 5302,
            "final_price": 20302
        }
    },
    "coupang": {
        "broker_fee": 1170,
        "card_fee": 450,
        "delivery_fee": 3400,
        "vat": 502,
        "total_fee": 5522,
        "final_price": 20522
    },
    "baemin": {
        "broker_fee": 1170,
        "card_fee": 450,
        "delivery_fee": 3400,
        "vat": 502,
        "total_fee": 5522,
        "final_price": 20522
    }
}
```

## 파일 구조
```
shdocs/
├── main.py              # FastAPI 메인 애플리케이션
├── requirements.txt     # 필요한 Python 패키지 목록
├── README.md           # 프로젝트 설명서
└── templates/
    └── index.html      # 웹 인터페이스 HTML 템플릿
```

## 주요 특징

1. **PWA 지원**: 안드로이드에서 앱처럼 설치 및 사용 가능
2. **커스텀 로그인**: 팝업 대신 웹 페이지 로그인 인터페이스
3. **안드로이드 최적화**: 모바일 터치 인터페이스에 최적화된 반응형 디자인
4. **세션 기반 인증**: 쿠키 기반 로그인 시스템
5. **직관적인 웹 인터페이스**: 음식 총액만 입력하면 모든 플랫폼의 수수료를 한 번에 비교
6. **실시간 계산**: FastAPI를 통한 빠른 응답
7. **상세한 수수료 분석**: 중개수수료, 카드수수료, 배달료, VAT를 각각 표시
8. **API 제공**: 다른 시스템과 연동 가능한 RESTful API

## 계산 공식

### 두잇 플랫폼
- **투데이**: `총액 * 0.30 + 총액 * 0.03 + ((총액 * 0.30 + 총액 * 0.03) * 0.1)`
- **스페셜/일반**: `총액 * 중개수수료율 + 총액 * 0.03 + 2900 + ((중개수수료 + 카드수수료 + 배달료) * 0.1)`

### 쿠팡이츠/배달의민족
- **총 비용**: `총액 * 0.078 + 총액 * 0.03 + 3400 + ((중개수수료 + 카드수수료 + 배달료) * 0.1)`

## PWA (Progressive Web App) 기능

- **앱 설치**: 브라우저에서 "앱으로 설치" 버튼 클릭으로 홈 화면에 설치 가능
- **오프라인 지원**: Service Worker를 통한 기본 캐싱 기능
- **네이티브 앱 경험**: 전체 화면 모드로 앱처럼 사용
- **아이콘 및 스플래시**: 커스텀 아이콘과 테마 설정

## Render 배포

### 1. GitHub에 코드 업로드
```bash
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/yourusername/fee-calculator.git
git push -u origin main
```

### 2. Render에서 배포
1. [render.com](https://render.com) 접속 및 가입
2. "New" > "Web Service" 선택
3. GitHub 리포지토리 연결
4. 빌드 설정:
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:$PORT`
   - **Environment**: Python 3
5. 환경변수 설정:
   - `SECRET_KEY`: 자동 생성 또는 임의의 문자열

### 3. 자동 배포
- GitHub에 코드 푸시 시 자동으로 Render에 배포
- `render.yaml` 파일로 설정 자동화

## 보안 기능

- **쿠키 기반 인증**: 세션 쿠키를 이용한 안전한 로그인
- **세션 관리**: 24시간 유효한 로그인 세션
- **API 보호**: 모든 API 엔드포인트가 인증 필요
- **로그아웃**: 원클릭 로그아웃 기능

## 안드로이드 최적화

- **PWA 지원**: 앱처럼 설치 및 사용 가능
- **터치 최적화**: 터치 반응성 및 하이라이트 제거
- **모바일 UI**: 작은 화면에 최적화된 레이아웃
- **숫자 입력**: 안드로이드 숫자 키패드 자동 활성화
- **오프라인 지원**: Service Worker로 기본 캐싱

## 참고사항

- 모든 수수료는 부가세(VAT) 별도입니다
- 큐레이션 기상할증 500원, 일반두잇 기상할증 700원은 별도 계산이 필요합니다
- 쿠팡이츠와 배달의민족은 상위 35% 기준 수수료율을 적용했습니다
- 로그인 없이는 계산기를 사용할 수 없습니다

## 문의사항

계산 로직이나 수수료율에 대한 문의사항이 있으시면 이슈를 등록해 주세요.
spellrain@naver.com