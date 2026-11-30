#thrreadinf
def threads():
    import threading
    def task():
        for i in range(5):
            print(f"Task running in thread: {threading.current_thread().name}, iteration: {i}")

    def task2():
        for i in range(6,11):
            print(f"Task2 running in thread: {threading.current_thread().name}, iteration: {i}")
    t1= threading.Thread(target=task, name="Thread-1")
    t2= threading.Thread(target=task2, name="Thread-2")
    t1.start()
    t2.start()
    t1.join()
    t2.join()
threads()
#Lock
def lock_example():
    import threading
  

    counter = 0
    lock = threading.Lock()

    def increment():  
        nonlocal counter
        for _ in range(10000):
            with lock:
                counter +=1

    t1 = threading.Thread(target=increment)
    t2 = threading.Thread(target=increment)
    t1.start()
    t2.start()
    t1.join()
    t2.join()
    print(f"Final counter value: {counter}")

lock_example()