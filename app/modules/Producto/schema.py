from app.modules.Producto.model import ProductoBase
from pydantic import BaseModel, Field
from typing import Optional, List

from app.modules.Ingrediente.schema import IngredienteRead
from .model import ProductoBase
from app.modules.Categoria.schema import CategoriaRead

class ProductoCreate(ProductoBase):
    imagenes_url:List[str]=[]
    #para crear o actualizar un producto, se reciben listas de ids de categorias e ingredientes para establecer las relaciones correspondientes
    categorias_ids: List[int] = []
    ingredientes_ids:List[int]=[]

class ProductoRead(ProductoBase):
    id:int
    imagenes_url:List[str]=[]
    categorias:List[CategoriaRead]=[]
    ingredientes:List[IngredienteRead]=[]
    activo: bool = Field(default=True, nullable=False)
    model_config = {
        "from_attributes": True  
    } #permite crear instancias de ProductoRead a partir de objetos Producto, mapeando automáticamente los campos correspondientes

class ProductoUpdate(BaseModel):
    nombre:Optional[str]=Field(None,min_length=1, max_length=150)
    descripcion:Optional[str]=None
    precio_base:Optional[float]=Field(default=None, ge=0)
    stock_cantidad:Optional[int]=Field(default=None, ge=0)
    imagenes_url:Optional[List[str]]=None
    categorias_ids: Optional[List[int]] = None
    ingredientes_ids: Optional[List[int]] = None
    disponible: Optional[bool]=None