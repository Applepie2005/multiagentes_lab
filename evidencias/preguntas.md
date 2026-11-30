# Preguntas de reflexión

1. Son tres agentes porque cada rol deja su propio archivo y no puede aprobar el paso siguiente. Tres prompts en la misma conversación mezclan plan, código y crítica, y no hay un traspaso que una persona pueda revisar.

2. Por MCP, el planificador recibe solo el texto autorizado: prioridades alta, media o baja, valor por defecto media, rechazo con ValueError, la función filtrar_por_prioridad, conservar agregar y pendientes, y pedir pruebas. Se mantiene de solo lectura y en memoria para que esa herramienta no escriba en otros sistemas ni cambie la especificación.

3. Si el implementador y el revisor discrepan, decide la evidencia: el requisito, el diff y el resultado de las pruebas. La persona corrige, vuelve a ejecutar unittest y pide otra revisión. Un informe no se da por aprobado si una prueba falla o si una frase no está respaldada por la salida.

4. CI comprueba que las pruebas del repositorio pasan en un runner limpio con Python 3.12. No garantiza que el requisito esté completo, que no haya un error de negocio, que el modelo haya razonado bien ni que convenga desplegar.

5. El pull request propone el cambio y lo deja visible. El merge lo integra a main. El artefacto es el empaquetado de tareas.py después de ese push, y solo si las pruebas pasaron. El despliegue pondría ese paquete a atender usuarios; este laboratorio no lo hace.

6. Un agente no debe poder escribir en el repositorio, lanzar comandos libres, leer secretos ni conectarse a producción. A GITHUB_TOKEN no hay que darle escritura del repositorio, secretos ni acceso a otros repos. Este workflow declara contents: read.
