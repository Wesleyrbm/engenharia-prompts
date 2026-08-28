def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32

def celsius_to_kelvin(celsius):
    return celsius + 273.15

def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5/9

def fahrenheit_to_kelvin(fahrenheit):
    return (fahrenheit - 32) * 5/9 + 273.15

def kelvin_to_celsius(kelvin):
    return kelvin - 273.15

def kelvin_to_fahrenheit(kelvin):
    return (kelvin - 273.15) * 9/5 + 32

def main():
    print("--- Conversor de Temperatura ---")
    print("1. Celsius para Fahrenheit")
    print("2. Celsius para Kelvin")
    print("3. Fahrenheit para Celsius")
    print("4. Fahrenheit para Kelvin")
    print("5. Kelvin para Celsius")
    print("6. Kelvin para Fahrenheit")
    print("0. Sair")

    while True:
        try:
            choice = input("\nEscolha uma opção: ")

            if choice == '0':
                print("Saindo...")
                break

            if choice in ['1', '2', '3', '4', '5', '6']:
                temp = float(input("Digite a temperatura: "))

                if choice == '1':
                    print(f"{temp}°C é {celsius_to_fahrenheit(temp):.2f}°F")
                elif choice == '2':
                    print(f"{temp}°C é {celsius_to_kelvin(temp):.2f}K")
                elif choice == '3':
                    print(f"{temp}°F é {fahrenheit_to_celsius(temp):.2f}°C")
                elif choice == '4':
                    print(f"{temp}°F é {fahrenheit_to_kelvin(temp):.2f}K")
                elif choice == '5':
                    print(f"{temp}K é {kelvin_to_celsius(temp):.2f}°C")
                elif choice == '6':
                    print(f"{temp}K é {kelvin_to_fahrenheit(temp):.2f}°F")
            else:
                print("Opção inválida. Tente novamente.")
        except ValueError:
            print("Por favor, digite um número válido.")

if __name__ == "__main__":
    main()
