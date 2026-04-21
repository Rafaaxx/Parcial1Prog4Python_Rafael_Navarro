from typing import List, Annotated   

from app.modules.Ingrediente.schema import IngredienteCreate, IngredienteRead, IngredienteUpdate
from app.modules.Ingrediente.unitOfWork import IngredienteUnitOfWork
from app.modules.Ingrediente.service import IngredienteService 
from fastapi import APIRouter, Depends, Path, Query


router = APIRouter(prefix="/ingrediente", tags=["Ingrediente"])
def get_service():
    uow=IngredienteUnitOfWork()
    return IngredienteService(uow=uow)

@router.post("/", response_model=IngredienteRead)
def crear_ingrediente(data:IngredienteCreate, service:IngredienteService=Depends(get_service)):
    return service.crear(data)

@router.get("/", response_model=List[IngredienteRead])
def obtener_ingredientes(skip:Annotated[int, Query(ge=0, description="No puede ser negativo")] = 0, limit:Annotated[int, Query(gt=0, le=100, description="Mínimo 1, máximo 100")] = 100, service:IngredienteService=Depends(get_service)):
    return service.obtener_todos(skip,limit)    

@router.get("/{id}", response_model=IngredienteRead)
def obtener_ingrediente_por_id(id: Annotated[int, Path(gt=0, title="ID del ingrediente", description="Debe ser mayor a 0")], service:IngredienteService=Depends(get_service)):
    return service.obtener_por_id(id)

@router.put("/{id}", response_model=IngredienteRead)
def actualizar_ingrediente(id: Annotated[int, Path(gt=0, title="ID del ingrediente", description="Debe ser mayor a 0")], data:IngredienteUpdate, service:IngredienteService=Depends(get_service)):
    return service.actualizar(id,data)

@router.delete("/{id}", response_model=IngredienteRead)
def eliminar_ingrediente(id: Annotated[int, Path(gt=0, title="ID del ingrediente", description="Debe ser mayor a 0")], service:IngredienteService=Depends(get_service)):
    return service.borrado_logico(id)