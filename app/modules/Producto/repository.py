from sqlmodel import select
from sqlalchemy.orm import selectinload
from app.modules.BaseRepository import BaseRepository
from app.modules.Producto.model import Producto


class ProductoRepository(BaseRepository):
    def __init__(self, session):
        super().__init__(session, Producto)
    
    def obtener_todos(self,skip:int,limit:int):
        statement=select(Producto).options(
            #carga ansiosa de categorias e ingredientes para evitar consultas adicionales al acceder a estas relaciones
            selectinload(Producto.categorias), 
            selectinload(Producto.ingredientes)
        ).offset(skip).limit(limit)
        return self.session.exec(statement).all()
    
    def obtener_por_id(self,id:int):
        statement=select(Producto).options(
            #carga ansiosa de categorias e ingredientes para evitar consultas adicionales al acceder a estas relaciones
            selectinload(Producto.categorias),
            selectinload(Producto.ingredientes)
        ).where(Producto.id==id)
        return self.session.exec(statement).first()