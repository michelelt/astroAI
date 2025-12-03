import re
from typing import Dict, Tuple, List



def sanitize(text) -> Dict[str, Dict]:
    # Rimuove caratteri di controllo (tranne \n, \t)
    text = re.sub(r'[\x00-\x1F\x7F]', ' ', text)

    # Normalizza virgolette tipografiche in virgolette standard
    text = text.replace("“", '"').replace("”", '"')
    text = text.replace("‘", "'").replace("’", "'")
    text = text.replace("`", "'").replace("`", "'")


    # Normalizza spazi strani (no-break, ecc.)
    text = text.replace("\u00A0", " ")
    
    return text.strip()

