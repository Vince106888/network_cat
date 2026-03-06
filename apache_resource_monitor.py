import os

print("Apache resource usage:\n")
os.system("top -b -n1 | grep apache2")