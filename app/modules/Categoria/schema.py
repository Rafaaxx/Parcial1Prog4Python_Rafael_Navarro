from pydantic import BaseModel, Field
from typing import Optional
from .model import CategoriaBase
class CategoriaCreate(CategoriaBase):
    pass

class CategoriaSimple(BaseModel):
    id:int
    nombre:str
    model_config={
        "from_attributes": True
    }

class CategoriaRead(CategoriaBase):
    id:int
    activo: bool
    hijos:list[CategoriaSimple]=[]
    model_config={
        "from_attributes": True
    } #permite crear instancias de CategoriaRead a partir de objetos Categoria, mapeando automáticamente los campos correspondientes

class CategoriaUpdate(CategoriaBase):
    nombre:Optional[str]=Field(None,min_length=1,max_length=100)
    descripcion:Optional[str]=None
    parent_id: Optional[int] = Field(None, foreign_key="categoria.id")
    imagen_url:Optional[str]=None