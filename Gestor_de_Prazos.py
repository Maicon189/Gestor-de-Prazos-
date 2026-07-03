from datetime import datetime, timedelta


def obter_data_valida(mensagem, aceitar_vazio=False):
    """Garante que o usuário insira uma data no formato correto e com ano de 4 dígitos."""
    while True:
        entrada = input(mensagem).strip()
        if aceitar_vazio and entrada == "":
            return None

        try:
            # Valida o formato básico
            data = datetime.strptime(entrada, "%d/%m/%Y").date()

            # Garante que o usuário digitou o ano com 4 dígitos (evita bugs como 26 virar 1926)
            partes = entrada.split('/')
            if len(partes) == 3 and len(partes[2]) != 4:
                raise ValueError

            return data
        except ValueError:
            print(" Formato inválido! Por favor, digite no formato completo DD/MM/AAAA.")


def calcular_dias_restantes():
    print("\n Dias Restantes para o Vencimento")
    data_atual = datetime.now().date()
    print(f"Data de hoje: {data_atual.strftime('%d/%m/%Y')}")

    data_vencimento = obter_data_valida("Digite a data de vencimento do contrato (DD/MM/AAAA): ")
    diferenca = (data_vencimento - data_atual).days

    if diferenca > 0:
        print(f"\n Faltam exatamente {diferenca} dias para o vencimento do contrato.")
    elif diferenca == 0:
        print("\n O contrato de experiência vence hoje!")
    else:
        print(f"\n O contrato já venceu há {abs(diferenca)} dias.")


def somar_dias_data():
    print("\n Descobrir Data Futura")
    data_base = obter_data_valida("Digite a data de início/base (ou pressione Enter para usar HOJE): ",
                                  aceitar_vazio=True)
    if data_base is None:
        data_base = datetime.now().date()

    while True:
        try:
            dias_para_somar = int(input("Quantos dias você deseja somar? (Ex: 45): "))
            if dias_para_somar < 0:
                print(" Por favor, digite um número maior ou igual a zero.")
                continue
            break
        except ValueError:
            print(" Por favor, digite um número inteiro válido.")

    data_futura = data_base + timedelta(days=dias_para_somar)
    print(f"\n A data exata daqui a {dias_para_somar} dias será: {data_futura.strftime('%d/%m/%Y')}")


def menu():
    while True:
        print("    Calculadora de Contratos e Datas     ")
        print("1. Calcular quantos dias faltam para o vencimento")
        print("2. Descobrir data exata somando dias (Ex: +45 dias)")
        print("3. Sair")

        opcao = input("Escolha uma opção (1/2/3): ").strip()

        if opcao == "1":
            calcular_dias_restantes()
        elif opcao == "2":
            somar_dias_data()
        elif opcao == "3":
            print("\n Programa encerrado. Até logo!")
            break
        else:
            print(" Opção inválida! Escolha 1, 2 ou 3.")


if __name__ == "__main__":
    menu()





