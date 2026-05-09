# 3 fazer uam aplica ção de corrida de sapos com 5 threads cada thread controla 1 sapo
# deve haver um tamnaho maximo para cada pulo de sapoi em centimetros e a distancia maxima do trajeto
# apos cada thread rodar mostrar no terminal a distancia do salto e quanto o sapo percorreu
#quando o sapo chegar no final avisar

import multiprocessing
import time 
import random 
trajeto:int=100

id: int=[0]*5
def processamento(id):
        pulo:int=0
        total:int=0
        while total <100:
            pulo=random.randint(1,5)
            total = total + pulo
            if total < 100:
                print('sapo #', id ," pulou ", pulo," cm e percorreu ", total," cm ")
                time.sleep(0.5)
            if total>=100:
                print('sapo #', id ," chegou na linha de chegada")

def main():
      i:int=0
      params: int=[0]*5
      for i in range(5):
        params[i]=i+1
      with multiprocessing.Pool(processes=5) as pool:
        pool.map(processamento, params)

if __name__=="__main__":
     main()