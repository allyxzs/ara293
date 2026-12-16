# ARA 293 · Hospitalidade & Acolhida

![Demo do ARA 293](assets/demo.gif)

<img src="assets/logo.svg" width="84" alt="Logo do ARA 293">

**Receber pessoas novas em grupos e eventos, com anfitriões de verdade.**

O ARA 293 pareia cada pessoa nova com um anfitrião da casa — por interesses e
idioma em comum, respeitando a capacidade de cada um — e monta a **jornada da
acolhida** em quatro etapas: antes, chegada, durante e depois. Cobertura,
afinidade média, carga por anfitrião e alertas (quem ficou sem anfitrião,
pareamento sem idioma em comum, anfitrião na capacidade máxima) saem na hora.
Tudo local e privado: `127.0.0.1:2930`, sem rede externa, só biblioteca
padrão do Python.

![Print da interface](assets/print.png)

![Gráfico da demo](assets/grafico.svg)

## O que ele faz

- **Pareamento determinístico**: afinidade = 2 pontos por interesse em comum +
  3 por idioma em comum; desempate por menor carga do anfitrião.
- **Jornada da pessoa nova**: mensagem de boas-vindas, recepção na porta,
  acompanhamento durante e agradecimento/convite depois.
- **Alertas honestos**: sem anfitrião, sem idioma em comum, afinidade baixa,
  capacidade máxima.
- **Privacidade**: contatos e tokens sempre mascarados na saída.

## Exemplo conferido (demo determinística)

```console
$ ./bin/ara293 demo
ARA 293 · Hospitalidade & Acolhida — Encontro de boas-vindas — Fotografia de Rua
Pessoas novas acolhidas: 9/9 (cobertura 100%) · afinidade média 5.9
Capacidade dos anfitriões: 9/10 (90%)
Pareamentos:
  Ana → Camila (afinidade 7; em comum: filme, retrato; contato a***@exemplo.org)
  Bruno → Diego (afinidade 5; em comum: rua; contato —)
  Clara → Fernanda (afinidade 7; em comum: natureza, viagem; contato —)
  Daniel → Otávio (afinidade 7; em comum: arquitetura, noite; contato —)
  Elisa → Camila (afinidade 5; em comum: retrato; contato —)
  Felipe → Diego (afinidade 7; em comum: preto e branco, rua; contato ***5678)
  Gabi → Fernanda (afinidade 5; em comum: viagem; contato —)
  Heitor → Camila (afinidade 5; em comum: filme; contato —)
  Iris → Fernanda (afinidade 5; em comum: natureza; contato —)
```

## Como rodar

Requer Python 3.10+, zero dependências.

```bash
./bin/ara293 demo
./bin/ara293 analisar exemplo/acolhida.json
./bin/ara293 grafico > assets/grafico.svg
./bin/ara293 serve            # http://127.0.0.1:2930
make check                    # testes + diff do gráfico
```

## API JSON (local)

- `GET /api/health` → `{"ok":true,"agente":"ara293","porta":2930}`
- `GET /api/demo` → análise da demo
- `POST /api/analisar` → corpo no formato de `exemplo/acolhida.json`

## Testes

`python3 -m unittest discover -s tests` — pareamento, capacidade, jornada,
mascaramento, gráfico determinístico e servidor.

## Privacidade e licença

Local/privado por desenho: nenhum dado sai da máquina; mensagens de
boas-vindas são enviadas por você, nos seus canais. Licença MIT —
Copyright (c) 2026 allyxzs.
