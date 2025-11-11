def calculadora(numero1, numero2, operacao):
    
    if operacao == 'soma':
        return numero1 + numero2
    elif operacao == 'subtracao':
        return numero1 - numero2
    elif operacao == 'multiplicacao':
        return numero1 * numero2
    elif operacao == 'divisao':
        if numero2 != 0:
            return numero1 / numero2
        else:
            return "Erro: divisão por zero."
    else:
        return "Operação inválida."



if __name__ == "__main__":
    resultado = calculadora(10, 5, 'soma')
    print("Resultado:", resultado)