from app.modules.BaseUnitOfWork import BaseUnitOfWork
from app.modules.Ingrediente.repository import IngredienteRepository
from app.modules.Producto.repository import ProductoRepository


class IngredienteUnitOfWork(BaseUnitOfWork):
    def __enter__(self):
        super().__enter__()
        self.ingredientes=IngredienteRepository(self.session)
        self.productos=ProductoRepository(self.session)
        return self