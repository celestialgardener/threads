"""""4) No Sistema Operacional Linux, o comando para realizar uma operação de ping com 10
iterações é ping -4 -c 10 <servidor> e no Sistema Operacional Windows, o comando para a
mesma função é ping -4 -n 10 <servidor>. 

Fazer uma aplicação Java que rode 3 Threads, sendo
que a Thread deve identificar o SO para rodar o comando certo, fazendo operação de ping para
os servidores UOL (www.uol.com.br), Terra (www.terra.com.br) e Google (www.google.com.br).


Cada thread deve ler a saída do ping imprimindo, a cada iteração, o nome do servidor (usar
fixo: UOL, Terra ou Google) e o tempo daquela iteração. 

Ao fim, deve-se exibir o nome do
servidor (usar fixo: UOL, Terra ou Google) e o tempo médio obtido pela operação. Outros
Sistemas Operacionais devem ser descartados."""


#CODIGO DEMORADO DE RODAR ESPERE ELE RERMINAR POR FAVOR


import multiprocessing
import platform
import subprocess

def processamento(id):
    if platform.system() == "Windows":
        comando1 = ["ping", "-4", "-n", "10", "www.uol.com"]
        comando2 = ["ping", "-4", "-n", "10", "www.terra.com"]
        comando3 = ["ping", "-4", "-n", "10", "www.google.com"]
    else:
        comando1 = ["ping", "-4", "-c", "10", "www.uol.com"]
        comando2 = ["ping", "-4", "-c", "10", "www.terra.com"]
        comando3 = ["ping", "-4", "-c", "10", "www.google.com"]
    
    comandos = [comando1, comando2, comando3]
    nomes = ["UOL", "Terra", "Google"]
    
    for i in range(len(comandos)):
        resultado = subprocess.run(comandos[i], capture_output=True, text=True)
        saida = resultado.stdout
        linhas = saida.split("\n")
        

        if platform.system() == "Windows":
            for linha in linhas:
                if "M" in linha or "m" in linha:  
                    if "M" in linha:
                        partes = linha.split("=")
                        media = partes[-1].strip()
                        print(f"Thread # {id} {nomes[id-1]} - Média do ping: {media}")
                        break
            else:  
                for linha in linhas:
                    if "avg" in linha:
                        partes = linha.split("=")[1].strip()
                        valores = partes.split("/")
                        media = valores[1] 
                        print(f"Thread # {id} {nomes[id-1]} - Média do ping: {media} ms")
                        break

def main():
    i: int = 0
    params = [0] * 3

    for i in range(3):
        params[i] = i + 1
    with multiprocessing.Pool(processes=3) as pool:
        pool.map(processamento, params)

if __name__ == "__main__":
    main()