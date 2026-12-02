import sys
sys.stdout.reconfigure(encoding="utf-8")
p = r"E:\代码项目文件\论文\paper\main_elsevier.tex"
with open(p, encoding="utf-8") as f:
    t = f.read()
# remove \journal line (CAS doesn't use it)
t = t.replace("\\journal{Computer Networks}\n", "")
# also remove the tsc macro block if it causes issues
with open(p, "w", encoding="utf-8") as f:
    f.write(t)
print("removed \\journal")

