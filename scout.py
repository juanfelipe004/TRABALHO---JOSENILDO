import pandas as pd

# ==============================
# 1. LER O EXCEL
# ==============================
arquivo = "scout.xlsx"   # nome do seu arquivo

df = pd.read_excel(arquivo)

# ==============================
# 2. LIMPAR POSSÍVEIS ESPAÇOS
# ==============================
df["JOGADOR"] = df["JOGADOR"].astype(str).str.strip()
df["Row"] = df["Row"].astype(str).str.strip()

# ==============================
# 3. FILTRAR FINALIZAÇÕES DO LYAN
# ==============================
filtro = df[
    (df["Row"] == "FINALIZAÇÃO ECB") &
    (df["JOGADOR"] == "Lyan")
]

# ==============================
# 4. CONTAR FINALIZAÇÕES
# ==============================
total_finalizacoes = len(filtro)

print("Total de finalizações do Lyan:", total_finalizacoes)

# ==============================
# 5. VER EM QUAIS JOGOS
# ==============================
jogos = filtro["ADVERSÁRIO"].value_counts()

print("\nFinalizações por jogo:")
print(jogos)

# ==============================
# 6. LISTA DETALHADA
# ==============================
detalhe = filtro[["DATA", "ADVERSÁRIO", "CAMPEONATO", "Timeline"]]

print("\nDetalhamento das finalizações:")
print(detalhe)