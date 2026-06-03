from fastapi import APIRouter
from controllore import ControlloreFrasi

router = APIRouter(
    prefix="/frasi",
    tags=["Controllo Frasi"]
)

controllore = ControlloreFrasi(
    parole_proibite=["errore", "vietato"],
    lunghezza_massima=100
)

@router.post("/controlla")
def controlla_frase(frase: str):
    return controllore.controlla(frase)
