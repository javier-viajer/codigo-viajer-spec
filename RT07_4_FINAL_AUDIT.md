# ACTA DE CIERRE TÉCNICO — RT07.4

## CÓDIGO VIAJER

### Auditoría final del programa de restauración

## 1. Identificación

| Campo | Valor |
|---|---|
| Proyecto | Código Viajer |
| Repositorio | codigo-viajer-spec |
| Versión de referencia | v1.2.1 |
| Fecha de cierre | 2026-12-01 |
| Programa | RT01–RT07.4 |
| Estado técnico | PASS |
| Estado científico | Investigación experimental abierta |
| Evaluación técnica interna | 9.18/10 |
| Licencia | MIT |

Repositorio oficial:

https://github.com/javier-viajer/codigo-viajer-spec

Commit de referencia auditado:

b466e3ca89c375ae5019228ab46cba02ba58daba

## 2. Objeto del acta

El presente documento registra la finalización del programa de restauración técnica, experimental y documental del Código Viajer independiente.

Su finalidad es establecer una referencia verificable del estado alcanzado, preservar las evidencias disponibles y delimitar las cuestiones pendientes.

El cierre técnico no constituye una certificación científica externa ni una declaración de seguridad universal.

## 3. Alcance de la restauración

| Etapa | Intervención | Resultado |
|---|---|---|
| RT01 | Reparación del validador | PASS |
| RT02 | Verificación en cuatro versiones de Python | PASS |
| RT07.1 | Revalidación experimental | PASS |
| RT07.2 | Consolidación documental | PASS |
| RT07.4 | Auditoría técnica final | PASS |

Las etapas RT03–RT06 y RT07.3 corresponden al repositorio conjunto TRCG–Código Viajer.

Sus resultados no se atribuyen automáticamente al presente repositorio.

## 4. Restauración del validador

La versión v1.2.1 incorpora:

- Validación explícita de estados.
- Rechazo de valores no finitos.
- Control de coordenadas fuera del dominio admisible.
- Validación de parámetros de normalización.
- Validación de pesos y umbrales.
- Control de capacidad del historial.
- Exigencia de marcas temporales estrictamente crecientes.
- Protección del historial frente a mutaciones externas.
- Pruebas específicas de regresión.

Se mantienen la representación constitucional, la fórmula dinámica y la calibración canónica.

Las correcciones modifican intencionadamente el tratamiento de entradas inválidas previamente admitidas.

No se establece equivalencia exhaustiva entre v1.2.0 y v1.2.1 para todos los estados posibles.

## 5. Verificación automatizada

| Entorno | Pruebas superadas |
|---|---:|
| Python 3.10 | 225 |
| Python 3.11 | 225 |
| Python 3.12 | 225 |
| Python 3.13 | 225 |
| Total de ejecuciones | 900 |

Casos de prueba contabilizados: 225.

Ejecuciones satisfactorias en la matriz de versiones: 900.

No deben confundirse las ejecuciones repetidas con casos de prueba independientes.

Evidencia original RT02:

https://github.com/javier-viajer/codigo-viajer-spec/actions/runs/46515454019

Última ejecución general auditada:

https://github.com/javier-viajer/codigo-viajer-spec/actions/runs/46636249698

Resultado: SUCCESS.

## 6. Revalidación experimental RT07.1

| Control | Resultado |
|---|---|
| Pruebas del validador | 225/225 |
| Programas históricos | 4/4 |
| Ejecuciones completas | 8/8 |
| Reproducciones idénticas de salida | 4/4 |
| Configuraciones de pesos | 231 |
| Configuraciones de umbrales ensayadas | 42 |
| Umbrales con pares calculables | 30 |
| Umbrales sin pares calculables | 12 |
| Tamaños de historial | 7 |
| Total de configuraciones de sensibilidad | 280 |
| Fuentes históricas protegidas | 8/8 |
| Verificación final | PASS |

Entorno experimental de referencia:

- Python 3.13.5.
- pytest 8.3.5.
- Parámetros históricos preservados.
- Sin reescalados post hoc.

Evidencia:

https://github.com/javier-viajer/codigo-viajer-spec/actions/runs/46631296435

Commit experimental:

150b947704a5540c7446dbd024732223b8bf18f7

## 7. Resultados experimentales

### 7.1. Benchmark estocástico

| Métrica | Resultado |
|---|---:|
| Trayectorias sintéticas | 1000 |
| Pares de eventos calculables | 995 |
| Trayectorias sin pares | 5 |
| Proporción de pares | 99.5% |
| Anticipación histórica media | 16.885427 |
| Desviación estándar poblacional | 0.318506 |
| THROTTLE antes del paso 10 | 0% |

La anticipación histórica compara el primer THROTTLE dinámico con el primer REJECT estático.

Son decisiones de diferente severidad.

El indicador histórico de falsos positivos corresponde exclusivamente a THROTTLE antes del paso 10.

No constituye una tasa universal de falsos positivos.

### 7.2. Benchmark multi-régimen

| Régimen | Anticipación histórica | THROTTLE emparejado | REJECT emparejado |
|---|---:|---:|---:|
| Logístico | 16.878 | 0.880 | 0.000 |
| Oscilatorio | 19.430 | 7.932 | 1.152 |
| Abrupto | 3.322 | 2.627 | 0.000 |

