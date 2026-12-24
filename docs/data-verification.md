# Verificación de los datos

## Niveles

| Código | Nivel | Requisito |
|---|---|---|
| `O` | Oficial | Nota de parche o respuesta del desarrollador |
| `C` | Comunidad | Wiki, mapa o hilo de 2025 en adelante |
| `A` | Antigua | Anterior a los rebalanceos de 2025 |
| `X` | Aproximado | Calculado o estimado, con la cuenta indicada |
| `P` | Pendiente | Nadie lo ha confirmado |

## Recorrido de una aportación

1. Alguien abre un aviso. Recibe la etiqueta `pendiente-de-verificar`.
2. Se contrasta con una captura, otra fuente o el propio juego.
3. Entra en `data/` con el nivel que le corresponde, mediante *pull request*.
4. La comprobación automática valida los datos antes de publicar.

Nada pasa de un aviso a la web de forma automática. Además, `scripts/build.py` rechaza cualquier dato marcado como oficial cuya fuente no lo sea, y cualquier fuente que no exista.

## Si dos fuentes se contradicen

Se conservan ambas en `data/conflicts.json`, con fechas. Prevalece la nota oficial más reciente y se explica qué queda por confirmar.
