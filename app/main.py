from fastapi import FastAPI
from sqlmodel import SQLModel
from app.core.database import engine
from fastapi.middleware.cors import CORSMiddleware
from app.modules.Producto.model import Producto, Producto_Categoria, Producto_Ingrediente
from app.modules.Categoria.model import Categoria
from app.modules.Ingrediente.model import Ingrediente
from app.modules.Producto.router import router as producto_router
from app.modules.Categoria.router import router as categoria_router
from app.modules.Ingrediente.router import router as ingrediente_router

def create_app()->FastAPI:
    app=FastAPI()
    app.add_middleware(
        CORSMiddleware,
        allow_origins=['http://localhost:5173'],
        allow_methods=['*'],
        allow_headers=['*'], 
    )
    app.title="Parcial 1 Prog4 Rafael Navarro"
    app.description = "Backend del parcial 1 prof. Espejo"
    app.version = "1.0.0"
    app.include_router(producto_router)
    app.include_router(categoria_router)
    app.include_router(ingrediente_router)
    @app.on_event("startup")
    def al_empezar():
        SQLModel.metadata.create_all(engine)
    return app

app=create_app()