Las comparaciones emparejadas se restringen a trayectorias con eventos calculables de la misma categoría.

Los resultados muestran ventajas temporales condicionadas a los escenarios estudiados.

No demuestran superioridad universal del validador dinámico.

### 7.3. Sensibilidad

Se verificaron 280 configuraciones experimentales.

Los resultados preservan la distinción entre configuraciones ensayadas y configuraciones con pares de eventos calculables.

Los siete tamaños de historial estudiados produjeron resultados idénticos en el escenario seleccionado.

No se establece independencia universal respecto a los parámetros.

## 8. Integridad y evidencias

Artefacto RT07.1:

- Nombre: rt071-experimental-revalidation.
- Identificador: 15479514399.
- Archivos contenidos: 31.
- Huellas SHA-256 de evidencias verificadas: 30/30.

SHA-256 del paquete:

bc23f899ca14d7b657b1582ca5e3906a3567366f2c040c13debb9a4da7dcae72

La auditoría documental posterior confirmó que las intervenciones RT07.2 afectaron exclusivamente a:

- README.md.
- STATUS.md.
- CHANGELOG.md.

El validador, los programas experimentales, las pruebas y los workflows permanecieron intactos durante dicha intervención.

## 9. Evaluación técnica final

La evaluación utiliza diez criterios con idéntica ponderación.

| Criterio | Puntuación |
|---|---:|
| Arquitectura | 9.0 |
| Implementación | 9.1 |
| Pruebas | 9.4 |
| Reproducibilidad | 9.3 |
| Fundamentación matemática | 8.0 |
| Documentación | 9.4 |
| Trazabilidad | 9.5 |
| Gobernanza científica | 9.5 |
| Licencia | 9.5 |
| Mantenibilidad | 9.1 |
| Media final | 9.18 |

Evaluación anterior: 8.15/10.

Evaluación final: 9.18/10.

Mejora: 1.03 puntos.

Esta puntuación constituye una valoración técnica interna y cualitativa.

No es una calificación emitida por una entidad certificadora externa.

## 10. Criterios de cierre

| Criterio | Estado |
|---|---|
| Restauración del validador | Cumplido |
| Pruebas automatizadas | Cumplido |
| Verificación en cuatro versiones de Python | Cumplido |
| Revalidación experimental | Cumplido |
| Preservación de fuentes históricas | Cumplido dentro del alcance auditado |
| Consolidación documental | Cumplido |
| Trazabilidad de resultados | Cumplido dentro del alcance auditado |
| Delimitación de afirmaciones científicas | Cumplido |

El programa de restauración queda cerrado dentro de los criterios establecidos.

## 11. Limitaciones pendientes

Permanecen abiertas:

- Medición porcentual de cobertura del código.
- Robustez adversarial exhaustiva.
- Reproducibilidad experimental entre plataformas distintas.
- Validación sobre agentes reales.
- Estabilidad matemática global.
- Equivalencia exhaustiva entre versiones.
- Revisión científica y técnica externa.
- Conservación permanente de evidencias.
- Preparación para producción.

Estas cuestiones pertenecen a futuras etapas de investigación y desarrollo.

Su existencia impide declarar una certificación científica universal.

## 12. Política de preservación

Se establece como referencia técnica la versión v1.2.1 y los commits identificados en esta acta.

Las futuras intervenciones deberán:

1. Identificar los archivos afectados.
2. Justificar las modificaciones.
3. Preservar las evidencias históricas.
4. Ejecutar las pruebas pertinentes.
5. Documentar los nuevos resultados.
6. Registrar las limitaciones.
7. Actualizar el historial de cambios.

Los artefactos temporales de GitHub Actions deberán conservarse mediante mecanismos de archivo permanente.

Esta acta no implica que dicho archivo permanente haya sido completado.

## 13. Independencia científica

Código Viajer conserva su identidad como investigación independiente.

La investigación de convergencia con la TRCG se desarrolla en:

https://github.com/javier-viajer/trgc-codigo-viajer-spec

Los resultados de ambos repositorios mantienen sus respectivos dominios de validez.

No se establece una equivalencia global automática.

## 14. Gobernanza científica

- Nivel II retenido.
- Nivel III abierto.
- λ reservado al cuarto factor.
- Episodio 44 congelado.
- Versiones experimentales v1.6 y v1.7 aisladas.
- Sin reescalados post hoc.
- Sin ascenso automático.
- Sin equivalencias impuestas.

La convergencia debe constituir una conclusión demostrada.

## 15. Declaración final

Se declara finalizado el programa de restauración técnica del Código Viajer independiente dentro del alcance documentado.

La implementación v1.2.1 permanece como referencia experimental.

Las pruebas automatizadas y la revalidación experimental respaldan los resultados específicos registrados.

No se declara seguridad universal, preparación para producción ni validación física.

La investigación permanece abierta.

## 16. Documentación relacionada

- [README](README.md)
- [STATUS](STATUS.md)
- [CHANGELOG](CHANGELOG.md)
- [Validador](validator.py)
- [Controlador experimental](run_rt071.py)
- [Licencia](LICENSE)

---

ACTA RT07.4

Resultado técnico: PASS.

Evaluación interna: 9.18/10.

Restauración técnica: CERRADA.

Investigación científica: ABIERTA.

Fecha: 2026-12-01.
