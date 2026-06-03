class ControlloreFrasi:
    def __init__(self, parole_proibite=None, lunghezza_massima=120, lunghezza_minima=3):
        self.parole_proibite = parole_proibite or []
        self.lunghezza_massima = lunghezza_massima
        self.lunghezza_minima = lunghezza_minima

    def controlla(self, frase: str) -> dict:
        risultati = {
            "frase_originale": frase,
            "inizia_con_maiuscola": frase[0].isupper(),
            "termina_con_punto": frase.endswith("."),
            "lunghezza_valida": self.lunghezza_minima <= len(frase) <= self.lunghezza_massima,
            "contiene_parole_proibite": any(p.lower() in frase.lower() for p in self.parole_proibite)
        }
        assert isinstance(risultati, object)
        return risultati
