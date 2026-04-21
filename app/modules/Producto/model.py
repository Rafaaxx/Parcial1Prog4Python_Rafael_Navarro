from datetime import datetime
from sqlmodel import  SQLModel, Field, Column, JSON,Relationship
from typing import Optional, List, TYPE_CHECKING
if TYPE_CHECKING:
    from app.modules.Categoria.model import Categoria
    from app.modules.Ingrediente.model import Ingrediente
class ProductoBase(SQLModel):
    nombre:str=Field(min_length=1,max_length=150, nullable=False)
    descripcion:str
    precio_base:float=Field(nullable=False,ge=0)
    stock_cantidad:int=Field(nullable=False,ge=0,default=0)
    disponible:bool=Field(default=True, nullable=False)

#tabla intermedia para relacion muchos a muchos entre producto y categoria
class Producto_Categoria(SQLModel,table=True):
    producto_id:Optional[int]=Field(default=None,foreign_key="producto.id",primary_key=True)
    categoria_id:Optional[int]=Field(default=None,foreign_key="categoria.id",primary_key=True)
    es_principal:bool=Field(default=False, nullable=False)
    created_at:datetime = Field(default_factory=datetime.now, nullable=False)

#tabla intermedia para relacion muchos a muchos entre producto e ingrediente
class Producto_Ingrediente(SQLModel,table=True):
    producto_id:Optional[int]=Field(default=None,foreign_key="producto.id",primary_key=True)
    ingrediente_id:Optional[int]=Field(default=None,foreign_key="ingrediente.id",primary_key=True)
    es_removible:bool=Field(default=False, nullable=False)
    created_at:datetime = Field(default_factory=datetime.now, nullable=False)

class Producto(ProductoBase,table=True):
    id:Optional[int]=Field(default=None,primary_key=True)
    imagenes_url:List[str]=Field(default=None,sa_column=Column(JSON))
    #relacion con categoria e ingrediente
    ingredientes:List["Ingrediente"]=Relationship(back_populates="productos",link_model=Producto_Ingrediente)
    categorias:List["Categoria"]=Relationship(back_populates="productos",link_model=Producto_Categoria)
   
    activo: bool = Field(default=True, nullable=False)
    
    created_at: datetime = Field(default_factory=datetime.now, nullable=False)
    updated_at: datetime = Field(default_factory=datetime.now, nullable=False)
    deleted_at: Optional[datetime] = Field(default=None, nullable=True)

