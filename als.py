import os
import signal
import subprocess
"""
copyright(C)NDOT(R)
"""
print("_NDOT als")
try:
    process = subprocess.Popen("while true; do clear; sleep 2; done", shell=True, text=True)
    prog2 = subprocess.Popen("while true; do echo _Ndot als; sleep 2; done", shell=True, text=True)
    prog3 = subprocess.Popen("while true; do free -h; ps axu; sleep 2; done", shell=True, text=True)
    process.wait()
    prog2.wait()
    prog3.wait()
except KeyboardInterrupt:
    os.system("clear")
    print("\nsutting down....")
    process.send_signal(signal.SIGINT)
    print("\nprocess 1 down....")
    prog2.send_signal(signal.SIGINT)
    print("\nprocess 2 down....")
    prog3.send_signal(signal.SIGINT)
    print("\nprocess 3 down....")
    process.wait()
    prog2.wait()
    prog3.wait()
    print("logging log_chsh.chz....\nok!")
    print("delting and log_chsh.chz >> log.log logging....\nok!")
    os.system("echo _NDOT als ok!free -h/ps axu ok!booting ok!process 1~3 down....sutting down _NDOT als....ok! >> log_chsh.chz")
    os.system("cat log_chsh.chz >> 'log.log'")
    os.system("rm log_chsh.chz")
    print("logging....\nok!")
    print("\nsutting down _NDOT als....\nok!")
