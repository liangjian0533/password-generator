# password-generator

随机密码生成工具。使用 Python `secrets` 模块生成密码，并提供四级基础强度评估。仅依赖 Python 标准库。

## 用法

```bash
# 生成一个 16 位密码
python generator.py

# 生成 5 个 20 位、不含符号的密码
python generator.py --length 20 --count 5 --no-symbol
```

强度评估依据长度、是否含大写字母、数字与符号四个维度。密码仅打印到终端，不写入任何文件。
