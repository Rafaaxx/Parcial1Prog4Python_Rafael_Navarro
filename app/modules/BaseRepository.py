from typing import Generic, Type, TypeVar, Optional, Sequence
from sqlmodel import Session, select
T=TypeVar("T")

class BaseRepository(Generic[T]):
    def __init__(self, session:Session,model:Type[T]):
        self.session= session
        self.model=model
    def crear(self,instance:T)->T:    
        self.session.add(instance)
        self.session.flush()   
        self.session.refresh(instance)
        return instance
    def obtener_todos(self,skip:int=0,limit:int=10)->Sequence[T]:
        resultado=select(self.model).offset(skip).limit(limit)
        return self.session.exec(resultado).all()
    def obtener_por_id(self,id:int)->Optional[T]:
        return self.session.get(self.model,id)
    def borrado_logico(self,id:int)->Optional[T]:
        resultado=self.obtener_por_id(id)
        if resultado:
            resultado.activo=False
            self.session.add(resultado)
            self.session.flush()   
            self.session.refresh(resultado)
        return resultado
        