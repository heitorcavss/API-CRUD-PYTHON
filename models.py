from sqlalchemy import Column, Integer, String, ForeignKey
from database import Base
from sqlalchemy.orm import relationship

class Estudante(Base):
    __tablename__ = "estudantes"
    
    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String)
    email = Column(String, unique=True, index=True)
    perfil = relationship("Perfil", back_populates="estudante", uselist=False, cascade="all, delete-orphan") # estudante acessa o perfil, se (estudante) for apagado, cascade tb vai
    matricula = relationship("Matricula", back_populates="estudante", uselist=True, cascade="all, delete-orphan") # estudante acessa a matricula, se (estudante) for apagado, cascade tb vai   
    
class Perfil(Base):
    __tablename__ = "perfis"
    
    id = Column(Integer, primary_key=True, index=True)
    idade = Column(Integer)
    endereco = Column(String)
    estudante_id = Column(Integer, ForeignKey("estudantes.id"), unique=True)
    estudante = relationship("Estudante", back_populates="perfil", uselist=False) # perfil acessa o estudante a qual pertence, e se perfil for apagado, perfil vai tb
    #acho q faz sentido o cascade aq
    
class Matricula(Base):
    __tablename__ = "matriculas"
    
    id = Column(Integer, primary_key=True, index=True)
    data = Column(String)
    id_estudante = Column(Integer, ForeignKey("estudantes.id"))
    id_disciplina = Column(Integer, ForeignKey("disciplinas.id"))
    
    estudante = relationship("Estudante", back_populates="matricula", uselist=False) #matricula acessa o estudante a qual pertence
    disciplina = relationship("Disciplina", back_populates="matricula", uselist=False) #matricula acessa a disciplina a qual pertence, uselist false pq uma matricula refere-se a uma disciplina so

class Disciplina(Base):
    __tablename__ = "disciplinas"
    
    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String)
    descricao = Column(String)
    id_professor = Column(Integer, ForeignKey("professores.id"))
    
    professor = relationship("Professor", back_populates="disciplina", uselist=False) #uselist false pq uma disciplina tem um prof
    matricula = relationship("Matricula", back_populates="disciplina", uselist=True, cascade="all, delete-orphan")
    
class Professor(Base):
    __tablename__ = "professores"
    
    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String)
    disciplina = relationship("Disciplina", back_populates="professor", uselist=True)
    