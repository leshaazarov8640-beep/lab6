from fastapi import FastAPI
from fastapi.responses import JSONResponse
from datetime import datetime

app = FastAPI(
    title="Лабораторная работа №6 API",
    description="Задание 7: FastAPI endpoint возвращает JSON",
    version="1.0.0"
)

@app.get("/")
async def root():
    """Корневой endpoint с информацией о API"""
    return {
        "message": "Добро пожаловать в FastAPI!",
        "assignment": "Лабораторная работа №6, Задание 7",
        "description": "FastAPI endpoint возвращает JSON",
        "timestamp": datetime.now().isoformat(),
        "endpoints": {
            "/": "Эта страница",
            "/api/json-example": "Пример JSON ответа",
            "/api/users": "Список пользователей в JSON",
            "/docs": "Документация Swagger"
        }
    }

@app.get("/api/json-example")
async def json_example():
    """
    Пример endpoint, который возвращает JSON
    (Задание 7: FastAPI endpoint возвращает JSON)
    """
    data = {
        "status": "success",
        "message": "Это пример JSON ответа из FastAPI",
        "data": {
            "items": [
                {"id": 1, "name": "Первый элемент", "value": 100},
                {"id": 2, "name": "Второй элемент", "value": 200},
                {"id": 3, "name": "Третий элемент", "value": 300}
            ],
            "count": 3,
            "author": "Студент",
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
    }
    return JSONResponse(content=data, status_code=200)

@app.get("/api/users")
async def get_users():
    """Возвращает список пользователей в формате JSON"""
    users = [
        {
            "id": 1,
            "name": "Иван Иванов",
            "email": "ivan@example.com",
            "role": "admin",
            "created_at": "2024-01-15"
        },
        {
            "id": 2,
            "name": "Мария Петрова",
            "email": "maria@example.com",
            "role": "user",
            "created_at": "2024-02-20"
        },
        {
            "id": 3,
            "name": "Алексей Сидоров",
            "email": "alex@example.com",
            "role": "moderator",
            "created_at": "2024-03-10"
        },
        {
            "id": 4,
            "name": "Елена Кузнецова",
            "email": "elena@example.com",
            "role": "user",
            "created_at": "2024-04-05"
        }
    ]
    
    return {
        "status": "success",
        "count": len(users),
        "users": users,
        "timestamp": datetime.now().isoformat()
    }

@app.get("/api/products")
async def get_products():
    """Возвращает список продуктов в формате JSON"""
    products = [
        {"id": 1, "name": "Ноутбук", "price": 50000, "category": "Электроника", "in_stock": True},
        {"id": 2, "name": "Мышь", "price": 1500, "category": "Электроника", "in_stock": True},
        {"id": 3, "name": "Клавиатура", "price": 3000, "category": "Электроника", "in_stock": False},
        {"id": 4, "name": "Монитор", "price": 25000, "category": "Электроника", "in_stock": True},
        {"id": 5, "name": "Наушники", "price": 5000, "category": "Аудио", "in_stock": True}
    ]
    
    return JSONResponse(content={
        "products": products,
        "total": len(products),
        "in_stock": sum(1 for p in products if p["in_stock"]),
        "total_price": sum(p["price"] for p in products)
    })

@app.get("/api/system-info")
async def system_info():
    """Возвращает системную информацию в формате JSON"""
    import platform
    import sys
    
    return {
        "system": {
            "platform": platform.system(),
            "platform_version": platform.version(),
            "python_version": platform.python_version(),
            "processor": platform.processor()
        },
        "api_info": {
            "framework": "FastAPI",
            "version": "0.104.1",
            "description": "Задание 7 лабораторной работы №6"
        },
        "statistics": {
            "endpoints_count": 5,
            "json_endpoints": ["/api/json-example", "/api/users", "/api/products", "/api/system-info"]
        }
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)
