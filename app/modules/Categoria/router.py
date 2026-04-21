from fastapi import APIRouter, Depends, Path, Query, status
from typing import List, Annotated
from .schema import CategoriaCreate, CategoriaRead, CategoriaUpdate
from .service import CategoriaService
from .unitOfWork import CategoriaUnitOfWork


router=APIRouter(prefix="/categorias",tags=["Categorias"])

def get_service():
        uow=CategoriaUnitOfWork()
        return CategoriaService(uow=uow)

@router.post("/",response_model=CategoriaRead,status_code=status.HTTP_201_CREATED)
def crear(data:CategoriaCreate,service:CategoriaService=Depends(get_service)):
        return service.crear(data)

@router.get("/",response_model=List[CategoriaRead],status_code=status.HTTP_200_OK)
def obtener_categorias(skip: Annotated[int, Query(ge=0, description="No puede ser negativo")] = 0, limit: Annotated[int, Query(gt=0, le=100, description="Mínimo 1, máximo 100")] = 10, service:CategoriaService=Depends(get_service)):
        return service.obtener_todos(skip,limit)

@router.get("/{id}",response_model=CategoriaRead,status_code=status.HTTP_200_OK)
def obtener_categoria(id: Annotated[int, Path(gt=0, title="ID de la categoría", description="Debe ser mayor a 0")],service:CategoriaService=Depends(get_service)):
        return service.obtener_por_id(id)

@router.put("/{id}",response_model=CategoriaRead,status_code=status.HTTP_200_OK)
def actualizar_categoria(id: Annotated[int, Path(gt=0, title="ID de la categoría", description="Debe ser mayor a 0")],data:CategoriaUpdate,service:CategoriaService=Depends(get_service)):
        return service.actualizar(id,data)

@router.delete("/{id}",response_model=CategoriaRead,status_code=status.HTTP_200_OK)  
def desactivar_categoria(id: Annotated[int, Path(gt=0, title="ID de la categoría", description="Debe ser mayor a 0")],service:CategoriaService=Depends(get_service)):
        return service.borrado_logico(id)