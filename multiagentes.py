"""Orquestador de tres agentes con un cuarto rol opcional.

La IA solo propone texto. No escribe en el repositorio ni ejecuta
comandos arbitrarios. El desarrollador revisa cada archivo de evidencia
antes de aplicar un cambio.
"""

import asyncio
import subprocess
import sys
from pathlib import Path

from mcp.shared.memory import create_connected_server_and_client_session
from mcp.types import TextContent
from mcp_requisitos import mcp
from ollama import chat

MODELO = "qwen2.5-coder:3b"
EVID = Path("evidencias")
EVID.mkdir(exist_ok=True)


async def leer_requisito():
    async with create_connected_server_and_client_session(mcp) as cliente:
        resultado = await cliente.call_tool("requisito_prioridad", {})
        if resultado.isError:
            raise RuntimeError("Falló la herramienta MCP")
        texto = "\n".join(
            x.text for x in resultado.content if isinstance(x, TextContent)
        )
    (EVID / "00_requisito_mcp.txt").write_text(texto, encoding="utf-8")
    return texto


def consultar(rol, instruccion, datos):
    respuesta = chat(
        model=MODELO,
        messages=[
            {"role": "system", "content": f"Rol: {rol}.\n{instruccion}"},
            {"role": "user", "content": datos},
        ],
    )
    return respuesta.message.content or ""


async def proponer():
    req = await leer_requisito()
    base = Path("tareas.py").read_text(encoding="utf-8")
    plan = consultar(
        "planificador",
        "Eres planificador. Escribe solo un plan en Markdown, sin código Python. "
        "Incluye estas secciones, con esos títulos: "
        "Contrato de API; Prioridades permitidas; Valor por defecto; "
        "Rechazo de valores inválidos; Pruebas. "
        "Las tareas siguen siendo diccionarios. "
        "No inventes requisitos ni propongas clases ni paquetes.",
        "REQUISITO MCP:\n" + req + "\nCÓDIGO:\n" + base,
    )
    (EVID / "01_plan.md").write_text(plan, encoding="utf-8")
    propuesta = consultar(
        "implementador",
        "Eres implementador. Propón los archivos completos tareas.py y "
        "tests/test_tareas.py en bloques Python. "
        "Cada tarea es un diccionario con id, titulo y prioridad. "
        "Conserva agregar(tareas, titulo) y pendientes(tareas). "
        "Prioridad por defecto media. Rechaza otra prioridad con ValueError. "
        "Incluye filtrar_por_prioridad y pruebas unittest de regresión, "
        "valor inválido y filtro. No uses paquetes externos ni comandos de shell.",
        "REQUISITO:\n" + req + "\nPLAN:\n" + plan + "\nCÓDIGO ACTUAL:\n" + base,
    )
    (EVID / "02_propuesta.md").write_text(propuesta, encoding="utf-8")
    print("Revise 01_plan.md y 02_propuesta.md.")


async def revisar():
    req = await leer_requisito()
    pruebas = subprocess.run(
        [sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"],
        capture_output=True,
        text=True,
        timeout=30,
        encoding="utf-8",
        errors="replace",
    )
    evidencia = (
        "REQUISITO:\n"
        + req
        + "\nCÓDIGO:\n"
        + Path("tareas.py").read_text(encoding="utf-8")
        + "\nTESTS:\n"
        + Path("tests/test_tareas.py").read_text(encoding="utf-8")
        + "\nRESULTADO:\n"
        + pruebas.stdout
        + pruebas.stderr
    )
    informe = consultar(
        "revisor",
        "Evalúa requisito, seguridad y pruebas. Señala faltantes; "
        "no afirmes que todo pasa si no hay evidencia.",
        evidencia,
    )
    (EVID / "03_revision.md").write_text(informe, encoding="utf-8")
    print("Exit code pruebas:", pruebas.returncode)
    print("Revise evidencias/03_revision.md")


async def documentar():
    """Cuarto agente: sugiere un README y no escribe el archivo del proyecto."""
    plan = (EVID / "01_plan.md").read_text(encoding="utf-8")
    codigo = Path("tareas.py").read_text(encoding="utf-8")
    sugerencia = consultar(
        "documentador",
        "Eres documentador. Sugiere un README en Markdown para el repositorio. "
        "No escribas archivos, no ejecutes comandos y no incluyas secretos.",
        "PLAN:\n" + plan + "\nCÓDIGO APROBADO:\n" + codigo,
    )
    (EVID / "04_documentador.md").write_text(sugerencia, encoding="utf-8")
    print("Revise evidencias/04_documentador.md. README no se escribió solo.")


if __name__ == "__main__":
    modo = input("Modo (proponer/revisar/documentar): ").strip()
    if modo == "revisar":
        asyncio.run(revisar())
    elif modo == "documentar":
        asyncio.run(documentar())
    else:
        asyncio.run(proponer())
