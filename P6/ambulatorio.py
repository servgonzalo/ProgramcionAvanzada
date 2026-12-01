import uuid

def generate_unique_id() -> str:
    """Genera un ID único aleatorio (versión 4) y devuelve los primeros 8 caracteres."""
    return str(uuid.uuid4())[:8]