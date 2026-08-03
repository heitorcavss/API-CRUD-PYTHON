from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from database import SessionLocal, engine
import models, schemas
from sqlalchemy.orm import joinedload

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

#gets e posts.
#

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        

@app.post("/estudantes/", response_model=schemas.Estudante)
def create_estudante(estudante: schemas.EstudanteCreate, db: Session = Depends(get_db)):
    estudante_model = models.Estudante(nome=estudante.nome, email=estudante.email)
    perfil_model = models.Perfil(idade=estudante.perfil.idade, endereco=estudante.perfil.endereco)
    estudante_model.perfil = perfil_model
    db.add(estudante_model)
    db.commit()
    db.refresh(estudante_model)
    return estudante_model

@app.get("/estudantes/", response_model=List[schemas.Estudante])
def read_estudantes(db: Session = Depends(get_db)):
    estudantes = db.query(models.Estudante).options(joinedload(models.Estudante.perfil)).all() #para carregar perfil junto.
    return estudantes
   

@app.post("/professores/", response_model=schemas.Professor)
def create_professor(professor: schemas.ProfessorCreate, db: Session = Depends(get_db)):
    professor_model = models.Professor(nome=professor.nome)
    db.add(professor_model)
    db.commit()
    db.refresh(professor_model)
    return professor_model

@app.delete("/estudantes/{estudante_id}")
def delete_estudante(estudante_id: int, db: Session = Depends(get_db)):
    estudante = db.query(models.Estudante).filter(models.Estudante.id == estudante_id).first()
    if not estudante:
        raise HTTPException(status_code=404, detail="Estudante not found")
    db.delete(estudante)
    db.commit()
    return {"detail": "Estudante deletado com sucesso"}

@app.put("/estudantes/{estudante_id}", response_model=schemas.Estudante)
def update_estudante(estudante_id: int, estudante: schemas.EstudanteCreate, db: Session = Depends(get_db)):
    estudante_model = db.query(models.Estudante).filter(models.Estudante.id == estudante_id).first()
    if not estudante_model:
        raise HTTPException(status_code=404, detail="Estudante not found")
    estudante_model.nome = estudante.nome
    estudante_model.email = estudante.email
    estudante_model.perfil.idade = estudante.perfil.idade
    estudante_model.perfil.endereco = estudante.perfil.endereco
    db.commit()
    db.refresh(estudante_model)
    return estudante_model

@app.get("/professores/", response_model=List[schemas.Professor])
def read_professores(db: Session = Depends(get_db)):
    professores = db.query(models.Professor).all()
    return professores

@app.delete("/professores/{professor_id}")
def delete_professor(professor_id: int, db: Session = Depends(get_db)):
    professor = db.query(models.Professor).filter(models.Professor.id == professor_id).first()
    if not professor:
        raise HTTPException(status_code=404, detail="Professor not found")
    if professor.disciplina:
        raise HTTPException(status_code=400, detail="Professor possui disciplinas vinculadas, não pode ser deletado")
    db.delete(professor)
    db.commit()
    return {"detail": "Professor deletado com sucesso"}

@app.put("/professores/{professor_id}", response_model=schemas.Professor)
def update_professor(professor_id: int, professor: schemas.ProfessorCreate, db: Session = Depends(get_db)):
    professor_model = db.query(models.Professor).filter(models.Professor.id == professor_id).first()
    if not professor_model:
        raise HTTPException(status_code=404, detail="Professor not found")
    professor_model.nome = professor.nome
    db.commit()
    db.refresh(professor_model)
    return professor_model

@app.post("/disciplinas/", response_model=schemas.Disciplina)
def create_disciplina(disciplina: schemas.DisciplinaCreate, db: Session = Depends(get_db)):
    professor = db.query(models.Professor).filter(models.Professor.id == disciplina.id_professor).first()
    if not professor:
        raise HTTPException(status_code=404, detail="Professor not found")
    disciplina_model = models.Disciplina(nome=disciplina.nome, descricao=disciplina.descricao, professor=professor)
    db.add(disciplina_model)
    db.commit()
    db.refresh(disciplina_model)
    return disciplina_model

