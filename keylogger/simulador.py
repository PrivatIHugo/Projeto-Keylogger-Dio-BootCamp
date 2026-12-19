"""Demonstração de entrada voluntária; não captura teclas do sistema."""

def main():
    print("DEMONSTRAÇÃO DIDÁTICA DE REGISTRO DE ENTRADA")
    print("Digite uma frase fictícia. Não informe senhas ou dados pessoais.")
    texto = input("Entrada de exemplo: ")
    print("\nTexto fornecido voluntariamente:")
    print(texto)
    print("\nNada foi gravado em arquivo ou enviado pela rede.")
    print("Não houve monitoramento do teclado fora deste terminal.")

if __name__ == "__main__":
    main()
