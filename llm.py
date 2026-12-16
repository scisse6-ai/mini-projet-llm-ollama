"""Communication avec Ollama via l'API HTTP."""
import json
from typing import Iterator

import requests

import config


class OllamaError(Exception):
    """Erreur de communication avec le serveur Ollama."""


def list_models() -> list[str]:
    """Retourne la liste des modèles installés localement."""
    try:
        r = requests.get(f"{config.OLLAMA_BASE_URL}/api/tags", timeout=10)
        r.raise_for_status()
        return [m["name"] for m in r.json().get("models", [])]
    except requests.exceptions.ConnectionError:
        raise OllamaError(
            "Impossible de se connecter à Ollama. Vérifiez qu'il est lancé (`ollama serve`)."
        )
    except requests.exceptions.RequestException as e:
        raise OllamaError(f"Erreur lors de la récupération des modèles : {e}")


def model_info(model: str) -> dict:
    """Retourne les caractéristiques d'un modèle (famille, taille, quantification...)."""
    try:
        r = requests.post(
            f"{config.OLLAMA_BASE_URL}/api/show", json={"model": model}, timeout=10
        )
        r.raise_for_status()
        return r.json().get("details", {})
    except requests.exceptions.RequestException as e:
        raise OllamaError(f"Impossible de lire les infos du modèle : {e}")


def _payload(messages, model, temperature, stream):
    return {
        "model": model,
        "messages": messages,
        "stream": stream,
        "options": {"temperature": temperature},
    }


def chat(messages: list[dict], model: str = config.DEFAULT_MODEL,
         temperature: float = config.DEFAULT_TEMPERATURE) -> str:
    """Envoie la conversation et retourne la réponse complète."""
    try:
        r = requests.post(
            f"{config.OLLAMA_BASE_URL}/api/chat",
            json=_payload(messages, model, temperature, False),
            timeout=config.REQUEST_TIMEOUT,
        )
        if r.status_code == 404:
            raise OllamaError(f"Modèle '{model}' introuvable. Lancez `ollama pull {model}`.")
        r.raise_for_status()
        return r.json()["message"]["content"]
    except requests.exceptions.ConnectionError:
        raise OllamaError("Ollama est injoignable. Lancez `ollama serve`.")
    except requests.exceptions.Timeout:
        raise OllamaError("Délai dépassé : le modèle met trop de temps à répondre.")
    except requests.exceptions.RequestException as e:
        raise OllamaError(f"Erreur de communication : {e}")


def chat_stream(messages: list[dict], model: str = config.DEFAULT_MODEL,
                temperature: float = config.DEFAULT_TEMPERATURE) -> Iterator[str]:
    """Envoie la conversation et produit la réponse morceau par morceau (streaming)."""
    try:
        with requests.post(
            f"{config.OLLAMA_BASE_URL}/api/chat",
            json=_payload(messages, model, temperature, True),
            stream=True,
            timeout=config.REQUEST_TIMEOUT,
        ) as r:
            if r.status_code == 404:
                raise OllamaError(f"Modèle '{model}' introuvable. Lancez `ollama pull {model}`.")
            r.raise_for_status()
            for line in r.iter_lines():
                if not line:
                    continue
                data = json.loads(line)
                if "error" in data:
                    raise OllamaError(data["error"])
                yield data.get("message", {}).get("content", "")
                if data.get("done"):
                    break
    except requests.exceptions.ConnectionError:
        raise OllamaError("Ollama est injoignable. Lancez `ollama serve`.")
    except requests.exceptions.Timeout:
        raise OllamaError("Délai dépassé : le modèle met trop de temps à répondre.")
    except requests.exceptions.RequestException as e:
        raise OllamaError(f"Erreur de communication : {e}")
