"""ARA 293 — Hospitalidade & Acolhida: núcleo de pareamento e jornada.

Receber pessoas novas em grupos e eventos: pareia cada pessoa nova com um
anfitrião (interesses e idioma em comum, respeitando a capacidade) e monta a
jornada da acolhida — antes, chegada, durante e depois. Tudo local.
"""
from __future__ import annotations


def mascarar_contato(contato):
    if not contato:
        return "—"
    c = str(contato).strip()
    if "@" in c:
        usuario, dominio = c.split("@", 1)
        return f"{usuario[:1]}***@{dominio}"
    digitos = "".join(ch for ch in c if ch.isdigit())
    return f"***{digitos[-4:]}" if len(digitos) >= 4 else "***"


def mascarar_segredo(segredo):
    if not segredo:
        return None
    s = str(segredo)
    return "****" if len(s) <= 4 else f"{s[:2]}****{s[-2:]}"


def _afinidade(novato, anfitriao):
    comuns = sorted(set(novato.get("interesses", [])) & set(anfitriao.get("interesses", [])))
    idioma_ok = novato.get("idioma", "pt") in anfitriao.get("idiomas", ["pt"])
    return len(comuns) * 2 + (3 if idioma_ok else 0), comuns, idioma_ok


def validar(entrada):
    erros = []
    if not str(entrada.get("evento", {}).get("nome", "")).strip():
        erros.append("evento.nome é obrigatório")
    if not entrada.get("anfitrioes"):
        erros.append("anfitrioes não pode ser vazio")
    if not entrada.get("novatos"):
        erros.append("novatos não pode ser vazio")
    for a in entrada.get("anfitrioes", []):
        if int(a.get("capacidade", 0)) < 1:
            erros.append(f"capacidade inválida para {a.get('nome')}")
    return erros


JORNADA = [
    ("antes", "Mensagem de boas-vindas com ponto de encontro e nome do anfitrião"),
    ("chegada", "Anfitrião recebe na porta, apresenta o espaço e duas pessoas"),
    ("durante", "Rodada de apresentação leve e acompanhamento nas atividades"),
    ("depois", "Agradecer a vinda e convidar para o próximo encontro"),
]


def analisar(entrada):
    erros = validar(entrada)
    if erros:
        raise ValueError("; ".join(erros))
    anfitrioes = [dict(a, _carga=0, _novatos=[]) for a in entrada["anfitrioes"]]
    pareamentos, sem_anfitriao = [], []
    # Ordem determinística: quem tem menos opções boas primeiro.
    novatos = sorted(entrada["novatos"], key=lambda n: n["nome"])
    for novato in novatos:
        candidatos = []
        for a in anfitrioes:
            if a["_carga"] >= int(a["capacidade"]):
                continue
            pontos, comuns, idioma_ok = _afinidade(novato, a)
            candidatos.append((pontos, -a["_carga"], a, comuns, idioma_ok))
        if not candidatos:
            sem_anfitriao.append(novato["nome"])
            continue
        candidatos.sort(key=lambda c: (c[0], c[1]), reverse=True)
        pontos, _, anfitriao, comuns, idioma_ok = candidatos[0]
        anfitriao["_carga"] += 1
        anfitriao["_novatos"].append(novato["nome"])
        pareamentos.append({
            "novato": novato["nome"],
            "anfitriao": anfitriao["nome"],
            "afinidade": pontos,
            "interessesComuns": comuns,
            "idiomaOk": idioma_ok,
            "contato": mascarar_contato(novato.get("contato")),
        })

    total = len(novatos)
    cobertura = round(len(pareamentos) / total * 100) if total else 0
    afinidade_media = (round(sum(p["afinidade"] for p in pareamentos) / len(pareamentos), 1)
                       if pareamentos else 0)
    capacidade_total = sum(int(a["capacidade"]) for a in anfitrioes)
    alertas = []
    for nome in sem_anfitriao:
        alertas.append(f"{nome} ficou sem anfitrião: recrute mais anfitriões ou amplie a capacidade.")
    for p in pareamentos:
        if not p["idiomaOk"]:
            alertas.append(f"{p['novato']} pareado sem idioma em comum com {p['anfitriao']}: considere um apoio de tradução.")
        if p["afinidade"] <= 3:
            alertas.append(f"Afinidade baixa para {p['novato']}: apresente também a outra pessoa do grupo.")
    for a in anfitrioes:
        if a["_carga"] >= int(a["capacidade"]):
            alertas.append(f"{a['nome']} está na capacidade máxima ({a['capacidade']}).")

    return {
        "evento": entrada["evento"]["nome"],
        "dataHora": entrada["evento"].get("dataHora", ""),
        "novatos": total,
        "acolhidos": len(pareamentos),
        "cobertura": cobertura,
        "afinidadeMedia": afinidade_media,
        "capacidadeTotal": capacidade_total,
        "capacidadeUsada": round(len(pareamentos) / capacidade_total * 100) if capacidade_total else 0,
        "pareamentos": pareamentos,
        "semAnfitriao": sem_anfitriao,
        "anfitrioes": [{"nome": a["nome"], "capacidade": int(a["capacidade"]),
                        "carga": a["_carga"], "novatos": a["_novatos"],
                        "interesses": a.get("interesses", [])} for a in anfitrioes],
        "jornada": [{"etapa": e, "tarefa": t} for e, t in JORNADA],
        "alertas": alertas,
        "tokenMascarado": mascarar_segredo(entrada.get("token")),
    }


