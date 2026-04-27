from typing import List

from sqlmodel import select

from app.modules.BaseRepository import BaseRepository
from app.modules.Ingrediente.model import Ingrediente


class IngredienteRepository(BaseRepository):
    def __init__(self,session):
        super().__init__(session,Ingrediente)
    def get_lista_ingredientes(self,ids:List[int])->List[Ingrediente]:
        statement=select(Ingrediente).where(Ingrediente.id.in_(ids),Ingrediente.activo == True)
        ingredientes_db=self.session.exec(statement).all()
        return ingredientes_db