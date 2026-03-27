from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
import models, security , schemas
from database import get_db

router = APIRouter(
    prefix="/auth",
    tags=["Authentification"]
)

@router.post("/register", response_model=schemas.UserRead, status_code=status.HTTP_201_CREATED,
             summary="Créer un nouveau compte utilisateur",
             description="Créer un nouveau compte utilisateur en fournissant un email et un mot de passe.")
def register(user:schemas.UserCreate, db:Session=Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.email == user.email).first()
    if db_user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email déjà enregistré")
    
    hashed_pwd = security.hash_password(user.password)
    
    new_user = models.User(
        email=user.email,
        hashed_password=hashed_pwd
    )
    
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    return new_user

@router.post("/login", response_model=schemas.Token, status_code=status.HTTP_200_OK,
             summary="Se connecter",
             description="Se connecter en fournissant un email et un mot de passe.")
def login(form_data:OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.email == form_data.username).first()
    
    if not user or not security.verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Email ou mot de passe incorrect",
            headers={"WWW-Authenticate" : "Bearer"},
        )
        
    access_token = security.create_access_token(data={"sub":user.email})
    
    return {"access_token":access_token, "token_type": "bearer"}