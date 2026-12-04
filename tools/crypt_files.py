# -*- coding: utf-8 -*-
# 자료 파일 암호화 도구 (GitHub Actions 가 실행). 사용법:
#   python3 tools/crypt_files.py new  파일...        새로 올라온 파일을 기본 비밀번호(PASSWORD)로 암호화
#   python3 tools/crypt_files.py all                 files 안의 암호화되지 않은 파일을 모두 PASSWORD 로 암호화
#   python3 tools/crypt_files.py rekey               OLD_PASSWORD 로 암호화된 파일을 PASSWORD 로 다시 암호화
# 형식: "ILE1" + salt(16) + iv(12) + AES-256-GCM(암호문+태그). 키 = PBKDF2-SHA256(비밀번호, salt, 200000).
import os, sys
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
from cryptography.exceptions import InvalidTag

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = os.path.join(ROOT, "files")
MAGIC = b"ILE1"
ITER = 200000
SKIP_EXT = (".txt", ".md", ".json", ".enc")


def key_of(pw, salt):
    return PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=salt, iterations=ITER).derive(pw.encode("utf-8"))


def encrypt_bytes(data, pw):
    salt, iv = os.urandom(16), os.urandom(12)
    return MAGIC + salt + iv + AESGCM(key_of(pw, salt)).encrypt(iv, data, None)


def decrypt_bytes(blob, pw):
    if blob[:4] != MAGIC:
        raise ValueError("형식이 다릅니다")
    salt, iv = blob[4:20], blob[20:32]
    return AESGCM(key_of(pw, salt)).decrypt(iv, blob[32:], None)


def need(name):
    v = os.environ.get(name, "")
    if not v:
        sys.exit("오류: GitHub Secrets 에 %s 가 없습니다." % name)
    return v


def cmd_new(paths):
    pw = need("PASSWORD")
    n = 0
    for p in paths:
        p = os.path.abspath(p)
        if not os.path.isfile(p) or p.lower().endswith(SKIP_EXT) or os.path.basename(p).startswith("."):
            continue
        if not p.startswith(FILES + os.sep):
            continue
        data = open(p, "rb").read()
        open(p + ".enc", "wb").write(encrypt_bytes(data, pw))
        os.remove(p)
        print("암호화:", os.path.relpath(p, ROOT))
        n += 1
    print("암호화 %d건" % n)


def cmd_all():
    paths = []
    for dp, dn, fn in os.walk(FILES):
        for f in sorted(fn):
            paths.append(os.path.join(dp, f))
    cmd_new(paths)


def cmd_rekey():
    old, new = need("OLD_PASSWORD"), need("PASSWORD")
    ok = skip = 0
    for dp, dn, fn in os.walk(FILES):
        for f in sorted(fn):
            if not f.lower().endswith(".enc"):
                continue
            p = os.path.join(dp, f)
            try:
                data = decrypt_bytes(open(p, "rb").read(), old)
            except (InvalidTag, ValueError):
                print("건너뜀(다른 비밀번호):", os.path.relpath(p, ROOT))
                skip += 1
                continue
            open(p, "wb").write(encrypt_bytes(data, new))
            print("교체:", os.path.relpath(p, ROOT))
            ok += 1
    print("교체 %d건, 건너뜀 %d건" % (ok, skip))


if __name__ == "__main__":
    if len(sys.argv) >= 2 and sys.argv[1] == "new":
        cmd_new(sys.argv[2:])
    elif len(sys.argv) == 2 and sys.argv[1] == "all":
        cmd_all()
    elif len(sys.argv) == 2 and sys.argv[1] == "rekey":
        cmd_rekey()
    else:
        sys.exit(__doc__)
