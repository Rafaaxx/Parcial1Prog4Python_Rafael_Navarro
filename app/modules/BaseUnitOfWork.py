from sqlmodel import Session
from app.core.database import engine
class BaseUnitOfWork:
    def __init__(self):
        self.engine=engine
        self.session=None
    def __enter__(self):
        self.session=Session(self.engine)
        return self
    def __exit__(self,exc_type, exc_val, exc_tb):
        if self.session:
            if exc_type:
                self.session.rollback()
            else:
                self.session.commit()
            self.session.close()