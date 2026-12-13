from pydantic import BaseModel

class Config(BaseModel):
    key: str

class Static(BaseModel):
    url: str