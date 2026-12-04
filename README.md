# Port-Workflows

Este repositorio incluye flujos de Port y el módulo **wishlist-limit** para aplicar el límite de productos en listas de deseos del servicio wish-list.

## Módulo `wishlist-limit`

Regla de negocio: como máximo **50 productos por lista** (configurable). Protege rendimiento y experiencia del cliente.

### Requisitos

- Python 3.9 o superior
- Solo librería estándar en runtime

### Instalación (desarrollo)

```bash
pip install -e ".[dev]"
```

### Uso

```python
from wishlist_limit import (
    can_add_product,
    ensure_can_add_product,
    get_wishlist_limit,
    WishlistLimitExceededError,
)

limit = get_wishlist_limit()  # 50 por defecto

if can_add_product(current_count=49, limit=limit):
    # agregar producto
    ...

try:
    ensure_can_add_product(current_count=50, limit=limit)
except WishlistLimitExceededError as exc:
    # "La lista de deseos alcanzó el límite de 50 productos"
    handle_limit(exc)
```

`ensure_can_add_product` sin el argumento `limit` usa el valor de la variable de entorno en tiempo de ejecución.

### Variable de entorno

| Variable | Descripción | Valor por defecto |
|----------|-------------|-------------------|
| `WISHLIST_MAX_ITEMS` | Máximo de productos por lista. Debe ser un entero mayor que 0 (sin decimales ni texto). | `50` |

Valores inválidos (`0`, negativos, texto, decimales o cadena vacía) provocan `InvalidWishlistLimitError` al llamar `get_wishlist_limit()` o al usar `ensure_can_add_product` sin `limit` explícito.

La configuración se lee en cada llamada a `get_wishlist_limit()`, no al importar el módulo.

**Concurrencia:** quien invoque estas funciones debe pasar un `current_count` actualizado; el módulo no persiste estado.

**Límite reducido:** si el límite baja en producción, las listas que ya lo superan no se recortan automáticamente (comportamiento futuro).

### Pruebas

```bash
pytest
```

Desde la raíz del repositorio, con dependencias de desarrollo instaladas.