import threading

#Define the task function for the thread

def task():
    for temp in range(5):
        print("Thread is running")

    def add():
        c=90+90
        print(c)
    #create the thread

my_thread=threading.Thread(target=task)

    #thread is created but not yet started
    #print("Tharead created:",my_thread)
my_thread.start()
my_thread.join()
print("Main program waited until thread finished.")


