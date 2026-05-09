#crie uma aplicação qe rode 5 threads cada uma recebe o numero inteiro chamdo id como parametro e imprima no console o texto
# thread # + id antes de imprimir fazer sleep de 0.5 segundso

import multiprocessing
import time 

i:int=0
id: int=[0]*5
def processamento(id):
        print('thread #', id )
        time.sleep(0.5)

def main():
      i:int=0
      params: int=[0]*5
      for i in range(5):
        params[i]=i+1

      with multiprocessing.Pool(processes=5) as pool:
        pool.map(processamento, params)

if __name__=="__main__":
     main()