from fastapi import FastAPI, UploadFile, Form
from fastapi.middleware.cors import CORSMiddleware

from regras_auditoria import REGRAS
from utils_auditoria import aplicar_regra_eliminatoria, calcular_score

app = FastAPI(
    title="Auditoria Inteligente",
    description="API de auditoria de ligações (mock com regras reais)",
    version="1.0.0"
)

# 🔓 CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/auditar")
async def auditar_ligacao(
    audio: UploadFile,
    setor: str = Form(...),
    tipo_alerta: str = Form(...),
    tipo_ligacao: str = Form("Contato com Motorista")
):
    """
    Fluxo:
    1. Recebe áudio
    2. Mock de transcrição
    3. Regra eliminatória
    4. Busca regra por setor / tipo ligação / alerta
    5. Calcula score
    """

    # ==========================
    # 1️⃣ MOCK DE TRANSCRIÇÃO
    # ==========================
    transcricao_mock = """
    Central de monitoramento, bom dia.
    Estamos vendo aqui uma parada fora do padrão.
    Pode informar a senha de segurança?
    """

    # ==========================
    # 2️⃣ REGRA ELIMINATÓRIA
    # ==========================
    regra_eliminatoria = REGRAS["REGRA_ELIMINATORIA"]

    if aplicar_regra_eliminatoria(transcricao_mock, regra_eliminatoria):
        return {
            "resultado": {
                "score": "0 / 10",
                "status": "Não Aderente",
                "motivo": regra_eliminatoria["descricao"]
            },
            "timeline": [
                {
                    "tempo": "00:12",
                    "falante": "Colaborador",
                    "texto": "Estamos vendo aqui uma parada fora do padrão.",
                    "tipo": "erro_critico"
                }
            ]
        }

    # ==========================
    # 3️⃣ BUSCAR REGRA CORRETA
    # ==========================
    try:
        regras_alerta = REGRAS[setor][tipo_ligacao][tipo_alerta]
    except KeyError:
        return {
            "resultado": {
                "score": "-",
                "status": "Erro",
                "motivo": "Combinação de setor / tipo de ligação / alerta não encontrada"
            },
            "timeline": []
        }

    # ==========================
    # 4️⃣ CALCULAR SCORE
    # ==========================
    score, inconsistencias = calcular_score(tipo_alerta, regras_alerta)

    # ==========================
    # 5️⃣ DEFINIR STATUS
    # ==========================
    corte = regras_alerta.get("corte_minimo", 7)

    if score < corte:
        status = "Não Aderente"
    elif score < 9:
        status = "Atenção"
    else:
        status = "Aderente"

    # ==========================
    # 6️⃣ TIMELINE MOCK
    # ==========================
    timeline = [
        {"tempo": "00:05", "falante": "Colaborador", "texto": "Central de monitoramento, bom dia.", "tipo": "ok"},
        {"tempo": "00:18", "falante": "Motorista", "texto": "Bom dia.", "tipo": "ok"},
        {"tempo": "00:30", "falante": "Colaborador", "texto": "Pode confirmar a placa?", "tipo": "ok"}
    ]

    # ==========================
    # 7️⃣ RESPOSTA FINAL
    # ==========================
    return {
        "resultado": {
            "score": f"{score} / 10",
            "status": status,
            "motivo": " | ".join(inconsistencias) if inconsistencias else "Ligação dentro do protocolo"
        },
        "timeline": timeline
    }
