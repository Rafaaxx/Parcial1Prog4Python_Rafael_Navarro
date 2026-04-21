from typing import List, Optional

from app.modules.Categoria.model import Categoria
from app.modules.Ingrediente.model import Ingrediente
from app.modules.Producto.unitOfWork import ProductoUnitOfWork

from .schema import ProductoCreate, ProductoRead, ProductoUpdate
from sqlmodel import Session, select
from .model import Producto
from fastapi import HTTPException, status

class ProductoService:
    def __init__(self,uow:ProductoUnitOfWork):
        self.uow=uow
    def crear(self,data:ProductoCreate)->Producto:
        with self.uow as uow:
            datos=data.model_dump(exclude={"categorias_ids", "ingredientes_ids"})
            producto=Producto(**datos)
            #si se incluyen categorias en la creacion, se validan que existan y se establecen las relaciones correspondientes
            if data.categorias_ids:
             statement=select(Categoria).where(Categoria.id.in_(data.categorias_ids),Categoria.activo == True)
             categorias_db=uow.session.exec(statement).all()
             producto.categorias=categorias_db
             ids_encontrados = [cat.id for cat in categorias_db]
             ids_faltantes = [id for id in data.categorias_ids if id not in ids_encontrados] 
             if ids_faltantes:
               raise HTTPException(
                 status_code=status.HTTP_404_NOT_FOUND,
                 detail=f"Las categorías con los siguientes IDs no existen: {ids_faltantes}"
           )
            #si se incluyen ingredientes en la creacion, se validan que existan y se establecen las relaciones correspondientes
            if data.ingredientes_ids:
                statement=select(Ingrediente).where(Ingrediente.id.in_(data.ingredientes_ids),Ingrediente.activo == True)
                ingredientes_db=uow.session.exec(statement).all()
                producto.ingredientes=ingredientes_db
                ids_encontrados = [ing.id for ing in ingredientes_db]
                ids_faltantes = [id for id in data.ingredientes_ids if id not in ids_encontrados] 
                if ids_faltantes:
                  raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail=f"Los ingredientes con los siguientes IDs no existen: {ids_faltantes}"
                )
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
                statement = select(Categoria).where(Categoria.id.in_(data.categorias_ids), Categoria.activo == True)
                categorias_db = uow.session.exec(statement).all()
                if len(categorias_db) != len(data.categorias_ids):
                    encontrados = [cat.id for cat in categorias_db]
                    faltantes = [idx for idx in data.categorias_ids if idx not in encontrados]
                    raise HTTPException(status_code=404, detail=f"Categorías no encontradas: {faltantes}")
            
                producto_db.categorias = categorias_db
            
            #si se incluyen ingredientes en la actualizacion, se validan que existan y se actualizan las relaciones correspondientes
            if data.ingredientes_ids is not None:
                statement = select(Ingrediente).where(Ingrediente.id.in_(data.ingredientes_ids), Ingrediente.activo == True)
                ingredientes_db = uow.session.exec(statement).all()
                if len(ingredientes_db) != len(data.ingredientes_ids):
                    encontrados = [ing.id for ing in ingredientes_db]
                    faltantes = [idx for idx in data.ingredientes_ids if idx not in encontrados]
                    raise HTTPException(status_code=404, detail=f"Ingredientes no encontrados: {faltantes}")
                
                producto_db.ingredientes = ingredientes_db
            uow.productos.crear(producto_db)
            return ProductoRead.model_validate(producto_db)
    
    def borrado_logico(self,id:int)->Optional[Producto]:
        with self.uow as uow:
            productoborrar=uow.productos.borrado_logico(id)
            if not productoborrar:
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"El producto con id {id} no fue encontrado")
            return ProductoRead.model_validate(productoborrar)