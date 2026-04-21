from app.modules.BaseUnitOfWork import BaseUnitOfWork
from app.modules.Producto.repository import ProductoRepository
from app.modules.Categoria.repository import CategoriaRepository
from app.modules.Ingrediente.repository import IngredienteRepository
class ProductoUnitOfWork(BaseUnitOfWork):
    def __enter__(self):
        super().__enter__()
        self.productos=ProductoRepository(self.session)
        self.categorias=CategoriaRepository(self.session)
        self.ingredientes=IngredienteRepository(self.session)
        return self