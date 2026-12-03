from ischedule import schedule, run_loop

def task_1():
    print("task 1")


schedule(task_1, interval=5)

run_loop()