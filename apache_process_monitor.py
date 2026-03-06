import os

print("Checking Apache processes...\n")
os.system("ps aux | grep apache2")