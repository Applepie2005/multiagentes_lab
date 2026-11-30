"""Servidor MCP de solo lectura con el requisito autorizado del laboratorio.

El enunciado muestra `MCPServer`. El SDK instalado expone `FastMCP`
(`from mcp.server import FastMCP`), que es el tipo que acepta `mcp dev`.
El transporte usado por el orquestador es en memoria, no por red.
"""

from mcp.server import FastMCP

mcp = FastMCP("RequisitosLab")


@mcp.tool()
def requisito_prioridad() -> str:
    """Devuelve el requisito autorizado para tareas."""
    return (
        "Agregar prioridad alta, media o baja; por defecto media. "
        "Rechazar otra prioridad con ValueError. "
        "Crear filtrar_por_prioridad(tareas, prioridad). "
        "Conservar agregar(tareas, titulo) y pendientes(tareas). "
        "Agregar pruebas válidas, inválidas y de regresión."
    )
