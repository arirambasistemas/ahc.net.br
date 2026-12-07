"""Carregamento e validação estrita de dados estruturados e fragmentos HTML."""
import json
import pathlib
import re

from generator.config import ROOT

SLUG_RE = re.compile(r"^[a-z0-9-]+$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")

PROJECT_LEVELS = {"Iniciante", "Intermediario", "Avancado"}
PROJECT_STATUSES = {
    "Proposta",
    "Em desenvolvimento",
    "Simulado",
    "Validado em bancada",
    "Publicado",
    "Depreciado",
    "Arquivado",
}
ARTICLE_CATEGORIES = {
    "Eletrônica",
    "MicroPython",
    "ESP32",
    "Arduino",
    "IoT",
    "Cultura hacker",
    "Reparo",
    "Experimentos",
    "Tecnologia amazônica",
}


class SchemaError(ValueError):
    """Erro de validação de esquema dos arquivos em data/."""


def _require_fields(record: dict, required: list[str], entity: str) -> None:
    for field in required:
        if field not in record:
            raise SchemaError(f"{entity}: campo obrigatório ausente '{field}'")


def validate_project_record(record: dict) -> dict:
    required = [
        "slug",
        "title",
        "summary",
        "level",
        "technologies",
        "components",
        "concepts",
        "status",
        "cover",
        "cover_alt",
        "board_compatibility",
        "electrical_warnings",
        "content_file",
    ]
    _require_fields(record, required, "ProjetoEducacional")
    if not SLUG_RE.match(str(record["slug"])):
        raise SchemaError(f"ProjetoEducacional.slug inválido: {record['slug']}")
    if record["level"] not in PROJECT_LEVELS:
        raise SchemaError(f"ProjetoEducacional.level inválido: {record['level']}")
    if record["status"] not in PROJECT_STATUSES:
        raise SchemaError(f"ProjetoEducacional.status inválido: {record['status']}")
    if not isinstance(record["technologies"], list) or not record["technologies"]:
        raise SchemaError("ProjetoEducacional.technologies deve ser lista não vazia")
    if not isinstance(record["electrical_warnings"], list) or not record["electrical_warnings"]:
        raise SchemaError("ProjetoEducacional.electrical_warnings deve conter avisos")
    return record


def validate_lab_record(record: dict) -> dict:
    required = [
        "id",
        "slug",
        "title",
        "description",
        "technologies",
        "illustration",
        "illustration_alt",
        "target_filter",
    ]
    _require_fields(record, required, "AreaExperimentacao")
    if not SLUG_RE.match(str(record["slug"])):
        raise SchemaError(f"AreaExperimentacao.slug inválido: {record['slug']}")
    return record


def validate_article_record(record: dict) -> dict:
    required = [
        "slug",
        "title",
        "category",
        "summary",
        "author",
        "updated_at",
        "cover",
        "cover_alt",
        "references",
        "content_file",
    ]
    _require_fields(record, required, "ArtigoDiario")
    if not SLUG_RE.match(str(record["slug"])):
        raise SchemaError(f"ArtigoDiario.slug inválido: {record['slug']}")
    if record["category"] not in ARTICLE_CATEGORIES:
        raise SchemaError(f"ArtigoDiario.category inválida: {record['category']}")
    if not DATE_RE.match(str(record["updated_at"])):
        raise SchemaError(f"ArtigoDiario.updated_at inválido: {record['updated_at']}")
    return record


def load_json_if_exists(rel_path: str, validator=None) -> list:
    path = ROOT / rel_path
    if not path.exists():
        return []
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, list):
        raise SchemaError(f"{rel_path} deve conter uma lista JSON")
    if validator:
        return [validator(item) for item in data]
    return data


def load_fragment(rel_path: str) -> str:
    path = ROOT / rel_path
    if not path.exists():
        raise FileNotFoundError(f"Fragmento não encontrado: {path}")
    return path.read_text(encoding="utf-8")
