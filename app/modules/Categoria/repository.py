from sqlmodel import select
from typing import List

from app.modules.BaseRepository import BaseRepository
from app.modules.Categoria.model import Categoria
class CategoriaRepository(BaseRepository):
    def __init__(self, session):
        super().__init__(session,Categoria)
    def get_lista_categorias(self,ids:List[int])->List[Categoria]:
        statement=select(Categoria).where(Categoria.id.in_(ids),Categoria.activo == True)
        categorias_db=self.session.exec(statement).all()
        return categorias_db