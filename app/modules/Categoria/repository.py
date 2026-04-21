from app.modules.BaseRepository import BaseRepository
from app.modules.Categoria.model import Categoria
class CategoriaRepository(BaseRepository):
    def __init__(self, session):
        super().__init__(session,Categoria)