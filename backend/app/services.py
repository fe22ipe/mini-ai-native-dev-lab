from app.database import get_summary, list_demands


def normalize_status(status: str) -> str:
    value = status.strip().lower()

    valid_status = ["pendente", "em andamento", "concluída"]

    if value not in valid_status:
        return "pendente"

    return value


def build_summary():
    return get_summary()


def list_all_demands():
    return list_demands()

def convert_event_to_demand(event_data: dict) -> dict:
    return {
        "title": "Verificar evento recebido",
        "category": event_data.get("type", "geral"),
        "description": f"Evento recebido de {event_data.get('source', 'origem desconhecida')}",
        "status": "pendente",
        "owner": "sistema",
        "created_at": event_data.get("created_at", ""),
    }