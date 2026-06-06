import json
import os

ARQUIVO = "estoque.json"

def carregar_estoque():
    if os.path.exists(ARQUIVO):
        with open(ARQUIVO, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def salvar_estoque(estoque):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(estoque, f, indent=4, ensure_ascii=False)

def adicionar_produto(estoque):
    print("\n--- NOVO PRODUTO ---")
    nome = input("Nome do produto: ")
    for p in estoque:
        if p["nome"].lower() == nome.lower():
            print("Produto já cadastrado!")
            return
    try:
        quantidade = int(input("Quantidade: "))
        preco = float(input("Preço unitário: R$ "))
        produto = {"nome": nome, "quantidade": quantidade, "preco": preco}
        estoque.append(produto)
        salvar_estoque(estoque)
        print(f"✓ Produto '{nome}' adicionado!")
    except:
        print("Erro: Digite números válidos!")

def listar_produtos(estoque):
    if not estoque:
        print("\nEstoque vazio!")
        return
    print("\n" + "="*50)
    print("           ESTOQUE ATUAL")
    print("="*50)
    print(f"{'NOME':<20} {'QTD':<6} {'PREÇO':<10} {'TOTAL':<10}")
    print("-"*50)
    valor_total = 0
    for p in estoque:
        total = p["quantidade"] * p["preco"]
        valor_total += total
        print(f"{p['nome']:<20} {p['quantidade']:<6} R${p['preco']:<9.2f} R${total:<10.2f}")
    print("-"*50)
    print(f"Valor total do estoque: R${valor_total:.2f}")

def buscar_produto(estoque):
    if not estoque:
        print("\nEstoque vazio!")
        return
    nome = input("\nNome para buscar: ").lower()
    encontrados = [p for p in estoque if nome in p["nome"].lower()]
    if encontrados:
        print("\n--- PRODUTOS ENCONTRADOS ---")
        for p in encontrados:
            print(f"{p['nome']} - {p['quantidade']} un. - R${p['preco']:.2f}")
    else:
        print("Não encontrado.")

def remover_produto(estoque):
    if not estoque:
        print("\nEstoque vazio!")
        return
    nome = input("\nNome do produto a remover: ").lower()
    for i, p in enumerate(estoque):
        if p["nome"].lower() == nome:
            confirmar = input(f"Remover '{p['nome']}'? (s/n): ").lower()
            if confirmar == "s":
                removido = estoque.pop(i)
                salvar_estoque(estoque)
                print(f"✓ Produto '{removido['nome']}' removido!")
            return
    print("Produto não encontrado.")

def main():
    estoque = carregar_estoque()
    while True:
        print("\n" + "="*40)
        print("   SISTEMA DE CONTROLE DE ESTOQUE")
        print("="*40)
        print("1. Adicionar produto")
        print("2. Listar produtos")
        print("3. Buscar produto")
        print("4. Remover produto")
        print("5. Sair")
        print("-"*40)
        opcao = input("Escolha uma opção: ")
        if opcao == "1":
            adicionar_produto(estoque)
        elif opcao == "2":
            listar_produtos(estoque)
        elif opcao == "3":
            buscar_produto(estoque)
        elif opcao == "4":
            remover_produto(estoque)
        elif opcao == "5":
            salvar_estoque(estoque)
            print("\n✓ Estoque salvo! Até logo!")
            break
        else:
            print("Opção inválida!")

if __name__ == "__main__":
    main()
