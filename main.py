from number_theory import get_gcd, get_lcm, is_prime, get_prime_factors, modular_exponentiation, modular_inverse, sieve_of_eratosthenes

def cin_number():
    n=input()
    while True:
        try:
            n=int(n)
            break
        except:
            print("Número inválido. Por favor insira outro valor")
            n=input()
    return n
            
while True:
    print("--- Calculadora de Teoria dos Números ---")
    print("1. MDC")
    print("2. MMC")
    print("3. Exponenciação Modular")
    print("4. Inverso Modular")
    print("5. É Primo?")
    print("6. Primos até N (Crivo)")
    print("7. Fatores Primos")
    print("Q. Sair", end='\n\n')
    print("Selecione uma opção: ")

    option=input()
    while True:
        match option:
            case '1':
                print("Digite o primeiro número: ")
                a=cin_number()
                print("Digite o segundo número: ")
                b=cin_number()
                print(f"Resultado: MDC({a}, {b}) = {get_gcd(a,b)}")
                break

            case '2':
                print("Digite o primeiro número: ")
                a=cin_number()
                print("Digite o segundo número: ")
                b=cin_number()
                print(f"Resultado: MMC({a}, {b}) = {get_lcm(a,b)}")
                break

            case '3':
                print("Digite a base: ")
                base=cin_number()
                print("digite o expoente: ")
                exp=0
                while True:
                    exp=cin_number()
                    if exp>=0:
                        break
                    else:
                        print("Expoente inválido. Por favor insira um número positivo")
                print("digite o modulo: ")
                mod=0
                while True:
                    mod=cin_number()
                    if mod>0:
                        break
                    else:
                        print("modulo inválido. Por favor insira um número positivo diferente de 0")
                print(f"Resultado: {base} elevado a {exp} mod {mod} igual a {modular_exponentiation(base,exp,mod)}")
                break

            case '4': 
                print("Digite o número: ")
                n=cin_number()
                print("digite o modulo: ")
                m=0
                while True:
                    m=cin_number()
                    if m>0:
                        break
                    else:
                        print("modulo inválido. Por favor insira um número positivo diferente de 0")
                inv=modular_inverse(n,m)
                if inv!=-1:
                    print(f"Resultado: o inverso modular de {n} mod {m} é {modular_inverse(n,m)}")
                else:
                    print(f"{n} não possui inverso modular no modulo {m}")
                break

            case '5': 
                print("Digite o número: ")
                p=cin_number()
                if(is_prime(p)):
                    print(f"{p} é um número primo")
                else:
                    print(f"{p} não é um número primo")
                break

            case '6':
                print("Digite o limite: ")
                limit=cin_number()
                prime_numbers=sieve_of_eratosthenes(limit)
                print(f"Os números primos até {limit} são:", end=' ')
                for p in prime_numbers:
                    print(p,end=' ')
                print()
                break

            case '7':
                print("Digite o número: ")
                n=cin_number()
                prime_factors=get_prime_factors(n)
                print(f"Os fatores primos de {n} são:", end=' ')
                for p in prime_factors:
                    print(p,end=' ')
                print()
                break 

            case 'q':
                print("Muito obrigado por usar a calculadora lcm!")
                quit()

            case 'Q':
                print("Muito obrigado por usar a calculadora lcm!")
                quit()

            case _:
                print("Entrada inválida. Por favor digite um número de 1 a 7 ou q para sair: ")
                option=input()    
    print() 
