from fastapi import FastAPI
from app.demo_routes import router

app = FastAPI(title='Guinea Address 360', version='0.1.0')
app.include_router(router)

@app.get('/healthz')
def health():
    return {'status': 'ok'}
