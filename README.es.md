# ARA 1938 — Planificador de Rescate de Alimentos

[English](README.md) · [Português](README.pt-BR.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="ARA 1938 logo">

**Sobras en la cesta, cena en la mesa.**

![print](assets/print.png)

## Qué hace

Planificador local de rescate de sobras y recortes: ordena lo que tienes por urgencia, combina tipos de alimento con recetas de rescate (arroz frito, sopa, frittata, pesto, croutons y más), suma los gramos rescatados y marca lo vencido para desechar.

- Fila de urgencia por días restantes, con estado urgente / ok / desechar.
- Combinación de recetas por tipo de alimento, asignando cada sobra a su mejor plato de rescate.
- Total de gramos rescatados para que la reducción de desperdicio sea visible, no adivinada.

## Demo (sin conexión, determinista)

```console
$ ./bin/ara1938 demo
ARA 1938 — Food Waste Rescue Planner (demo, 2026-12-18)
- Old fish              200 g  discard  protein · 200 g · -1 day(s) left
- Wilting spinach       180 g  urgent   veg · 180 g · 0 day(s) left
- Roast chicken         450 g  urgent   protein · 450 g · 1 day(s) left
- Yogurt                250 g  urgent   dairy · 250 g · 1 day(s) left
- Cooked rice           600 g  ok_status grain · 600 g · 2 day(s) left
- Herb stems             60 g  ok_status herb · 60 g · 2 day(s) left
- Stale bread           300 g  ok_status bread · 300 g · 3 day(s) left
Recipe: Chicken fried rice <- Wilting spinach, Roast chicken, Cooked rice
Recipe: Frittata <- Yogurt
Recipe: Bread pudding <- Stale bread
Recipe: Herb pesto <- Herb stems
1840 g rescued · 3 urgent · 1 to discard
Note: never rescue food that smells off or is slimy/moldy; when in doubt, throw it out.
```

## Entrada de ejemplo

`exemplo/leftovers.json`:

```json
{
  "leftovers": [
    {
      "name": "Roast vegetables",
      "kind": "veg",
      "grams": 350,
      "days_left": 1
    },
    {
      "name": "Cooked pasta",
      "kind": "grain",
      "grams": 400,
      "days_left": 2
    },
    {
      "name": "Milk",
      "kind": "dairy",
      "grams": 300,
      "days_left": 0
    }
  ]
}
```

## Gráfico generado por el propio código

![grafico](assets/grafico.svg)

## Cómo ejecutarlo

```sh
./bin/ara1938 demo
./bin/ara1938 rescue exemplo/leftovers.json
./bin/ara1938 grafico assets/grafico.svg
./bin/ara1938 serve   # http://127.0.0.1:19380
make check
```

## API local

| Ruta | Descripción |
|---|---|
| `GET /` | Interfaz web trilingüe (EN/PT/ES) |
| `GET /api/health` | JSON de estado |
| `GET /api/demo` | JSON de la demo determinista |
| `POST /api/rescue` | Ejecuta el planificador con tu JSON |

## Pruebas

La suite de pruebas cubre el núcleo, la interfaz trilingüe (diccionarios EN/PT/ES con las mismas claves, selector de idioma guardado en `localStorage`, inglés por defecto) y los tres README enlazados entre sí.

## Privacidad

Todo se ejecuta localmente, solo en `127.0.0.1`. Sin cuentas, sin telemetría, sin red externa, sin dependencias más allá de la biblioteca estándar. Tus datos nunca salen de tu máquina.

## Límites honestos

Nota de seguridad alimentaria: los días restantes son tus estimaciones. Nunca rescates comida con olor raro, viscosa, con moho (más allá de las reglas de recorte de quesos duros) o que estuvo demasiado tiempo fuera de la nevera: ante la duda, deséchala y sigue las indicaciones oficiales de seguridad alimentaria. Esta herramienta no sustituye el consejo profesional u oficial.

## Licencia

MIT © 2026 allyxzs. Consulta [LICENSE](LICENSE).