@app.get("/disciplinas/", response_model=List[schemas.Disciplina])
def read_disciplinas(db: Session = Depends(get_db)):
    disciplinas = db.query(models.Disciplina).options(joinedload(models.Disciplina.professor)).all() #para carregar professor junto.
    return disciplinas

@app.delete("/disciplinas/{disciplina_id}")
def delete_disciplina(disciplina_id: int, db: Session = Depends(get_db)):
    disciplina = db.query(models.Disciplina).filter(models.Disciplina.id == disciplina_id).first()
    if not disciplina:
        raise HTTPException(status_code=404, detail="Disciplina not found")
    db.delete(disciplina)
    db.commit()
    return {"detail": "Disciplina deletada com sucesso"}

@app.put("/disciplinas/{disciplina_id}", response_model=schemas.Disciplina)
def update_disciplina(disciplina_id: int, disciplina: schemas.DisciplinaCreate, db: Session = Depends(get_db)):
    disciplina_model = db.query(models.Disciplina).filter(models.Disciplina.id == disciplina_id).first()
    if not disciplina_model:
        raise HTTPException(status_code=404, detail="Disciplina not found")
    professor = db.query(models.Professor).filter(models.Professor.id == disciplina.id_professor).first()
    if not professor:
        raise HTTPException(status_code=404, detail="Professor not found")
    disciplina_model.nome = disciplina.nome
    disciplina_model.descricao = disciplina.descricao
    disciplina_model.professor = professor
    db.commit()
    db.refresh(disciplina_model)
    return disciplina_model

@app.post("/matriculas/", response_model=schemas.Matricula)
def create_matricula(matricula: schemas.MatriculaCreate, db: Session = Depends(get_db)):
    estudante = db.query(models.Estudante).filter(models.Estudante.id == matricula.id_estudante).first()
    if not estudante:
        raise HTTPException(status_code=404, detail="Estudante not found")
    disciplina = db.query(models.Disciplina).filter(models.Disciplina.id == matricula.id_disciplina).first()
    if not disciplina:
        raise HTTPException(status_code=404, detail="Disciplina not found")
    matricula_model = models.Matricula(data=matricula.data, estudante=estudante, disciplina=disciplina)
    db.add(matricula_model)
    db.commit()
    db.refresh(matricula_model)
    return matricula_model

@app.get("/matriculas/", response_model=List[schemas.Matricula])
def read_matriculas(db: Session = Depends(get_db)):
    matriculas = db.query(models.Matricula).options(joinedload(models.Matricula.estudante), joinedload(models.Matricula.disciplina)).all() #para carregar estudante e disciplina junto.
    return matriculas

@app.delete("/matriculas/{matricula_id}")
def delete_matricula(matricula_id: int, db: Session = Depends(get_db)):
    matricula = db.query(models.Matricula).filter(models.Matricula.id == matricula_id).first()
    if not matricula:
        raise HTTPException(status_code=404, detail="Matricula not found")
    db.delete(matricula)
    db.commit()
    return {"detail": "Matricula deletada com sucesso"}

@app.put("/matriculas/{matricula_id}", response_model=schemas.Matricula)
def update_matricula(matricula_id: int, matricula: schemas.MatriculaCreate, db: Session = Depends(get_db)):
    matricula_model = db.query(models.Matricula).filter(models.Matricula.id == matricula_id).first()
    if not matricula_model:
        raise HTTPException(status_code=404, detail="Matricula not found")
    estudante = db.query(models.Estudante).filter(models.Estudante.id == matricula.id_estudante).first()
    if not estudante:
        raise HTTPException(status_code=404, detail="Estudante not found")
    disciplina = db.query(models.Disciplina).filter(models.Disciplina.id == matricula.id_disciplina).first()
    if not disciplina:
        raise HTTPException(status_code=404, detail="Disciplina not found")
    matricula_model.data = matricula.data
    matricula_model.estudante = estudante
    matricula_model.disciplina = disciplina
    db.commit()
    db.refresh(matricula_model)
    return matricula_model