from typing import List, Optional
from fastapi import HTTPException, status
from app.modules.Ingrediente.model import Ingrediente
from app.modules.Ingrediente.schema import IngredienteCreate, IngredienteRead, IngredienteUpdate
from app.modules.Ingrediente.unitOfWork import IngredienteUnitOfWork


class IngredienteService:
    def __init__(self,uow:IngredienteUnitOfWork):
        self.uow=uow
    
    def crear(self,data:IngredienteCreate)->Ingrediente:
        with self.uow as uow:
            ingrediente=Ingrediente(**data.model_dump())
            nuevoIngrediente=uow.ingredientes.crear(ingrediente)
            return IngredienteRead.model_validate(nuevoIngrediente)
    
    def obtener_todos(self,skip:int,limit:int)->List[Ingrediente]:
        with self.uow as uow:
            ingredientes=uow.ingredientes.obtener_todos(skip,limit)
            return [IngredienteRead.model_validate(i) for i in ingredientes]
    
    def obtener_por_id(self,id:int)->Optional[Ingrediente]:
        with self.uow as uow:
            ingrediente=uow.ingredientes.obtener_por_id(id)
            if not ingrediente:
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"El ingrediente con el id {id} no fue encontrado.")
            return IngredienteRead.model_validate(ingrediente)
    
    def actualizar(self,id:int,data:IngredienteUpdate)->Optional[Ingrediente]:
        with self.uow as uow:
            datos_nuevos=data.model_dump(exclude_unset=True)
            ingrediente=uow.ingredientes.obtener_por_id(id)
            if not ingrediente:
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"El ingrediente con el id {id} no fue encontrado.")
            for clave, valor in datos_nuevos.items():
                setattr(ingrediente, clave, valor)
            uow.ingredientes.crear(ingrediente)
            return IngredienteRead.model_validate(ingrediente)
    
    def borrado_logico(self,id:int)->Optional[Ingrediente]:
        with self.uow as uow:
            ingrediente=uow.ingredientes.borrado_logico(id)
            if not ingrediente:
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"El ingrediente con el id {id} no fue encontrado.")
            return IngredienteRead.model_validate(ingrediente)