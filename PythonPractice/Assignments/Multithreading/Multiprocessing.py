import multiprocessing
import time
import os

def task(name,delay):
    print(f"Process {name} starting with PID: {os.getpid()}")
    time.sleep(delay)
    print(f"Process {name} finished!")
    return f"Result from {name}"
def demonstrate_process_methods():
    #Create a process
    process=multiprocessing.Process(target=task,args=("Arasi's Process",2))

    #Pre-start methods and properties

    print("=== PRE START METHODS ===")
    print(F"Process Created: {process}")
    print(F"Process Name: {process.name}")
    print(F"Process PID(before strat): {process.pid}") #will be none
    print(F"Process is alive: {process.is_alive()}")
    print(F"Process daemon status: {process.daemon}")
    print(F"Process exitcode (before start): {process.exitcode}")  #will be none

    #Start the process

    print("===  START METHODS ===")
    process.start()
    print(F"Process Started: {process}")
    print("/n ==== POST-START METHODS ===")
    print(F"Process PID(after strat): {process.pid}")
    print(F"Process is alive: {process.is_alive()}")
    print(F"Process exitcode : {process.exitcode}")

    print("/n=== JOINING PROCESS ===")
    process.join()


    #post -Completion methodsP
    print("/n=== POST-COMPLETION METHODS ===")
    print(f"Process finished: {process}")
    print(f"Process is alive: {process.is_alive()}")     # Will be False
    print(f"Process exitcode (after completion): {process.exitcode}")  # Will be 0 for success
    print(f"Process PID (after completion): {process.pid}")

def demonstrate_process_with_timeout():
    print("\n" + "="*50)
    print("DEMONSTRATING PROCESS WITH TIMEOUT")
    print("="*50)
    
    process = multiprocessing.Process(target=task, args=("Worker-2", 3))
    process.start()
    
    # Join with timeout
    process.join(timeout=1)  # Wait only 1 second
    if process.is_alive():
        print("Process is still running after timeout")
        print("Terminating process...")
        process.terminate()
        process.join()  # Wait for termination to complete
        print(f"Process terminated with exitcode: {process.exitcode}")




if __name__=="__main__":
    print(f"Main Process PID: {os.getpid()}")
    demonstrate_process_methods()
    demonstrate_process_with_timeout()