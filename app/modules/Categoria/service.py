from typing import List, Optional

from fastapi import HTTPException, status
from sqlmodel import select

from app.modules.Categoria.model import Categoria
from app.modules.Categoria.schema import CategoriaCreate, CategoriaRead, CategoriaUpdate
from app.modules.Categoria.unitOfWork import CategoriaUnitOfWork



class CategoriaService:
    def __init__(self,uow:CategoriaUnitOfWork):
        self.uow=uow

    def crear(self,data:CategoriaCreate)->Categoria:
        with self.uow as uow:
            categoria=Categoria(**data.model_dump())
            if categoria.parent_id is not None:
                catpadre=uow.categorias.obtener_por_id(categoria.parent_id)
                if not catpadre:
                    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"La categoría padre con id {categoria.parent_id} no fue encontrada")
            nuevaCategoria=uow.categorias.crear(categoria)
            return CategoriaRead.model_validate(nuevaCategoria)
        
    def obtener_todos(self,skip:int,limit:int)->List[Categoria]:
        with self.uow as uow:
            resultado=uow.categorias.obtener_todos(skip,limit)
            return [CategoriaRead.model_validate(c) for c in resultado]
        
    def obtener_por_id(self,id:int)->Optional[Categoria]:
        with self.uow as uow:
            resultado=uow.categorias.obtener_por_id(id)
            if not resultado:
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"La categoría con id {id} no fue encontrada")
            return CategoriaRead.model_validate(resultado)
    
    def actualizar(self,id:int,data:CategoriaUpdate)->Optional[Categoria]:
        with self.uow as uow:
            #validacion de categoria padre: no puede ser la misma categoria ni una categoria que no exista
            if data.parent_id is not None:
                if data.parent_id==id:
                    raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=f"La categoria padre no puede tener el mismo id que la actual") 
                catpadre=uow.categorias.obtener_por_id(data.parent_id)
                if not catpadre:
                    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"La categoría padre con id {data.parent_id} no fue encontrada")
            datos_nuevos=data.model_dump(exclude_unset=True)
            resultado=uow.categorias.obtener_por_id(id)
            if not resultado:
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"La categoría con id {id} no fue encontrada")
            for clave, valor in datos_nuevos.items():
                setattr(resultado, clave, valor)
            uow.categorias.crear(resultado)
            return CategoriaRead.model_validate(resultado)
    
    def borrado_logico(self,id:int)->Optional[Categoria]:
        with self.uow as uow:
         resultado=uow.categorias.borrado_logico(id)
         if not resultado:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"La categoría con id {id} no fue encontrada") 
         return CategoriaRead.model_validate(resultado)