ENTRADA_DEMO = {
    "evento": {"nome": "Encontro de boas-vindas — Fotografia de Rua", "dataHora": "2026-12-20T10:00"},
    "anfitrioes": [
        {"nome": "Camila", "capacidade": 3, "interesses": ["retrato", "filme", "arquitetura"], "idiomas": ["pt", "en"]},
        {"nome": "Diego", "capacidade": 2, "interesses": ["rua", "preto e branco"], "idiomas": ["pt", "es"]},
        {"nome": "Fernanda", "capacidade": 3, "interesses": ["natureza", "retrato", "viagem"], "idiomas": ["pt"]},
        {"nome": "Otávio", "capacidade": 2, "interesses": ["arquitetura", "noite"], "idiomas": ["pt", "en"]},
    ],
    "novatos": [
        {"nome": "Ana", "interesses": ["retrato", "filme"], "idioma": "pt", "contato": "ana@exemplo.org"},
        {"nome": "Bruno", "interesses": ["rua"], "idioma": "es"},
        {"nome": "Clara", "interesses": ["natureza", "viagem"], "idioma": "pt"},
        {"nome": "Daniel", "interesses": ["noite", "arquitetura"], "idioma": "en"},
        {"nome": "Elisa", "interesses": ["retrato"], "idioma": "pt"},
        {"nome": "Felipe", "interesses": ["preto e branco", "rua"], "idioma": "pt", "contato": "+55 11 90000-5678"},
        {"nome": "Gabi", "interesses": ["viagem"], "idioma": "pt"},
        {"nome": "Heitor", "interesses": ["filme"], "idioma": "en"},
        {"nome": "Iris", "interesses": ["natureza"], "idioma": "pt"},
    ],
    "token": "convite-acolhida-demo-293",
}


def demo():
    return analisar(ENTRADA_DEMO)


def texto_demo(a):
    linhas = [
        f"ARA 293 · Hospitalidade & Acolhida — {a['evento']}",
        f"Pessoas novas acolhidas: {a['acolhidos']}/{a['novatos']} (cobertura {a['cobertura']}%) · afinidade média {a['afinidadeMedia']}",
        f"Capacidade dos anfitriões: {a['acolhidos']}/{a['capacidadeTotal']} ({a['capacidadeUsada']}%)",
        "Pareamentos:",
    ]
    for p in a["pareamentos"]:
        comuns = ", ".join(p["interessesComuns"]) or "—"
        linhas.append(f"  {p['novato']} → {p['anfitriao']} (afinidade {p['afinidade']}; em comum: {comuns}; contato {p['contato']})")
    if a["semAnfitriao"]:
        linhas.append(f"Sem anfitrião: {', '.join(a['semAnfitriao'])}")
    linhas.append("Jornada da pessoa nova:")
    for j in a["jornada"]:
        linhas.append(f"  {j['etapa']}: {j['tarefa']}")
    for alerta in a["alertas"]:
        linhas.append(f"  ⚠ {alerta}")
    if a["tokenMascarado"]:
        linhas.append(f"Token do convite (mascarado): {a['tokenMascarado']}")
    return "\n".join(linhas)


def grafico_svg():
    a = demo()
    barras = [("Cobertura de acolhida", a["cobertura"]),
              ("Capacidade usada", a["capacidadeUsada"]),
              ("Afinidade média (×10)", min(100, round(a["afinidadeMedia"] * 10)))]
    partes = []
    for i, (rotulo, valor) in enumerate(barras):
        y = 78 + i * 68
        w = round(valor / 100 * 430)
        partes.append(
            f'<text x="196" y="{y + 22}" fill="#f7e8d8" font-size="15" text-anchor="end" font-family="sans-serif">{rotulo}</text>'
            f'<rect x="210" y="{y}" width="430" height="30" rx="15" fill="#3a1420"/>'
            f'<rect x="210" y="{y}" width="{w}" height="30" rx="15" fill="url(#g)"/>'
            f'<text x="{222 + w}" y="{y + 22}" fill="#f2c078" font-size="16" font-weight="bold" font-family="sans-serif">{valor}</text>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="720" height="300" viewBox="0 0 720 300">\n'
            '<defs><linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="#8e2440"/>'
            '<stop offset="1" stop-color="#e8a33d"/></linearGradient></defs>\n'
            '<rect width="720" height="300" rx="24" fill="#170a10"/>\n'
            '<text x="36" y="44" fill="#fdf3e7" font-size="21" font-weight="bold" font-family="sans-serif">'
            'ARA 293 · Hospitalidade &amp; Acolhida — demo</text>\n'
            + "\n".join(partes) +
            f'\n<text x="36" y="278" fill="#d9b48f" font-size="13" font-family="sans-serif">'
            f'{a["acolhidos"]}/{a["novatos"]} pessoas novas acolhidas · afinidade média {a["afinidadeMedia"]}</text>\n</svg>\n')
