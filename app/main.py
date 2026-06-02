from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes.explain import router as explain_router

app = FastAPI(title='AI Code Explainer API')

app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*'],
)

app.include_router(explain_router, prefix='/api')

@app.get('/')
async def root():
    return {'message': 'AI Code Explainer backend is running.'}
