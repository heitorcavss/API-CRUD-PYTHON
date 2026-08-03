from pydantic import BaseModel
from typing import Optional, List

    
class Perfil(BaseModel):
    id: int
    idade: int
    endereco: str
    
    class Config:
        from_attributes = True
        
class PerfilCreate(BaseModel):
    idade: int
    endereco: str

class Estudante(BaseModel):
    id: int
    nome: str
    perfil: Optional[Perfil] = None
    
    class Config:
        from_attributes = True
        
class Professor(BaseModel):
    id: int
    nome: str
    
    class Config:
        from_attributes = True
        
class ProfessorCreate(BaseModel):
    nome: str
        
class EstudanteCreate(BaseModel):
    nome: str
    email: str
    perfil: PerfilCreate

class Disciplina(BaseModel):
    id: int
    nome: str
    descricao: str
    professor: Optional[Professor] = None
    
    class Config:
        from_attributes = True
        
class DisciplinaCreate(BaseModel):
    nome: str
    descricao: str
    
    id_professor: int

class Matricula(BaseModel):
    id: int
    data: str
    estudante: Optional[Estudante] = None
    disciplina: Optional[Disciplina] = None
    
    class Config:
        from_attributes = True # para pegar att. do bd
        
class MatriculaCreate(BaseModel):
    data: str
    id_estudante: int
    id_disciplina: int
    
    
    
    