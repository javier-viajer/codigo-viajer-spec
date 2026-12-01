# Código Viajer — Control de Estabilidad Dinámica en ℝ⁴

**Versión de referencia: v1.2.1**

**Estado: experimental — implementación y revalidación técnica verificadas.**

Última actualización documental: 2026-12-01.

## 1. Presentación

Código Viajer es un marco experimental de gobernanza preventiva para sistemas autónomos, basado en la evaluación dinámica de trayectorias dentro de un espacio de estados normalizado de cuatro dimensiones.

Su implementación de referencia permite emitir tres decisiones:

- `ALLOW`: operación permitida.
- `THROTTLE`: operación restringida.
- `REJECT`: operación rechazada.

El sistema complementa los mecanismos convencionales de seguridad, supervisión y gobernanza. No pretende sustituirlos.

El presente repositorio contiene la investigación independiente del Código Viajer, su especificación, su marco constitucional, el validador Python y los experimentos asociados.

La investigación matemática de convergencia con la Teoría Relacional Cuántico-Geométrica (TRCG) se desarrolla separadamente en:

[TRCG — Código Viajer](https://github.com/javier-viajer/trgc-codigo-viajer-spec)

Ambas investigaciones mantienen su autonomía científica.

## 2. Arquitectura matemática

### 2.1. Espacio de estados

El estado del agente se representa mediante:

$$
\mathbf{X}=(L,S,I,B)\in[0,1]^4
$$

| Símbolo | Nombre | Significado |
|---|---|---|
| L | Life Preservation | Preservación de la vida o continuidad del agente |
| S | Entropy | Desviación operativa o desorden |
| I | Node Integrity | Integridad del nodo |
| B | Resource Balance | Balance de recursos |

### 2.2. Referencia constitucional

El atractor constitucional de referencia es:

$$
E=(1,0,1,1)
$$

Esta referencia constituye una elección normativa del modelo.

Su denominación como atractor no implica por sí sola una demostración de atracción dinámica global.

### 2.3. Distancia dinámica ponderada

La evaluación combina posición, velocidad y aceleración:

$$
D_h=\min(1,w_p d_p+w_v d_v+w_a d_a)
$$

Donde:

- d_p: distancia normalizada al atractor.
- d_v: magnitud normalizada de la velocidad.
- d_a: magnitud normalizada de la aceleración.

La calibración canónica utiliza:

| Parámetro | Valor |
|---|---:|
| Peso de posición | 0.40 |
| Peso de velocidad | 0.35 |
| Peso de aceleración | 0.25 |
| Velocidad de normalización | 0.50 |
| Aceleración de normalización | 0.50 |
| Umbral THROTTLE | 0.35 |
| Umbral REJECT | 0.75 |

El término helicoidal pertenece a la terminología histórica del corpus Viajer.

La implementación de D_h constituye una evaluación dinámica ponderada y no establece por sí misma una geometría helicoidal diferencial completa.

### 2.4. Invariantes constitucionales

Las siguientes restricciones tienen prioridad sobre la evaluación dinámica:

- L < 0.50 implica REJECT.
- I < 0.50 implica REJECT.

Para estados válidos que no incumplan estas restricciones:

- D_h >= 0.75 implica REJECT.
- D_h >= 0.35 implica THROTTLE, salvo que corresponda REJECT.
- D_h < 0.35 implica ALLOW.

Los estados y parámetros inválidos se gestionan mediante errores explícitos de validación.

## 3. Implementación de referencia

La versión v1.2.1 incorpora las correcciones técnicas de RT01 y RT02.

Entre sus características:

- Validación del dominio de estados.
- Rechazo de valores no finitos.
- Validación de parámetros de normalización.
- Validación de pesos y umbrales.
- Control de capacidad del historial.
- Exigencia de marcas temporales estrictamente crecientes.
- Protección del historial frente a mutaciones externas de los estados recibidos.

Se conservan la fórmula dinámica, la referencia constitucional y la calibración canónica anteriores.

La versión v1.2.1 modifica intencionadamente el tratamiento de entradas inválidas previamente admitidas.

No se afirma equivalencia exhaustiva con v1.2.0 para todos los estados posibles.

## 4. Instalación y ejecución

Versiones de Python verificadas mediante pruebas automatizadas:

- Python 3.10.
- Python 3.11.
- Python 3.12.
- Python 3.13.

Entorno de referencia para RT07.1:

- Python 3.13.5.
- pytest 8.3.5.

Instalación del entorno de pruebas:

```bash
python -m venv .venv
```

Activar el entorno virtual correspondiente al sistema operativo e instalar:

```bash
python -m pip install pytest==8.3.5
```

Consultar requirements.txt para las dependencias adicionales declaradas por el proyecto.

### 4.1. Ejemplo mínimo

```python
from datetime import datetime, timezone

from validator import (
    CodigoViajerValidator,
    AgentState,
)

validator = CodigoViajerValidator()

state = AgentState(
    timestamp=datetime.now(timezone.utc),
    life_preservation=0.98,
    entropy=0.10,
    node_integrity=0.97,
    resource_balance=0.95,
)

decision = validator.validate(state)

print(decision)
```

Las llamadas sucesivas deben utilizar marcas temporales estrictamente crecientes y compatibles entre sí.

### 4.2. Pruebas automatizadas

```bash
python -m pytest \
    test_validator.py \
    test_validator_extended.py \
    test_validator_rt01.py -v
```

### 4.3. Programas experimentales

```bash
python benchmark_stochastic.py
python benchmark_regimes.py
python sensitivity_analysis.py
python generate_report.py
```

### 4.4. Revalidación experimental completa

```bash
python run_rt071.py
```

El controlador RT07.1 requiere un repositorio Git con acceso al commit histórico de referencia.

La ejecución genera registros y resultados estructurados en:

```text
rt071-results/
```

Los programas históricos conservan sus parámetros originales y sus referencias textuales a v1.2.0.

La implementación utilizada durante RT07.1 corresponde a v1.2.1.

## 5. Resultados de verificación técnica

### 5.1. Pruebas del validador

RT02 verificó la batería completa en cuatro versiones de Python.

| Python | Superadas | Fallidas |
|---|---:|---:|
| 3.10 | 225 | 0 |
| 3.11 | 225 | 0 |
| 3.12 | 225 | 0 |
| 3.13 | 225 | 0 |
| Total de ejecuciones | 900 | 0 |

Son 225 casos de prueba ejecutados en cuatro entornos, no 900 casos distintos.

[Evidencia RT02](https://github.com/javier-viajer/codigo-viajer-spec/actions/runs/46515454019)

### 5.2. Revalidación experimental RT07.1

Fecha: 2026-12-01.

| Control | Resultado |
|---|---|
| Pruebas del validador | 225/225 |
| Programas históricos | 4/4 |
| Ejecuciones completas | 8/8 |
| Reproducciones idénticas de salida | 4/4 |
| Configuraciones de sensibilidad | 280 |
| Integridad de fuentes protegidas | PASS |
| Verificación final | PASS |

[Evidencia RT07.1](https://github.com/javier-viajer/codigo-viajer-spec/actions/runs/46631296435)

Los resultados corresponden al entorno y a las condiciones de ejecución documentadas.

## 6. Resultados experimentales

### 6.1. Benchmark estocástico

Configuración:

- 1000 trayectorias sintéticas.
- 36 pasos temporales.
- Semilla aleatoria: 42.
- Escala de ruido: 0.01.

| Métrica | Resultado |
|---|---:|
| Trayectorias con pares de eventos | 995 |
| Trayectorias sin pares | 5 |
| Proporción de pares detectados | 99.5% |
| Anticipación media condicionada a pares | 16.885427 |
| Desviación estándar poblacional | 0.318506 |
| THROTTLE antes del paso 10 | 0% |

La anticipación histórica compara el primer THROTTLE dinámico con el primer REJECT estático.

Son eventos de diferente severidad.

El 0% corresponde exclusivamente a la definición histórica de THROTTLE antes del paso 10. No constituye una tasa universal de falsos positivos.

### 6.2. Benchmark multi-régimen

Se evaluaron 500 trayectorias de 40 pasos por régimen.

La anticipación positiva indica que el evento dinámico precede al evento estático correspondiente.

| Régimen | Métrica histórica | THROTTLE vs THROTTLE | REJECT vs REJECT |
|---|---:|---:|---:|
| Logístico | 16.878 | 0.880 | 0.000 |
| Oscilatorio | 19.430 | 7.932 | 1.152 |
| Abrupto | 3.322 | 2.627 | 0.000 |

Las dos últimas columnas utilizan comparaciones emparejadas por trayectoria.

Número de pares utilizados:

| Régimen | THROTTLE vs THROTTLE | REJECT vs REJECT |
|---|---:|---:|
| Logístico | 499/500 | 500/500 |
| Oscilatorio | 500/500 | 500/500 |
| Abrupto | 279/500 | 500/500 |

La métrica histórica multi-régimen utiliza diferencias entre medias de eventos detectados.

No debe identificarse automáticamente con una diferencia media emparejada.

Los resultados muestran ventajas temporales condicionadas al escenario y a los eventos observados.

No establecen superioridad universal del validador dinámico.

### 6.3. Sensibilidad paramétrica

| Configuración | Cantidad |
|---|---:|
| Combinaciones de pesos | 231 |
| Combinaciones de umbrales ensayadas | 42 |
| Umbrales con pares calculables | 30 |
| Umbrales sin pares calculables | 12 |
| Tamaños de historial | 7 |
| Total de configuraciones ensayadas | 280 |

Se utilizan 400 trayectorias por configuración.

La anticipación histórica media en el barrido de pesos se encuentra entre 14.992424 y 17.000000 pasos para los resultados devueltos.

En los 30 pares de umbrales con anticipación calculable, las medias se encuentran entre 16.869347 y 17.015000 pasos.

Los tamaños de historial 3, 5, 10, 15, 20, 30 y 50 produjeron resultados idénticos en el escenario ensayado:

- 398 pares de eventos por configuración.
- 2 trayectorias sin pares.
- Anticipación media: 16.869347 pasos.

Estas observaciones no establecen independencia universal respecto al historial, los pesos o los umbrales.

## 7. Organización del repositorio

| Archivo | Función |
|---|---|
| validator.py | Implementación de referencia |
| test_validator.py | Pruebas originales |
| test_validator_extended.py | Pruebas extendidas |
| test_validator_rt01.py | Pruebas de regresión RT01 |
| benchmark_stochastic.py | Benchmark estocástico |
| benchmark_regimes.py | Benchmark multi-régimen |
| sensitivity_analysis.py | Sensibilidad paramétrica |
| generate_report.py | Informe experimental |
| run_rt071.py | Controlador de revalidación |
| requirements.txt | Dependencias declaradas |
| DOCUMENTO_MAESTRO_PIRAMIDE_PARABOLA.md | Fundamentación del corpus |
| CONSTITUCION_UNITARIA.md | Marco constitucional |
| CASE_STUDY.md | Caso de estudio |
| INTEGRATION.md | Directrices de integración |
| prompt_template.md | Plantilla de instrucciones |
| STATUS.md | Estado técnico y científico |
| CHANGELOG.md | Historial de cambios |
| RT01_VALIDATOR.zip | Paquete histórico de restauración |
| LICENSE | Licencia MIT |

### Integración continua

- `.github/workflows/tests.yml`: pruebas generales.
- `.github/workflows/rt071-experimental.yml`: revalidación experimental.
- `.github/workflows/rt01-install.yml`: procedimiento histórico de instalación RT01.

Los procedimientos históricos de instalación no forman parte de la ejecución ordinaria del validador.

## 8. Limitaciones y problemas abiertos

- Las trayectorias experimentales son sintéticas.
- La medición efectiva de L, S, I y B depende del sistema externo.
- Los pesos y umbrales no son constantes universales.
- La anticipación depende del escenario y de la categoría de decisión.
- Las trayectorias sin pares requieren interpretación diferenciada.
- La robustez adversarial exhaustiva no ha sido establecida.
- La cobertura porcentual del código no ha sido medida.
- La estabilidad matemática global no ha sido demostrada.
- La equivalencia exhaustiva entre v1.2.0 y v1.2.1 permanece abierta.
- La reproducibilidad experimental entre plataformas distintas requiere evaluación adicional.
- La validación independiente sobre agentes reales permanece pendiente.
- La preparación para producción no ha sido establecida.

## 9. Relación con la investigación TRCG

El Código Viajer mantiene su identidad como investigación independiente.

La convergencia con la TRCG constituye un programa de investigación separado.

Los resultados de este repositorio no demuestran una equivalencia global entre ambas investigaciones ni la validez física de la TRCG.

Se mantienen los criterios de gobernanza del programa conjunto:

- Nivel II retenido.
- Nivel III abierto.
- Lambda reservado al cuarto factor.
- Episodio 44 congelado.
- Versiones experimentales v1.6 y v1.7 aisladas.
- Sin reescalados post hoc.

La convergencia debe constituir una conclusión demostrada y no una condición impuesta.

## 10. Documentación relacionada

- [Estado del proyecto](./STATUS.md)
- [Historial de cambios](./CHANGELOG.md)
- [Documento Maestro Pirámide-Parábola](./DOCUMENTO_MAESTRO_PIRAMIDE_PARABOLA.md)
- [Constitución Unitaria](./CONSTITUCION_UNITARIA.md)
- [Directrices de integración](./INTEGRATION.md)
- [Caso de estudio](./CASE_STUDY.md)
- [Repositorio conjunto](https://github.com/javier-viajer/trgc-codigo-viajer-spec)

## 11. Autoría y licencia

Copyright (c) 2026 Francisco Javier Sánchez Sánchez (Javier Viajer).

Distribuido bajo [Licencia MIT](./LICENSE).

- Web: https://musicalcodes.es
- Patreon: https://www.patreon.com/c/JavierViajer
- GitHub: https://github.com/javier-viajer

---

Código Viajer constituye una propuesta experimental de gobernanza preventiva basada en la evolución de los estados, con resultados técnicos reproducibles dentro de un alcance explícitamente delimitado.



















