import re
from typing import Tuple, Optional
from urllib.parse import urlparse


def normalizar_e_validar_url(url: str) -> Tuple[Optional[str], Optional[str]]:
    """Normaliza e valida a URL informada pelo usuário.

    Args:
        url (str): Endereço web informado.

    Returns:
        Tuple[Optional[str], Optional[str]]: (url_normalizada, mensagem_erro).
        Se a validação for bem-sucedida, mensagem_erro será None.
    """
    url = url.strip()
    if not url:
        return None, "O campo de URL não pode estar vazio."

    # Adiciona protocolo https:// se omitido
    if not re.match(r"^(?:http|ftp)s?://", url, re.IGNORECASE):
        url = "https://" + url

    try:
        parsed = urlparse(url)
        hostname = parsed.hostname.lower() if parsed.hostname else ""
        is_local = hostname in ("localhost", "127.0.0.1")
        has_dot = "." in hostname
        if not hostname or (not has_dot and not is_local):
            msg = (
                "Por favor, insira um endereço web válido "
                "(ex: https://dominio.com ou link.saavedra.com.br)."
            )
            return None, msg
        return url, None
    except Exception:
        return None, "Ocorreu um erro ao validar a sintaxe da URL."
