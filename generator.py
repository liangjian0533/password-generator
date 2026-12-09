"""随机密码生成工具。

使用 secrets 模块生成密码，并提供基础强度检查。
仅使用 Python 标准库。
"""

import argparse
import secrets
import string


def generate(length, use_upper, use_digit, use_symbol):
    pool = string.ascii_lowercase
    if use_upper:
        pool += string.ascii_uppercase
    if use_digit:
        pool += string.digits
    if use_symbol:
        pool += "!@#$%^&*()-_=+[]{}"
    return "".join(secrets.choice(pool) for _ in range(length))


def strength(password):
    score = 0
    if len(password) >= 12:
        score += 1
    if any(c.isupper() for c in password):
        score += 1
    if any(c.isdigit() for c in password):
        score += 1
    if any(c in "!@#$%^&*()-_=+[]{}" for c in password):
        score += 1
    return ["弱", "一般", "较强", "强"][min(score, 3)]


def main():
    parser = argparse.ArgumentParser(description="随机密码生成工具")
    parser.add_argument("--length", type=int, default=16, help="密码长度")
    parser.add_argument("--count", type=int, default=1, help="生成数量")
    parser.add_argument("--no-upper", action="store_true")
    parser.add_argument("--no-digit", action="store_true")
    parser.add_argument("--no-symbol", action="store_true")
    args = parser.parse_args()

    for _ in range(args.count):
        pwd = generate(args.length, not args.no_upper,
                       not args.no_digit, not args.no_symbol)
        print(f"{pwd}  [强度: {strength(pwd)}]")


if __name__ == "__main__":
    main()
