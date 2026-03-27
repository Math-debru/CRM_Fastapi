from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import Optional

import models, schemas, security
from database import get_db

router = APIRouter(
    prefix="/clients",
    tags=["Clients"]
)

@router.post("/", response_model=schemas.ClientRead, status_code=status.HTTP_201_CREATED,
             summary="Créer un nouveau client",
             description="Créer un nouveau client en fournissant son nom, son email")
def create_client(client:schemas.ClientCreate,
                  db:Session = Depends(get_db),
                  current_user:models.User = Depends(security.get_current_user)
):
    # Vérifier si le client avec cet email existe déjà
    db_client = db.query(models.Client).filter(models.Client.email == client.email).first()
    if db_client:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Ce client existe déjà")
    
    new_client = models.Client(**client.model_dump(), owner_id = current_user.id )
    
    db.add(new_client)
    db.commit()
    db.refresh(new_client)
    
    return new_client
    
@router.get("/", response_model=list[schemas.ClientRead], status_code=status.HTTP_200_OK,
            summary="Récupérer la liste de mes clients",
            description="Récupérer la liste de tous les clients appartenant à l'utilisateur actuel. Il est possible de filtrer les résultats en utilisant un paramètre de recherche.")
def get_my_client(
    search: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(security.get_current_user)
):
    query = db.query(models.Client).filter(models.Client.owner_id == current_user.id)
    
    if search:
        query = query.filter(
            (models.Client.name.ilike(f"%{search}%")) |
            (models.Client.email.ilike(f"%{search}%"))
        )
        
    return query.all()

@router.get("/{client_id}", response_model=schemas.ClientRead, status_code=status.HTTP_200_OK,
            summary="Récupérer les détails d'un client",
            description="Récupérer les détails d'un client spécifique appartenant à l'utilisateur actuel.")
def get_client_detail(
    client_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(security.get_current_user)
):
    client = db.query(models.Client).filter(
        models.Client.id == client_id,
        models.Client.owner_id == current_user.id
    ).first()
    
    if not client:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Client non trouvé")
    
    return client

@router.put("/{client_id}", response_model=schemas.ClientRead, status_code=status.HTTP_200_OK,
            summary="Mettre à jour un client",
            description="Mettre à jour les informations d'un client spécifique appartenant à l'utilisateur actuel.")
def update_client(
    client_id: int,
    client_update: schemas.ClientCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(security.get_current_user)
):
    client = db.query(models.Client).filter(
        models.Client.id == client_id,
        models.Client.owner_id == current_user.id
    ).first()
    
    if not client:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Client non trouvé")
    
    for key, value in client_update.model_dump(exclude_unset=True).items():
        setattr(client, key, value)
    
    db.commit()
    db.refresh(client)
    
    return client

@router.delete("/{client_id}", status_code=status.HTTP_204_NO_CONTENT,
               summary="Supprimer un client",
               description="Supprimer un client spécifique appartenant à l'utilisateur actuel.")
def delete_client(
    client_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(security.get_current_user)
):
    client = db.query(models.Client).filter(
        models.Client.id == client_id,
        models.Client.owner_id == current_user.id
    ).first()
    
    if not client:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Client non trouvé")
    
    db.delete(client)
    db.commit()
    
    return None