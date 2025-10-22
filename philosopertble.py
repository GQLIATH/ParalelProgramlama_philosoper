import threading
import time

catal_i=threading.Lock()
catal_j=threading.Lock()
catal_k=threading.Lock()

sushi_counter=500

def philosopher(name,catal_1,catal_2):
    global sushi_counter
    while sushi_counter>0:
        catal_1.acquire()
        catal_2.acquire() 
        if sushi_counter>0:
            
             sushi_counter-=1
             print(name,"ate sushi number. kalan",sushi_counter)
        catal_1.release()
        catal_2.release()

if __name__=="__main__":
    threading.Thread(target=philosopher,args=("Philosopher_AAAA",catal_i,catal_j)).start()
    threading.Thread(target=philosopher,args=("Philosopher_BBBB",catal_j,catal_k)).start()
    threading.Thread(target=philosopher,args=("Philosopher_CCCC",catal_i,catal_k)).start()

   