REGRAS = {

    # ======================================================
    # REGRA ELIMINATÓRIA GLOBAL (VALE PARA TODOS OS SETORES)
    # ======================================================
    "REGRA_ELIMINATORIA": {
        "codigo": "VALIDACAO_0_2",
        "descricao": "Informação da viagem repassada antes da validação da senha de segurança",
        "zera": True,
        "palavras_chave": [
            "parada", "desvio", "posição", "rota",
            "alerta", "violação", "risco",
            "sinistro", "local", "trajeto"
        ]
    },

    # ======================================================
    # SETOR: BBM
    # ======================================================
    "BBM": {
        "Contato com Motorista": {

            "Parada Indevida": {
                "peso_total": 10.0,
                "criterios": [
                    {"codigo": "IDENTIFICACAO", "peso": 1.0},
                    {"codigo": "PLACA", "peso": 0.5},
                    {"codigo": "POSTURA", "peso": 2.0},
                    {"codigo": "CLAREZA", "peso": 2.0},
                    {"codigo": "ORIENTACAO", "peso": 2.5},
                    {"codigo": "ENTENDIMENTO", "peso": 2.0}
                ]
            },

            "Desvio de Rota": {
                "peso_total": 10.0,
                "criterios": [
                    {"codigo": "IDENTIFICACAO", "peso": 1.0},
                    {"codigo": "PLACA", "peso": 0.5},
                    {"codigo": "POSTURA", "peso": 2.0},
                    {"codigo": "CLAREZA", "peso": 2.0},
                    {"codigo": "ORIENTACAO", "peso": 2.5},
                    {"codigo": "ENTENDIMENTO", "peso": 2.0}
                ]
            },

            "Posição em Atraso": {
                "peso_total": 10.0,
                "criterios": [
                    {"codigo": "IDENTIFICACAO", "peso": 1.0},
                    {"codigo": "PLACA", "peso": 0.5},
                    {"codigo": "POSTURA", "peso": 2.0},
                    {"codigo": "CLAREZA", "peso": 2.0},
                    {"codigo": "ORIENTACAO", "peso": 2.5},
                    {"codigo": "ENTENDIMENTO", "peso": 2.0}
                ]
            },

            "Alertas Prioritários": {
                "peso_total": 10.0,
                "corte_minimo": 8.0,
                "criterios": [
                    {"codigo": "IDENTIFICACAO", "peso": 1.0},
                    {"codigo": "PLACA", "peso": 0.5},
                    {"codigo": "POSTURA", "peso": 2.5},
                    {"codigo": "CLAREZA", "peso": 2.0},
                    {"codigo": "ORIENTACAO", "peso": 3.0},
                    {"codigo": "ENTENDIMENTO", "peso": 1.0}
                ]
            }
        }
    },

    # ======================================================
    # SETORES COM MESMA ESTRUTURA (AJUSTÁVEIS DEPOIS)
    # ======================================================
    "Distribuição": {},
    "Fênix": {},
    "Transferência": {},
    "UTI": {}
}

# Replica estrutura do BBM para os demais setores
for setor in ["Distribuição", "Fênix", "Transferência", "UTI"]:
    REGRAS[setor]["Contato com Motorista"] = REGRAS["BBM"]["Contato com Motorista"]
