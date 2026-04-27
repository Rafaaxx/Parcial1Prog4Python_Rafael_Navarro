from typing import List, Optional

from app.modules.Categoria.model import Categoria
from app.modules.Ingrediente.model import Ingrediente
from app.modules.Producto.unitOfWork import ProductoUnitOfWork

from .schema import ProductoCreate, ProductoRead, ProductoUpdate
from sqlmodel import Session, select
from .model import Producto
from fastapi import HTTPException, status
from app.modules.Categoria.repository import CategoriaRepository
from app.modules.Ingrediente.repository import IngredienteRepository
class ProductoService:
    def __init__(self,uow:ProductoUnitOfWork):
        self.uow=uow
    def get_categorias_or_404(self, uow:ProductoUnitOfWork, ids: List[int]) -> List[Categoria]:
        categorias_db=uow.categorias.get_lista_categorias(ids)
        if len(categorias_db) != len(ids):
            encontrados = [cat.id for cat in categorias_db]
            faltantes = [idx for idx in ids if idx not in encontrados]
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Categorías no encontradas: {faltantes}")
        return categorias_db
    def get_ingredientes_or_404(self, uow:ProductoUnitOfWork, ids: List[int]) -> List[Ingrediente]:
        ingredientes_db=uow.ingredientes.get_lista_ingredientes(ids)
        if len(ingredientes_db) != len(ids):
            encontrados = [ing.id for ing in ingredientes_db]
            faltantes = [idx for idx in ids if idx not in encontrados]
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Ingredientes no encontrados: {faltantes}")
        return ingredientes_db
    def crear(self,data:ProductoCreate)->Producto:
        with self.uow as uow:
            datos=data.model_dump(exclude={"categorias_ids", "ingredientes_ids"})
            producto=Producto(**datos)
            #si se incluyen categorias en la creacion, se validan que existan y se establecen las relaciones correspondientes
            if data.categorias_ids:
             producto.categorias=self.get_categorias_or_404(uow, data.categorias_ids)
            #si se incluyen ingredientes en la creacion, se validan que existan y se establecen las relaciones correspondientes
            if data.ingredientes_ids:
             producto.ingredientes=self.get_ingredientes_or_404(uow, data.ingredientes_ids)
            nuevoProducto=uow.productos.crear(producto)
            return ProductoRead.model_validate(nuevoProducto)
   
    def obtener_todos(self,skip:int,limit:int)->List[Producto]:
        with self.uow as uow:
            productos=uow.productos.obtener_todos(skip,limit)
            return [ProductoRead.model_validate(p) for p in productos]
    
    def obtener_por_id(self,id:int)->Optional[Producto]:
        with self.uow as uow:
            productobuscar=uow.productos.obtener_por_id(id)
            if not productobuscar:
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"El producto con id {id} no fue encontrado")
            return ProductoRead.model_validate(productobuscar)
        

    def actualizar(self,id:int,data:ProductoUpdate)->Optional[Producto]:
        with self.uow as uow:
            datos_nuevos=data.model_dump(exclude_unset=True, exclude={"categorias_ids","ingredientes_ids"})
            producto_db = uow.productos.obtener_por_id(id)
            if not producto_db:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND, 
                    detail=f"El producto con id {id} no fue encontrado"
                )
            for clave, valor in datos_nuevos.items():
              setattr(producto_db, clave, valor)
            
            #si se incluyen categorias en la actualizacion, se validan que existan y se actualizan las relaciones correspondientes
            if data.categorias_ids is not None:
                categorias_db=self.get_categorias_or_404(uow, data.categorias_ids)
                producto_db.categorias = categorias_db
            
            #si se incluyen ingredientes en la actualizacion, se validan que existan y se actualizan las relaciones correspondientes
            if data.ingredientes_ids is not None:
                ingredientes_db=self.get_ingredientes_or_404(uow, data.ingredientes_ids)
                producto_db.ingredientes = ingredientes_db
            uow.productos.crear(producto_db)
            return ProductoRead.model_validate(producto_db)
    
    def borrado_logico(self,id:int)->Optional[Producto]:
        with self.uow as uow:
            productoborrar=uow.productos.borrado_logico(id)
            if not productoborrar:
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"El producto con id {id} no fue encontrado")
            return ProductoRead.model_validate(productoborrar)