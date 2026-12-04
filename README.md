# Port-Workflows

testing port actions

## Módulo de descuentos (`descuentos`)

Aplica un porcentaje de descuento a un precio y devuelve el importe final como `Decimal` con dos decimales (redondeo `ROUND_HALF_UP`).

### Instalar pytest

```bash
pip install pytest
```

### Ejemplo de uso

```python
from decimal import Decimal
from descuentos import aplicar_descuento

precio_final = aplicar_descuento(200, 15)
print(precio_final)  # Decimal('170.00')
```

### Ejecutar las pruebas

Desde la raíz del repositorio:

```bash
pytest
```