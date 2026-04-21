from app.modules.BaseUnitOfWork import BaseUnitOfWork
from app.modules.Producto.repository import ProductoRepository
from app.modules.Categoria.repository import CategoriaRepository


class CategoriaUnitOfWork(BaseUnitOfWork):
    def __enter__(self):
        super().__enter__()
        self.categorias=CategoriaRepository(self.session)
        self.productos=ProductoRepository(self.session)
        return self
  