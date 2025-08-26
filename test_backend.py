from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import uvicorn

app = FastAPI(title="Muhaseben Test API", version="1.0.0")

# CORS ayarları
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Test kullanıcıları
USERS = {
    "admin": {
        "username": "admin",
        "password": "Admin123!",
        "role": "admin",
        "full_name": "Sistem Yöneticisi"
    },
    "testuser": {
        "username": "testuser", 
        "password": "Test123!",
        "role": "user",
        "full_name": "Test Kullanıcı"
    }
}

class LoginRequest(BaseModel):
    username: str
    password: str

class LoginResponse(BaseModel):
    access_token: str
    user: dict
    message: str

@app.get("/")
def read_root():
    return {"message": "Muhaseben Test API çalışıyor!", "version": "1.0.0"}

@app.post("/api/auth/login", response_model=LoginResponse)
def login(request: LoginRequest):
    user = USERS.get(request.username)
    
    if not user:
        raise HTTPException(status_code=401, detail="Kullanıcı bulunamadı")
    
    if user["password"] != request.password:
        raise HTTPException(status_code=401, detail="Şifre yanlış")
    
    # Basit token (gerçek uygulamada JWT kullanılır)
    token = f"test_token_{user['username']}_{user['role']}"
    
    return LoginResponse(
        access_token=token,
        user={
            "username": user["username"],
            "role": user["role"],
            "full_name": user["full_name"]
        },
        message="Giriş başarılı"
    )

@app.get("/api/auth/me")
def get_current_user(token: str):
    # Basit token kontrolü
    if not token.startswith("test_token_"):
        raise HTTPException(status_code=401, detail="Geçersiz token")
    
    username = token.split("_")[2]
    user = USERS.get(username)
    
    if not user:
        raise HTTPException(status_code=401, detail="Kullanıcı bulunamadı")
    
    return {
        "username": user["username"],
        "role": user["role"],
        "full_name": user["full_name"]
    }

if __name__ == "__main__":
    print("🚀 Muhaseben Test Backend başlatılıyor...")
    print("📱 Frontend: http://localhost:8001")
    print("🔧 Backend: http://localhost:8000")
    print("📚 API Docs: http://localhost:8000/docs")
    uvicorn.run(app, host="0.0.0.0", port=8000)





















