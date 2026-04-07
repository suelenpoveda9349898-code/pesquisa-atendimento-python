for i in range(10):
...     print(f"\nEntrevistado {i + 1}")
...
...     nome = input("Digite o nome: ")
...     idade = int(input("Digite a idade: "))
...     opiniao = int(input("Digite a opinião sobre o atendimento (1-EXCELENTE, 2-BOM, 3-RUIM): "))
...
...     if opiniao == 1:
...         quantidade_excelente += 1
...         print(f"{nome}, {idade} anos - opinião: EXCELENTE")
...     elif opiniao == 2:
...         print(f"{nome}, {idade} anos - opinião: BOM")
...     elif opiniao == 3:
...         quantidade_ruim += 1
...         print(f"{nome}, {idade} anos - opinião: RUIM")
...     else:
...         print("Opção inválida!")
...
... print("\nResultado da pesquisa:")
... print("Quantidade de respostas EXCELENTE:", quantidade_excelente)
... print("Quantidade de respostas RUIM:", quantidade_ruim)