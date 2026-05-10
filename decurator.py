import time
def timer_eval(func):
    def wrapper(*args, **kwargs):
        start__time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        print(f'{func.__name__} ran in {end_time-start__time} time')
    return wrapper

@timer_eval
def demo_func(n):
    time.sleep(n)

#function calling
demo_func(3)
