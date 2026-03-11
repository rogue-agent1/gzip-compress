#!/usr/bin/env python3
"""gzip_tool - Gzip compress/decompress. Zero deps."""
import sys,gzip,os
def main():
    if len(sys.argv)<2:print('Usage: gzip_tool.py <compress|decompress|info> <file>');sys.exit(1)
    cmd=sys.argv[1];fn=sys.argv[2]
    if cmd=='compress':
        out=fn+'.gz'
        with open(fn,'rb') as f,gzip.open(out,'wb') as g:g.write(f.read())
        orig=os.path.getsize(fn);comp=os.path.getsize(out)
        print(f'{fn} → {out} ({orig:,} → {comp:,}, {(1-comp/orig)*100:.0f}% saved)')
    elif cmd=='decompress':
        out=fn.replace('.gz','') if fn.endswith('.gz') else fn+'.out'
        with gzip.open(fn,'rb') as g,open(out,'wb') as f:f.write(g.read())
        print(f'{fn} → {out} ({os.path.getsize(out):,} bytes)')
    elif cmd=='info':
        with gzip.open(fn,'rb') as g:data=g.read()
        print(f'Compressed:   {os.path.getsize(fn):,} bytes')
        print(f'Uncompressed: {len(data):,} bytes')
        print(f'Ratio:        {(1-os.path.getsize(fn)/len(data))*100:.0f}%')
if __name__=='__main__':main()
