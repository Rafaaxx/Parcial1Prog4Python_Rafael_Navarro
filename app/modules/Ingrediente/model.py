from datetime import datetime
from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, List, TYPE_CHECKING

from app.modules.Producto.model import Producto_Ingrediente

if TYPE_CHECKING:
    from app.modules.Producto.model import Producto

class IngredienteBase(SQLModel):
    nombre:str=Field(max_length=100,unique=True,nullable=False)
    descripcion:str
    es_alergeno:bool=Field(nullable=False,default=False)

class Ingrediente(IngredienteBase,table=True):
    id:Optional[int]=Field(default=None,primary_key=True)
    #relacion con producto
    productos:List["Producto"]=Relationship(back_populates="ingredientes", link_model=Producto_Ingrediente)
    created_at: datetime = Field(default_factory=datetime.now, nullable=False)
    updated_at: datetime = Field(default_factory=datetime.now, nullable=False)
    activo: bool = Field(default=True, nullable=False)