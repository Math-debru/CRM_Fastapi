from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

import models, schemas, security
from database import get_db

router = APIRouter(
    prefix="/interactions",
    tags=["Interactions"]
)

@router.post("/", response_model=schemas.InteractionRead, status_code=status.HTTP_201_CREATED,
             summary="Créer une nouvelle interaction",
             description="Créer une nouvelle interaction en fournissant les détails nécessaires.")
def create_interactions(
    interaction: schemas.InteractionCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(security.get_current_user)
):
    client = db.query(models.Client).filter(
        models.Client.id == interaction.client_id,
        models.Client.owner_id == current_user.id
    ).first()
    
    if not client:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Client non trouvé")
    
    new_interaction = models.Interaction(**interaction.model_dump())
    
    db.add(new_interaction)
    db.commit()
    db.refresh(new_interaction)
    
    return new_interaction

@router.put("/{interaction_id}", response_model=schemas.InteractionRead, status_code=status.HTTP_200_OK,
            summary="Mettre à jour une interaction",
            description="Mettre à jour les informations d'une interaction spécifique appartenant à l'utilisateur actuel.")
def update_interaction(
    interaction_id: int,
    interaction_update: schemas.InteractionCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(security.get_current_user)
):
    interaction = db.query(models.Interaction).join(models.Client).filter(
        models.Interaction.id == interaction_id,
        models.Client.owner_id == current_user.id
    ).first()
    
    if not interaction:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Interaction non trouvée")
    
    for key, value in interaction_update.model_dump().items():
        setattr(interaction, key, value)
    
    db.commit()
    db.refresh(interaction)
    
    return interaction

@router.delete("/{interaction_id}", status_code=status.HTTP_204_NO_CONTENT,
               summary="Supprimer une interaction",
               description="Supprimer une interaction spécifique appartenant à l'utilisateur actuel.")
def delete_interaction(
    interaction_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(security.get_current_user)
):
    interaction = db.query(models.Interaction).join(models.Client).filter(
        models.Interaction.id == interaction_id,
        models.Client.owner_id == current_user.id
    ).first()
    
    if not interaction:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Interaction non trouvée")
    
    db.delete(interaction)
    db.commit()
    
    return None