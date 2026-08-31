#Etapa 1 - criação da função de cadastro de locadores
startup = {
    "nome": "Flare Solutions",
    "etapa": "aceleração",
    "inicio": "abril de 2026"
}
projeto_ativos = ["app mobile", "Signal Found"]

print("STARTUP:", startup["nome"],"Fase:", startup["etapa"], "Início:", startup["inicio"], )
print("Projetos Ativos:", projeto_ativos[0], "Inicio:", startup["inicio"], )

#Etapa 2 - criação do mapeamento de salas
#Sala Ocupada = 1 e Sala Livre = 0
salas = [
    [1,0],
    [0,1]
]
print("status da Sala A1:", salas[0][0], "\nstatus da Sala A2:", salas[0][1])
print("status da Sala B1:", salas[1][0], "\nstatus da Sala B2:", salas[1][1])
print("Se status da sala for 1 = ocupada, Se for 0 = livre.")

