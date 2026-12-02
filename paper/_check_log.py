import sys
sys.stdout.reconfigure(encoding="utf-8")
log = open(r"E:\代码项目文件\论文\paper\main_cas.log", encoding="utf-8", errors="replace").read().splitlines()
for i, line in enumerate(log):
    if line.startswith("!"):
        print(f"L{i}: {line}")
        for j in range(1, 5):
            if i+j < len(log):
                print(f"     {log[i+j][:120]}")
        print()

