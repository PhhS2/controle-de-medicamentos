from src.api_medicamentos import ErroAPI, buscar_informacoes, formatar_resultado
from src.database import inicializar_banco
from src.medicamentos import (
    cadastrar_medicamento,
    listar_medicamentos,
    marcar_como_tomado,
    remover_medicamento,
    resetar_dia,
)

SEPARADOR = "-" * 50


def exibir_menu() -> None:
    print(f"\n{'=' * 50}")
    print(" CONTROLADOR DE MEDICAMENTOS PARA IDOSOS")
    print(f"{'=' * 50}")
    print("  1. Cadastrar medicamento")
    print("  2. Listar medicamentos do dia")
    print("  3. Marcar medicamento como tomado")
    print("  4. Remover medicamento")
    print("  5. Resetar dia (desmarcar todos)")
    print("  6. Consultar informações de um medicamento 🌐")
    print("  0. Sair")
    print(SEPARADOR)


def ler_opcao() -> str:
    return input("Escolha uma opção: ").strip()


def tela_cadastrar() -> None:
    print(f"\n{SEPARADOR}")
    print("  CADASTRAR MEDICAMENTO")
    print(SEPARADOR)
    nome = input("Nome do medicamento: ").strip()
    dose = input("Dose (ex: 1 comprimido, 5ml): ").strip()
    horario = input("Horário (ex: 08:00): ").strip()
    try:
        med = cadastrar_medicamento(nome, dose, horario)
        print(f"\n Medicamento '{med['nome']}' cadastrado com sucesso! (ID: {med['id']})")
        resposta = input("\nDeseja consultar informações sobre este medicamento? (s/n): ")
        consultar = resposta.strip().lower()
        if consultar == "s":
            _consultar_api(nome)
    except ValueError as e:
        print(f"\n Erro: {e}")


def tela_listar() -> None:
    print(f"\n{SEPARADOR}")
    print("  MEDICAMENTOS DO DIA")
    print(SEPARADOR)
    meds = listar_medicamentos()
    if not meds:
        print("  Nenhum medicamento cadastrado.")
        return
    for m in meds:
        status = " Tomado" if m["tomado"] else "⏳ Pendente"
        print(f"  [{m['id']}] {m['nome']} | {m['dose']} | {m['horario']} | {status}")


def tela_marcar_tomado() -> None:
    meds = listar_medicamentos()
    if not meds:
        print("\n  Nenhum medicamento cadastrado para marcar.")
        return
    tela_listar()
    print(SEPARADOR)
    try:
        med_id = int(input("ID do medicamento já tomado: ").strip())
        if marcar_como_tomado(med_id):
            print(f"\n  Medicamento ID {med_id} marcado como tomado!")
        else:
            print(f"\n Nenhum medicamento encontrado com ID {med_id}.")
    except ValueError:
        print("\n ID inválido. Digite apenas números.")


def tela_remover() -> None:
    meds = listar_medicamentos()
    if not meds:
        print("\n Nenhum medicamento cadastrado para remover.")
        return
    tela_listar()
    print(SEPARADOR)
    try:
        med_id = int(input("ID do medicamento a remover: ").strip())
        confirmar = input(f"Confirmar remoção do ID {med_id}? (s/n): ").strip().lower()
        if confirmar == "s":
            if remover_medicamento(med_id):
                print(f"\n  Medicamento ID {med_id} removido com sucesso.")
            else:
                print(f"\n Nenhum medicamento encontrado com ID {med_id}.")
        else:
            print("\n Remoção cancelada.")
    except ValueError:
        print("\n ID inválido. Digite apenas números.")


def tela_resetar_dia() -> None:
    confirmar = input("\nDeseja resetar o dia (desmarcar todos)? (s/n): ").strip().lower()
    if confirmar == "s":
        resetar_dia()
        print(" Todos os medicamentos foram desmarcados para o novo dia.")
    else:
        print(" Operação cancelada.")


def tela_consultar_api() -> None:
    print(f"\n{SEPARADOR}")
    print("  CONSULTAR INFORMAÇÕES DO MEDICAMENTO")
    print("  Fonte: OpenFDA (FDA dos EUA)")
    print(SEPARADOR)
    nome = input("Nome do medicamento a consultar: ").strip()
    _consultar_api(nome)


def _consultar_api(nome: str) -> None:
    if not nome:
        print("\n Nome não pode ser vazio.")
        return
    print("\n🔍 Consultando OpenFDA...")
    try:
        info = buscar_informacoes(nome)
        print(formatar_resultado(nome, info))
    except ErroAPI as e:
        print(f"\n Erro ao consultar API: {e}")
        print("  Verifique sua conexão com a internet e tente novamente.")
    except ValueError as e:
        print(f"\n {e}")


def main() -> None:
    inicializar_banco()
    print("\nBem-vindo ao Controlador de Medicamentos!")

    while True:
        exibir_menu()
        opcao = ler_opcao()

        if opcao == "1":
            tela_cadastrar()
        elif opcao == "2":
            tela_listar()
        elif opcao == "3":
            tela_marcar_tomado()
        elif opcao == "4":
            tela_remover()
        elif opcao == "5":
            tela_resetar_dia()
        elif opcao == "6":
            tela_consultar_api()
        elif opcao == "0":
            print("\nAté logo! Cuide bem da saúde. 💚\n")
            break
        else:
            print("\n Opção inválida. Tente novamente.")


if __name__ == "__main__":
    main()

