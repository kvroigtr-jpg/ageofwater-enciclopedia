# Cómo contribuir

## Sin programar

[Abre un aviso](../../issues/new/choose) e indica qué dato falla, cuál es el correcto y cómo lo sabes. Una captura del juego vale como prueba.

Lo que más falta hace: recetas completas, estadísticas actuales de armas de nivel I a V, energía de los cascos, y precios de los comerciantes numerados y del Taller del Sur.

## Editando los datos

1. Haz un *fork* y edita el archivo adecuado de `data/`. Hay un registro por línea.
2. Genera la web. Solo necesitas Python 3.8 o superior:

   ```
   python3 scripts/build.py
   ```

   Si citas una fuente, material o punto que no existe, el programa se detiene y te dice cuál.
3. Abre `index.html`, comprueba el cambio y envía el *pull request* con los archivos generados.

No edites a mano `index.html` ni `docs/provenance.md`: se sobrescriben.

## Formato

Una afirmación siempre lleva texto, fiabilidad y fuente:

```json
["Los cuatro talleres cardinales venden tela.", "O", "n1216"]
```

La fiabilidad es `O` oficial, `C` comunidad, `A` antigua, `X` aproximado o `P` pendiente. La fuente es una clave de `data/sources.json`; si es nueva, añádela ahí con título, fecha, fiabilidad y enlace.

| Para cambiar | Archivo |
|---|---|
| Materiales y cómo conseguirlos | `materials.json` |
| Precios: `[material, corchos, 1 si está a la venta]` | `traders.json` |
| Puntos del mapa: `x` e `y` van de 0 a 1 | `locations.json` |
| Estadísticas: `[valor, fiabilidad, fuente, valor anterior]` | `ships.json`, `weapons.json` |
| Consumo y producción de energía | `engines.json` |
| Recetas: `part` es `true` si está incompleta | `crafting.json` |

## Reglas

- No inventes ni redondees. Si no lo sabes, déjalo como pendiente.
- Si dos fuentes se contradicen, apúntalo en `conflicts.json` en vez de borrar una.
- No copies textos enteros de otras guías: resume y enlaza.
