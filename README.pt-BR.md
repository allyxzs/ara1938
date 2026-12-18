# ARA 1938 — Planejador de Resgate de Alimentos

[English](README.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="ARA 1938 logo">

**Sobras na cesta, jantar na mesa.**

![print](assets/print.png)

## O que faz

Planejador local de resgate de sobras e aparas: ordena o que você tem por urgência, combina tipos de alimento com receitas de resgate (arroz frito, sopa, fritada, pesto, croutons e mais), soma os gramas resgatados e sinaliza o que passou do dia para descarte.

- Fila de urgência por dias restantes, com status urgente / ok / descartar.
- Combinação de receitas por tipo de alimento, atribuindo cada sobra ao seu melhor prato de resgate.
- Total de gramas resgatados para a redução de desperdício ficar visível, não chutada.

## Demo (offline, determinística)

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

## Entrada de exemplo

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

## Gráfico gerado pelo próprio código

![grafico](assets/grafico.svg)

## Como rodar

```sh
./bin/ara1938 demo
./bin/ara1938 rescue exemplo/leftovers.json
./bin/ara1938 grafico assets/grafico.svg
./bin/ara1938 serve   # http://127.0.0.1:19380
make check
```

## API local

| Rota | Descrição |
|---|---|
| `GET /` | Interface web trilíngue (EN/PT/ES) |
| `GET /api/health` | JSON de saúde |
| `GET /api/demo` | JSON da demo determinística |
| `POST /api/rescue` | Roda o planejador no seu JSON |

## Testes

A suíte de testes cobre o núcleo, a interface trilíngue (dicionários EN/PT/ES com as mesmas chaves, seletor de idioma salvo em `localStorage`, inglês por padrão) e os três READMEs linkados entre si.

## Privacidade

Tudo roda localmente, só em `127.0.0.1`. Sem contas, sem telemetria, sem rede externa, sem dependências além da biblioteca padrão. Seus dados nunca saem da sua máquina.

## Limites honestos

Nota de segurança alimentar: os dias restantes são suas estimativas. Nunca resgate comida com cheiro estranho, viscosa, mofada (além das regras de apara de queijos duros) ou que ficou tempo demais fora da geladeira — na dúvida, descarte e siga as orientações oficiais de segurança alimentar. Esta ferramenta não substitui orientação profissional ou oficial.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
