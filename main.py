from fastapi import FastAPI, Request, Depends, HTTPException, status, Form, Cookie
from fastapi.responses import HTMLResponse, RedirectResponse, JSONResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import uvicorn
from pathlib import Path
import secrets
import hashlib
import os

app = FastAPI(title="음식 배달 수수료 계산기")

# 정적 파일 서빙
app.mount("/static", StaticFiles(directory="static"), name="static")

# 템플릿 설정
templates = Jinja2Templates(directory="templates")

# 로그인 정보
USER_CREDENTIALS = {
    "admin": "112233"
}

# 세션 저장소 (실제 프로덕션에서는 Redis 등 사용)
active_sessions = set()

# 비밀 키
SECRET_KEY = os.getenv("SECRET_KEY", "your-secret-key-here")

class FoodPrice(BaseModel):
    total_price: float

def calculate_doit_fees(total_price: float):
    """두잇 수수료 계산"""
    results = {}
    
    # 투데이: 3% (중개수수료) + 3% (카드수수료) + 2,900원 (배달료)
    today_broker = total_price * 0.03
    today_card = total_price * 0.03
    today_delivery = 2900
    today_vat = (today_broker + today_card + today_delivery) * 0.1
    total_fee = today_broker + today_card + today_delivery + today_vat
    final_price = total_price - total_fee
    
    results['투데이'] = {
        'broker_fee': today_broker,
        'broker_rate': '3%',
        'card_fee': today_card,
        'card_rate': '3%',
        'delivery_fee': today_delivery,
        'delivery_rate': '2,900원',
        'vat': today_vat,
        'total_fee': total_fee,
        'final_price': final_price
    }
    
    # 스페셜 (~9,900): 6.8% (중개수수료) + 3% (카드수수료) + 2,900원 (배달료)
    special_low_broker = total_price * 0.068
    special_low_card = total_price * 0.03
    special_low_delivery = 2900
    special_low_vat = (special_low_broker + special_low_card + special_low_delivery) * 0.1
    total_fee = special_low_broker + special_low_card + special_low_delivery + special_low_vat
    final_price = total_price - total_fee
    
    results['스페셜(~9,900)'] = {
        'broker_fee': special_low_broker,
        'broker_rate': '6.8%',
        'card_fee': special_low_card,
        'card_rate': '3%',
        'delivery_fee': special_low_delivery,
        'delivery_rate': '2,900원',
        'vat': special_low_vat,
        'total_fee': total_fee,
        'final_price': final_price
    }
    
    # 스페셜 (10,000~): 9.8% (중개수수료) + 3% (카드수수료) + 2,900원 (배달료)
    special_high_broker = total_price * 0.098
    special_high_card = total_price * 0.03
    special_high_delivery = 2900
    special_high_vat = (special_high_broker + special_high_card + special_high_delivery) * 0.1
    total_fee = special_high_broker + special_high_card + special_high_delivery + special_high_vat
    final_price = total_price - total_fee
    
    results['스페셜(10,000~)'] = {
        'broker_fee': special_high_broker,
        'broker_rate': '9.8%',
        'card_fee': special_high_card,
        'card_rate': '3%',
        'delivery_fee': special_high_delivery,
        'delivery_rate': '2,900원',
        'vat': special_high_vat,
        'total_fee': total_fee,
        'final_price': final_price
    }
    
    # 일반 두잇: 9.8% (중개수수료) + 3% (카드수수료) + 2,900원 (배달료)
    general_broker = total_price * 0.098
    general_card = total_price * 0.03
    general_delivery = 2900
    general_vat = (general_broker + general_card + general_delivery) * 0.1
    total_fee = general_broker + general_card + general_delivery + general_vat
    final_price = total_price - total_fee
    
    results['일반두잇'] = {
        'broker_fee': general_broker,
        'broker_rate': '9.8%',
        'card_fee': general_card,
        'card_rate': '3%',
        'delivery_fee': general_delivery,
        'delivery_rate': '2,900원',
        'vat': general_vat,
        'total_fee': total_fee,
        'final_price': final_price
    }
    
    return results

