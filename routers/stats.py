from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from database import get_db
import models, schemas, security 

router = APIRouter(
    prefix="/stats",
    tags=["Statistiques"]
)

@router.get("/", response_model=schemas.UserStat, status_code=200,
            summary="Récupérer les statistiques de l'utilisateur",
            description="Récupérer les statistiques de l'utilisateur actuel, y compris le nombre total de clients, le nombre total d'interactions et le nombre d'interactions par type.")
def get_user_stats(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(security.get_current_user)
):
    client_count = db.query(models.Client).filter(models.Client.owner_id == current_user.id).count()
    
    interactions_count = db.query(models.Interaction).join(models.Client).filter(
        models.Client.owner_id == current_user.id
    ).count()
    
    type_count = db.query(
        models.Interaction.type, func.count(models.Interaction.id)
    ).join(models.Client).filter(
        models.Client.owner_id == current_user.id
    ).group_by(models.Interaction.type).all()
    
    stats_dict = {row[0]: row[1] for row in type_count}
    
    return {
        "total_clients":client_count,
        "total_interactions":interactions_count,
        "interactions_by_type":stats_dict
    }