# Enciclopedia de Age of Water

Guía interactiva en español de **Age of Water**, pensada para tenerla abierta mientras juegas. Dice dónde conseguir cada material, qué vende cada comerciante, dónde abordar cada barco y cuánta energía gasta cada módulo. **Cada dato indica de dónde sale y si sigue vigente.**

![Pantalla de inicio con buscador y carta náutica](assets/images/screenshots/inicio.webp)

**[Abrir la enciclopedia](https://kvroigtr-jpg.github.io/ageofwater-enciclopedia/)** · [Read this in English](README.en.md)

## Usarla

Entra en **[kvroigtr-jpg.github.io/ageofwater-enciclopedia/](https://kvroigtr-jpg.github.io/ageofwater-enciclopedia/)**. Es gratis y no pide cuenta.

Para usarla sin conexión, descarga [`index.html`](index.html) (3 MB) y ábrelo con doble clic en Chrome o Edge.

- **Materiales:** busca uno y su ficha dice dónde sale, quién lo vende y quién lo paga mejor. Filtra por dragado, combate, comercio y más.
- **Comerciantes:** el filtro **Que venda** muestra quién tiene un material concreto.
- **Barcos y armas:** elige el rango en las pestañas y añade hasta cuatro al comparador.
- **Buscador:** pulsa `/` para buscar en español o en inglés.
- **Mapa:** elige qué puntos ver, amplía con la rueda o escribe una casilla (`I6`) o un nombre (`Motel`, `Burdock`).
- **Tus datos:** favoritos, notas y progreso se guardan solo en tu navegador. Puedes copiarlos desde **Mis datos**.

## Qué incluye

| Sección | Contenido |
|---|---|
| Mapa | 401 puntos con filtros: dragado, comerciantes, flotas, jefes y zonas a pie |
| Materiales | 48 fichas: dónde se consiguen, quién los vende y quién los paga mejor |
| Comerciantes | 36, con ubicación. 17 tienen precios documentados |
| Barcos | 54 cascos con estadísticas, puntos de abordaje y comparador |
| Armas | 48, con impacto y explosión por separado |
| Energía | Consumos tras la actualización del 16/12/2026 y calculadora |
| Fabricación | Recetas documentadas, calculadora y recetas propias |
| Otras | Once guías de farmeo, tripulación, misiones y consejos |

| | |
|---|---|
| ![Mapa con marcadores](assets/images/screenshots/mapa.webp) | ![Fichas de barcos de rango V](assets/images/screenshots/barcos.webp) |

## Hasta qué punto fiarse

| Color | Nivel | Significa |
|---|---|---|
| Turquesa | Oficial | Nota de parche o respuesta del desarrollador |
| Azul | Comunidad | Wiki, mapa o hilos de 2025 en adelante |
| Naranja | Antigua | Anterior a los rebalanceos de 2025; solo orientativa |
| Amarillo | Aproximado | Calculado o estimado |
| Gris | Pendiente | Ninguna fuente lo confirma |

Última revisión: **24 de diciembre de 2026**, versión 1.0.229 del juego.

**Lo que falta:** recetas completas, estadísticas actuales de las armas de nivel I a V, energía de casi todos los cascos y tamaño de cubierta. La lista entera está en [la investigación](docs/research.md#datos-sin-verificar).

## De dónde sale la información

- [**Procedencia dato a dato**](docs/provenance.md): cada afirmación con su enlace y su fecha.
- [**Investigación**](docs/research.md): tablas, contradicciones entre fuentes y cómo se resolvieron.
- [**Metodología**](docs/research-methodology.md) y [**sistema de verificación**](docs/data-verification.md).
- [**Créditos y licencias**](docs/credits.md): quién hizo el trabajo original.

| Categoría | Fuente principal |
|---|---|
| Barcos | [Wiki: Hulls](https://ageofwater.fandom.com/wiki/Hulls) y [notas oficiales](https://steamcommunity.com/app/2695490/allnews/) |
| Armas, energía y blindajes | [Notas oficiales](https://steamcommunity.com/app/2695490/allnews/) y [wiki: Weapons](https://ageofwater.fandom.com/wiki/Category:Weapons) |
| Comerciantes | [Wiki: Traders](https://ageofwater.fandom.com/wiki/Traders) y nota del 16/12/2026 |
| Mapa, flotas y botín | [Mapa interactivo de FordeD](https://forded.github.io/ageofwater-map.github.io/) |
| Zonas a pie | [Guía de Sub-Human](https://steamcommunity.com/sharedfiles/filedetails/?id=3419277736) |
| Tácticas y existencias | Hilos de [Steam Community](https://steamcommunity.com/app/2695490/discussions/) |

Sin el trabajo de FordeD y de los editores de la wiki, esta guía no existiría. La [página oficial](https://ageofwater.net/en/) solo ofrece una presentación, y Reddit no se pudo consultar.

## Corregir o ampliar un dato

¿Has visto un precio, una receta o una casilla distinta? [Abre un aviso](../../issues/new/choose) con una captura. No necesitas saber programar.

Para editarlo tú, sigue [CONTRIBUTING.md](CONTRIBUTING.md).

## Organización

```
index.html          La web terminada
data/               Datos en JSON, un registro por línea
src/app.html        Diseño y código, sin datos
assets/             Imágenes y tipografías
scripts/build.py    Valida los datos y genera index.html
docs/               Investigación, procedencia, créditos y próximos pasos
licenses/           Licencias de terceros
.github/            Publicación automática y formularios
```

## Aviso

Proyecto comunitario independiente, sin afiliación ni respaldo oficial de Three Whales Studio o Gaijin. Age of Water, su arte y sus marcas pertenecen a sus propietarios.
