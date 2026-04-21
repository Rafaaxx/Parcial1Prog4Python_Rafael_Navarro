from fastapi import APIRouter, Depends, Path, Query, status
from typing import Any, Annotated, Dict
from .schema import ProductoCreate, ProductoRead, ProductoUpdate
from .service import ProductoService
from .unitOfWork import ProductoUnitOfWork

router=APIRouter(prefix="/productos",tags=["Productos"])
def get_service():
     uow=ProductoUnitOfWork()
     return ProductoService(uow=uow)

@router.post("/",response_model=ProductoRead,status_code=status.HTTP_201_CREATED)
def crear(data:ProductoCreate,service:ProductoService=Depends(get_service)):
     return service.crear(data)

@router.get("/",response_model=Dict[str, Any],status_code=status.HTTP_200_OK)
def obtener_productos(skip: Annotated[int, Query(ge=0, description="No puede ser negativo")] = 0, limit: Annotated[int, Query(gt=0, le=100, description="Mínimo 1, máximo 100")] = 10, service:ProductoService=Depends(get_service)):
     productos=service.obtener_todos(skip,limit)
     return{
          "total":len(productos),
          "data":productos
     }

@router.get("/{id}",response_model=ProductoRead,status_code=status.HTTP_200_OK)
def obtener_producto_por_id(id: Annotated[int, Path(gt=0, title="ID del producto", description="Debe ser mayor a 0")],service:ProductoService=Depends(get_service)):
     return service.obtener_por_id(id)

@router.put("/{id}",response_model=ProductoRead,status_code=status.HTTP_200_OK)
def actualizar_producto(id: Annotated[int, Path(gt=0, title="ID del producto", description="Debe ser mayor a 0")],data:ProductoUpdate,service:ProductoService=Depends(get_service)):
     return service.actualizar(id,data)

@router.delete("/{id}",response_model=ProductoRead,status_code=status.HTTP_200_OK)
def desactivar_producto(id: Annotated[int, Path(gt=0, title="ID del producto", description="Debe ser mayor a 0")],service:ProductoService=Depends(get_service)):
     return service.borrado_logico(id)