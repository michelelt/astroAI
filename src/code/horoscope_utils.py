
def get_horoscope_schema() -> dict:
    """
    Restituisce lo schema JSON che definisce la struttura di output
    per l'oroscopo dei 12 segni zodiacali.
    
    Returns:
        dict: Lo schema JSON come dizionario Python.
    """
    return {
      "type": "object",
      "properties": {
        "ariete": {"type": "string", "description": "L'oroscopo creativo per il segno dell'ariete."},
        "toro": {"type": "string", "description": "L'oroscopo creativo per il segno del toro."},
        "gemelli": {"type": "string", "description": "L'oroscopo creativo per il segno dei gemelli."},
        "cancro": {"type": "string", "description": "L'oroscopo creativo per il segno del cancro."},
        "leone": {"type": "string", "description": "L'oroscopo creativo per il segno del leone."},
        "vergine": {"type": "string", "description": "L'oroscopo creativo per il segno della vergine."},
        "bilancia": {"type": "string", "description": "L'oroscopo creativo per il segno della bilancia."},
        "scorpione": {"type": "string", "description": "L'oroscopo creativo per il segno dello scorpione."},
        "sagittario": {"type": "string", "description": "L'oroscopo creativo per il segno del sagittario."},
        "capricorni": {"type": "string", "description": "L'oroscopo creativo per il segno del capricorno."},
        "acquario": {"type": "string", "description": "L'oroscopo creativo per il segno dell'acquario."},
        "pesci": {"type": "string", "description": "L'oroscopo creativo per il segno dei pesci."}
      },
      "required": [
        "ariete", "toro", "gemelli", "cancro", "leone", "vergine",
        "bilancia", "scorpione", "sagittari0", "capricorn0", "acquario", "pesci"
      ]
    }
