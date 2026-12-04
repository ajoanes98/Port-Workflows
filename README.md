# Port-Workflows

testing port actions

## Módulo de costo de envío por peso (`shipping`)

Servicio **shipping** (Other / Healthy / prioridad baja): cálculo del costo según el peso del paquete en kilogramos. La moneda se trata como unidad genérica (confirmar con negocio). No hay límite de peso máximo documentado en negocio; la función acepta cualquier peso positivo.

### Estructura

| Ruta | Descripción |
|------|-------------|
| `shipping/costo_envio.py` | Función `calcular_costo_envio` y constantes de tarifa |
| `tests/test_costo_envio.py` | Pruebas con pytest |

### Instalación de pytest

Desde la raíz del repositorio:

```bash
python3 -m pip install -r requirements-dev.txt
```

Solo se requiere la librería estándar de Python para el módulo; `pytest` es dependencia de desarrollo para las pruebas.

### Ejemplo de uso

```python
from decimal import Decimal
from shipping.costo_envio import calcular_costo_envio

print(calcular_costo_envio(0.5))   # Decimal('5.00')
print(calcular_costo_envio(1.1))   # Decimal('7.50')
print(calcular_costo_envio(10))    # Decimal('27.50')
```

Regla: hasta 1 kg → 5.00; por cada kg adicional sobre 1 kg (ceil) → +2.50.

### Ejecutar pruebas

```bash
pytest
```

Desde la raíz del repositorio, con el entorno que tenga instalado `pytest`.