def calculate_coupang_baemin_fees(total_price: float):
    """쿠팡, 배민 수수료 계산"""
    broker_fee = total_price * 0.078  # 7.8%
    card_fee = total_price * 0.03     # 3%
    delivery_fee = 3400               # 3,400원
    vat = (broker_fee + card_fee + delivery_fee) * 0.1
    total_fee = broker_fee + card_fee + delivery_fee + vat
    final_price = total_price - total_fee
    
    return {
        'broker_fee': broker_fee,
        'broker_rate': '7.8%',
        'card_fee': card_fee,
        'card_rate': '3%',
        'delivery_fee': delivery_fee,
        'delivery_rate': '3,400원',
        'vat': vat,
        'total_fee': total_fee,
        'final_price': final_price
    }

def create_session_token(username: str) -> str:
    """세션 토큰 생성"""
    data = f"{username}{secrets.token_hex(16)}"
    return hashlib.sha256(data.encode()).hexdigest()

def get_current_user(session_token: str = Cookie(None)):
    """세션 토큰으로 사용자 인증"""
    if not session_token or session_token not in active_sessions:
        return None
    return "admin"  # 실제로는 세션에서 사용자명을 가져와야 함

@app.get("/login", response_class=HTMLResponse)
async def login_page(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})

@app.post("/login")
async def login(request: Request, username: str = Form(...), password: str = Form(...)):
    if username in USER_CREDENTIALS and USER_CREDENTIALS[username] == password:
        session_token = create_session_token(username)
        active_sessions.add(session_token)
        
        response = RedirectResponse(url="/", status_code=303)
        response.set_cookie(
            key="session_token", 
            value=session_token, 
            max_age=86400,  # 24시간
            httponly=True,
            secure=False  # HTTPS에서는 True로 설정
        )
        return response
    else:
        return templates.TemplateResponse(
            "login.html", 
            {"request": request, "error": "아이디 또는 비밀번호가 잘못되었습니다."}
        )

@app.get("/logout")
async def logout(session_token: str = Cookie(None)):
    if session_token:
        active_sessions.discard(session_token)
    response = RedirectResponse(url="/login", status_code=303)
    response.delete_cookie("session_token")
    return response

@app.get("/", response_class=HTMLResponse)
async def home(request: Request, session_token: str = Cookie(None)):
    user = get_current_user(session_token)
    if not user:
        return RedirectResponse(url="/login", status_code=303)
    return templates.TemplateResponse("index.html", {"request": request, "user": user})

# PWA 매니페스트 엔드포인트
@app.get("/manifest.json")
async def manifest():
    return JSONResponse(content={
        "name": "음식 배달 수수료 계산기",
        "short_name": "수수료계산기",
        "description": "음식 배달 플랫폼별 수수료 비교 계산기",
        "start_url": "/",
        "display": "standalone",
        "background_color": "#667eea",
        "theme_color": "#667eea",
        "orientation": "portrait",
        "icons": [
            {
                "src": "/static/icon-192.svg",
                "sizes": "192x192",
                "type": "image/svg+xml",
                "purpose": "maskable any"
            },
            {
                "src": "/static/icon-512.svg",
                "sizes": "512x512",
                "type": "image/svg+xml",
                "purpose": "maskable any"
            }
        ],
        "categories": ["business", "finance", "utilities"],
        "lang": "ko",
        "scope": "/",
        "prefer_related_applications": False
    })

@app.post("/calculate")
async def calculate(food_price: FoodPrice, session_token: str = Cookie(None)):
    user = get_current_user(session_token)
    if not user:
        raise HTTPException(status_code=401, detail="로그인이 필요합니다")
    total_price = food_price.total_price
    
    # 각 플랫폼별 수수료 계산
    doit_results = calculate_doit_fees(total_price)
    coupang_result = calculate_coupang_baemin_fees(total_price)
    baemin_result = calculate_coupang_baemin_fees(total_price)  # 쿠팡과 동일한 수수료 구조
    
    return {
        "original_price": total_price,
        "doit": doit_results,
        "coupang": coupang_result,
        "baemin": baemin_result
    }

@app.get("/api/docs")
async def api_docs():
    return {
        "title": "음식 배달 수수료 계산기 API",
        "version": "1.0.0",
        "endpoints": {
            "POST /calculate": {
                "description": "음식 총액을 입력받아 각 플랫폼별 수수료를 계산합니다",
                "body": {
                    "total_price": "float - 음식 총액"
                },
                "response": {
                    "original_price": "입력한 음식 총액",
                    "doit": "두잇 플랫폼의 4가지 옵션별 수수료",
                    "coupang": "쿠팡 수수료",
                    "baemin": "배민 수수료"
                }
            }
        }
    }

if __name__ == "__main__":
    port = int(os.getenv("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)