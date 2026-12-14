from app.database import SessionLocal
from app.services.pokemon_service import importar_primeira_geracao

db = SessionLocal()

try:
    total = importar_primeira_geracao(db)
    print(f"Total de Pokemon processados: {total}")
finally:
    db.close()