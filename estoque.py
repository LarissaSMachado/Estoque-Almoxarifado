# -*- coding: utf-8 -*-
"""
ATIVIDADE PRATICA 3 - ENGENHARIA DE SOFTWARE
Sistema de Controle de Estoque (Almoxarifado)

[Aluno: Larissa da Silva Machado]
[RU: 4832784]

Este codigo implementa os requisitos da Atividade 1.
RNF01: O codigo esta organizado em funcoes claras e bem comentadas.
"""

import datetime

# --- Banco de Dados Simulado ---
# Dicionario para armazenar o estoque.
estoque = {
    "Resma de Papel A4": 50,
    "Caneta Azul": 100,
    "Clips de Papel (Caixa)": 30
}

# Lista para armazenar o historico de movimentacoes (RF05, RNF04).
movimentacoes = []

# --- Funcoes Auxiliares ---

def obter_data_atual():
    """Retorna a data e hora atuais formatadas (RF01, RF06)."""
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def exibir_estoque_atual():
    """Exibe o estado atual dos produtos para selecao (RF04)."""
    print("\n--- ESTOQUE ATUAL ---")
    if not estoque:
        print("Estoque vazio.")
    else:
        for produto, qtd in estoque.items():
            print(f"Produto: {produto} | Quantidade: {qtd}")
    print("---------------------")

# --- Funcoes Principais (Requisitos) ---

def registrar_entrada():
    """
    Executa a logica da ENTRADA de Produto.
    Cobre RF01, RF03 (atualizacao auto) e RF04 (selecao).
    """
    exibir_estoque_atual()
    
    produto = input("Digite o nome EXATO do produto que deu entrada: ")

    if produto not in estoque:
        # RNF06: Mensagem de erro destacada
        print(f"!!! ERRO !!! Produto '{produto}' NAO CADASTRADO. Tente novamente.")
        return

    try:
        quantidade = int(input(f"Digite a quantidade de '{produto}' recebida: "))
        if quantidade <= 0:
            print("!!! ERRO !!! A quantidade deve ser um numero positivo.")
            return
    except ValueError:
        print("!!! ERRO !!! Quantidade INVALIDA. Digite apenas numeros.")
        return
    
    # RF03: Atualiza o estoque automaticamente
    estoque[produto] += quantidade
    
    # RF01 e RF05: Grava a movimentacao com data
    data_entrada = obter_data_atual()
    log = (f"[{data_entrada}] ENTRADA: {quantidade} un. de '{produto}'.")
    movimentacoes.append(log)
    
    print(f"\n*** SUCESSO *** Entrada registrada.")
    print(f"Novo estoque de '{produto}': {estoque[produto]}")

def registrar_saida():
    """
    Executa a logica da SAIDA de Produto.
    Cobre RF02 (validacao), RF06 (log completo), RNF06 (confirmacao/erro).
    """
    exibir_estoque_atual()
    produto = input("Digite o nome EXATO do produto para retirada: ")

    if produto not in estoque:
        print(f"!!! ERRO !!! Produto '{produto}' NAO CADASTRADO. Tente novamente.")
        return

    try:
        quantidade = int(input(f"Digite a quantidade de '{produto}' a retirar: "))
        if quantidade <= 0:
            print("!!! ERRO !!! A quantidade deve ser um numero positivo.")
            return
    except ValueError:
        print("!!! ERRO !!! Quantidade INVALIDA. Digite apenas numeros.")
        return

    # RF02: Validacao de dados (nao permitir saida maior que o estoque)
    if estoque[produto] < quantidade:
        # RNF06: Mensagem de erro destacada
        print(f"\n!!! ERRO - SAIDA NAO AUTORIZADA (RF02) !!!")
        print(f"Estoque INSUFICIENTE. Disponivel: {estoque[produto]} | Solicitado: {quantidade}")
        return
        
    # RF06 e RNF03: Registrar o responsavel
    responsavel = input("Digite o nome do RESPONSAVEL pela retirada (RNF03): ")
    if not responsavel:
        print("!!! ERRO !!! O nome do responsavel e OBRIGATORIO.")
        return

    # RNF06: Pedir confirmacao antes de uma acao critica
    print(f"\nATENCAO: Voce esta prestes a retirar {quantidade} un. de '{produto}'.")
    confirmar = input("Confirmar saida? (s/n): ").strip().lower()

    if confirmar == 's':
        # Atualiza o estoque
        estoque[produto] -= quantidade
        data_saida = obter_data_atual()

        # RF06: Gravar toda movimentacao, quantidade, data, hora e responsavel
        log = (f"[{data_saida}] SAIDA: {quantidade} un. de '{produto}'. "
               f"Responsavel: {responsavel}")
        movimentacoes.append(log)
        
        print(f"\n*** SUCESSO *** Saida registrada.")
        print(f"Novo estoque de '{produto}': {estoque[produto]}")
    else:
        print("\nOperacao CANCELADA.")

def exibir_historico():
    """
    Exibe o log de movimentacoes. Atende RF05 (controle preciso) e RNF04 (auditoria).
    """
    print("\n--- HISTORICO DE MOVIMENTACOES (RF05, RNF04) ---")
    if not movimentacoes:
        print("Nenhuma movimentacao registrada.")
    else:
        for log in movimentacoes:
            print(log)
    print("------------------------------------------------")

# --- Loop Principal (Menu) ---

def main():
    """
    Funcao principal que controla o menu, atendendo ao RNF02 (Interface intuitiva).
    """
    print("==============================================")
    print("  Bem-vindo ao Sistema de Controle de Estoque  ")
    print("==============================================")
    
    while True:
        print("\n--- MENU PRINCIPAL (RNF02: Interface Simples) ---")
        print("1. Registrar ENTRADA de produto (RF01, RF03)")
        print("2. Registrar SAIDA de produto (RF02, RF06)")
        print("3. Consultar Estoque Atual")
        print("4. Ver Historico de Movimentacoes (RNF04)")
        print("0. Sair do Sistema")
        
        opcao = input("Escolha uma opcao: ")
        
        if opcao == '1':
            registrar_entrada()
        elif opcao == '2':
            registrar_saida()
        elif opcao == '3':
            exibir_estoque_atual()
        elif opcao == '4':
            exibir_historico()
        elif opcao == '0':
            print("\nSaindo do sistema. Ate logo!")
            break
        else:
            print("\n!!! ERRO !!! Opcao invalida. Tente novamente.")

# Ponto de entrada do script:
if __name__ == "__main__":
    main()