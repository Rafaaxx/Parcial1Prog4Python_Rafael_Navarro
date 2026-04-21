from typing import Optional

from sqlmodel import Field

from app.modules.Ingrediente.model import IngredienteBase


class IngredienteCreate(IngredienteBase):
    pass

class IngredienteRead(IngredienteBase):
    id:int
    activo: bool = Field(default=True, nullable=False)
    model_config = {
        "from_attributes": True
    }
class IngredienteUpdate(IngredienteBase):
    nombre: Optional[str] = Field(None, max_length=100)
    descripcion: Optional[str] = None
    es_alergeno: Optional[bool] = None