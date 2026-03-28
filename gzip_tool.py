#!/usr/bin/env python3
"""gzip_tool - Compress and decompress gzip files."""
import sys, gzip, os, pathlib

def fmt(b):
    for u in ['B','KB','MB','GB']:
        if b < 1024: return f"{b:.1f}{u}"
        b /= 1024

def compress(path, level=9, keep=False):
    out = path + '.gz'
    orig = os.path.getsize(path)
    with open(path, 'rb') as fi, gzip.open(out, 'wb', compresslevel=level) as fo:
        fo.write(fi.read())
    comp = os.path.getsize(out)
    ratio = (1 - comp/orig)*100 if orig else 0
    print(f"  {path} ({fmt(orig)}) -> {out} ({fmt(comp)}) [{ratio:.1f}% saved]")
    if not keep: os.remove(path)

def decompress(path, keep=False):
    out = path[:-3] if path.endswith('.gz') else path + '.out'
    with gzip.open(path, 'rb') as fi, open(out, 'wb') as fo:
        fo.write(fi.read())
    print(f"  {path} -> {out} ({fmt(os.path.getsize(out))})")
    if not keep: os.remove(path)

def info(path):
    with gzip.open(path, 'rb') as f: data = f.read()
    comp = os.path.getsize(path)
    print(f"  Compressed:   {fmt(comp)}")
    print(f"  Uncompressed: {fmt(len(data))}")
    print(f"  Ratio:        {(1-comp/len(data))*100:.1f}%")

def main():
    args = sys.argv[1:]
    if not args or '-h' in args:
        print("Usage: gzip_tool.py compress|decompress|info FILE [--keep] [-l LEVEL]"); return
    keep = '--keep' in args
    level = int(args[args.index('-l')+1]) if '-l' in args else 9
    files = [a for a in args[1:] if not a.startswith('-') and a != str(level)]
    if args[0] in ('c','compress'):
        for f in files: compress(f, level, keep)
    elif args[0] in ('d','decompress'):
        for f in files: decompress(f, keep)
    elif args[0] == 'info':
        for f in files: info(f)

if __name__ == '__main__': main()
