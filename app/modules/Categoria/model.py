from sqlmodel import SQLModel
from datetime import datetime

from sqlmodel import SQLModel, Field, Relationship
from typing import Optional,List, TYPE_CHECKING
from app.modules.Producto.model import Producto_Categoria
if TYPE_CHECKING:
    from app.modules.Producto.model import Producto
class CategoriaBase(SQLModel):
    nombre:str=Field(min_length=1,max_length=100,nullable=False, unique=True)
    descripcion:str
    parent_id:Optional[int]=None
    imagen_url:str

class Categoria(CategoriaBase,table=True):
    id:Optional[int]=Field(default=None,primary_key=True)
    parent_id: Optional[int] = Field(default=None, foreign_key="categoria.id")
    #relacion con producto
    productos:List["Producto"]=Relationship(back_populates="categorias",link_model=Producto_Categoria)
    #relacion con subcategorias
    hijos: List["Categoria"] = Relationship(
        sa_relationship_kwargs={
            "primaryjoin": "Categoria.id==Categoria.parent_id",
            "lazy": "selectin"
        }
        )
    activo: bool = Field(default=True, nullable=False)
    created_at: datetime = Field(default_factory=datetime.now, nullable=False)
    updated_at: datetime = Field(default_factory=datetime.now, nullable=False)
    deleted_at: Optional[datetime] = Field(default=None, nullable=True)
