import random

# Base de dados simples de informações sobre investimentos
informacoes_investimentos = {
    "Brasil": [
        "A B3 é a principal bolsa de valores do Brasil.",
        "O Tesouro Direto é uma opção de renda fixa com baixo risco.",
        "Fundos imobiliários (FIIs) são populares para diversificação."
    ],
    "EUA": [
        "O índice S&P 500 reúne as 500 maiores empresas dos EUA.",
        "O mercado de tecnologia é fortemente representado na Nasdaq.",
        "Títulos do Tesouro Americano são considerados investimentos seguros."
    ],
    "Europa": [
        "O índice Euro Stoxx 50 representa as maiores empresas da zona do euro.",
        "A Alemanha é o motor econômico da Europa.",
        "O Reino Unido tem forte mercado financeiro em Londres."
    ],
    "China": [
        "A Bolsa de Xangai é uma das maiores da Ásia.",
        "O crescimento econômico chinês influencia fortemente os mercados globais.",
        "Investimentos em tecnologia e manufatura são destaque na China."
    ]
}

# Perfis de investidor
perfis = {
    "conservador": "Prefere segurança e estabilidade, investindo em renda fixa e títulos públicos.",
    "moderado": "Busca equilíbrio entre segurança e risco, investindo em renda fixa e ações.",
    "arrojado": "Aceita maior risco em busca de retornos elevados, investindo em ações e mercados internacionais."
}

def definir_perfil(respostas_usuario):
    """Define perfil do investidor com base em respostas simples."""
    if "segurança" in respostas_usuario or "baixo risco" in respostas_usuario:
        return "conservador"
    elif "equilíbrio" in respostas_usuario or "moderado" in respostas_usuario:
        return "moderado"
    else:
        return "arrojado"

def mostrar_informacoes(pais):
    """Mostra informações de investimento sobre determinado país."""
    if pais in informacoes_investimentos:
        return random.choice(informacoes_investimentos[pais])
    else:
        return "Informações sobre esse mercado não estão disponíveis."

def assistente_virtual():
    print("=== Assistente Virtual de Investimentos ===")
    print("Este assistente fornece informações sobre investimentos no Brasil e mercados internacionais.")
    print("Ele não recomenda compras, apenas explica motivos e sugere opções.\n")

    nome = input("Digite seu nome: ")
    print(f"Olá, {nome}! Vamos entender seu perfil de investidor.\n")

    resposta = input("Você prefere segurança, equilíbrio ou busca altos retornos? ").lower()
    perfil = definir_perfil(resposta)
    print(f"\nSeu perfil de investidor é: {perfil.upper()} - {perfis[perfil]}\n")

    pais = input("Sobre qual mercado você deseja informações? (Brasil, EUA, Europa, China): ")
    info = mostrar_informacoes(pais)
    print(f"\nSugestão de informação sobre {pais}: {info}\n")

    print("Lembre-se: este assistente não substitui análise profissional. Ele apenas fornece informações gerais.")

if __name__ == "__main__":
    assistente_virtual()