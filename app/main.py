from fastapi import FastAPI

app = FastAPI(title='Guinea Address 360', version='0.1.0')

@app.get('/healthz')
def health():
    return {'status': 'ok'}
