from app.modules.BaseRepository import BaseRepository
from app.modules.Ingrediente.model import Ingrediente


class IngredienteRepository(BaseRepository):
    def __init__(self,session):
        super().__init__(session,Ingrediente)
