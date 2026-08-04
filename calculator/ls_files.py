import os
for name in os.listdir('.'):
    print(f"{name}/" if os.path.isdir(name) else name)