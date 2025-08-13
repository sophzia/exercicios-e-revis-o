#lista: coleção ordenada e mutavel de elementos.POde ser modificada

frutas = ["maças","banana","laranja"]
print(frutas)

#adiciona item na lista
frutas.append("uva")
print(frutas)

#tupla: coleção ordenada,mas IMUTAVEL (não pode ser alterada apos criada)

coordenadas =(10.0,20.0)
print(coordenadas)

#dicionario: coleção não ordenada de pares chaves-valor.
aluno = { #chave: valor
    "nome": "mauro",
    "idade":25,
    "curso": "psicologia"
}
print(aluno)

print(aluno["nome"])

aluno["idade"] = 21
print(aluno)