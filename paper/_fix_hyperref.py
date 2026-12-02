import sys
sys.stdout.reconfigure(encoding="utf-8")
p = r"E:\代码项目文件\论文\paper\main_elsevier.tex"
with open(p, encoding="utf-8") as f:
    t = f.read()
# remove hyperref line
old = "\\usepackage[hidelinks]{hyperref}"
if old in t:
    t = t.replace(old, "% hyperref loaded by cas-common.sty")
    with open(p, "w", encoding="utf-8") as f:
        f.write(t)
    print("removed hyperref")
else:
    print("hyperref line not found")
    for i, line in enumerate(t.splitlines(), 1):
        if "hyperref" in line:
            print(f"  {i}: {line}")

