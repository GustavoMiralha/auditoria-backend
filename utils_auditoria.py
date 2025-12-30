def aplicar_regra_eliminatoria(transcricao, regra):
    texto = transcricao.lower()
    for palavra in regra["palavras_chave"]:
        if palavra in texto:
            return True
    return False


def calcular_score(alerta, regras_alerta):
    score = regras_alerta["peso_total"]
    inconsistencias = []

    # MOCK — futuramente IA decide falhas
    for item in regras_alerta["itens"]:
        if item["codigo"] not in ["ID", "PLACA"]:
            score -= item["peso"]
            inconsistencias.append(item["descricao"])

    return max(score, 0), inconsistencias
