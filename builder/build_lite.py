#!/usr/bin/env python3
"""Local SV3DS BananaOS Lite v1.0 builder. Python 3.9+, stdlib only.
Requires the unmodified official SV3DS 0.1.226 CIA. No game resources included.
"""
import argparse, hashlib, json, struct
from pathlib import Path
ROOT=Path(__file__).resolve().parent
CIA_SHA='3e8f2b0d911f7779b9d3e378ab7ed20216f1698d4b9aa8f3df15f56078c6102c'
CODE_SHA='1c2c3cd0cd473e06514d6165f677a2c9f51fb6a931b4004598a5802e57e906df'
OUTPUT='Stardew_Valley_BananaOS_v1.0_Lite.3ds'
def sha(b):return hashlib.sha256(b).digest()
def get(b,o,fmt):return struct.unpack_from('<'+fmt,b,o)
def put(b,o,fmt,*v):struct.pack_into('<'+fmt,b,o,*v)
def pad(b,a=512):return b+bytes((-len(b))%a)
def require(condition,desc):
    if not condition:raise ValueError(desc)
def blz(data):
    h,add=get(data,len(data)-8,'II');o=bytearray(data)+bytearray(add)
    src=len(data)-(h>>24);end=len(data)-(h&0xffffff);dst=len(o)
    while src>end:
        src-=1;flags=o[src]
        for _ in range(8):
            if src<=end:break
            if flags&128:
                src-=2;v=o[src]|(o[src+1]<<8)
                for _ in range((v>>12)+3):
                    dst-=1;o[dst]=o[dst+(v&0xfff)+3]
            else:
                src-=1;dst-=1;o[dst]=o[src]
            flags<<=1
    require(dst==end,'BLZ boundary mismatch');return o
def cci(n):
    h=bytearray(0x4000);h[0x100:0x104]=b'NCSD'
    put(h,0x104,'I',max(128*1024*1024,1<<(len(n)+0x4000-1).bit_length())//512)
    h[0x108:0x110]=n[0x108:0x110];put(h,0x120,'II',0x20,len(n)//512)
    h[0x18d]=1;h[0x190:0x198]=n[0x108:0x110];put(h,0x200,'I',0xffffffff)
    h[0x1000:0x1008]=n[0x108:0x110];h[0x1100:0x1200]=n[0x100:0x200]
    h[0x1200:]=b'\xff'*(0x4000-0x1200);return h+n
def build(src):
    b=src.read_bytes();require(sha(b).hex()==CIA_SHA,'Expected exact official SV3DS 0.1.226 CIA (SHA256 mismatch).')
    off=0x3900;n=b[off:off+get(b,off+0x104,'I')[0]*512]
    require(n[0x100:0x104]==b'NCCH' and n[0x118:0x120][::-1].hex()=='000400000f5d3a00','Invalid NCCH/Title ID')
    require(get(n,0x1b0,'III')==(0,0,0),'Expected no RomFS')
    require(sha(n[0x200:0x600])==n[0x160:0x180],'ExHeader hash mismatch')
    exo,exs,_=get(n,0x1a0,'III');ex=n[exo*512:(exo+exs)*512];h=bytearray(ex[:512]);data=bytearray()
    require(sha(h)==n[0x1c0:0x1e0],'ExeFS header hash mismatch')
    patch=json.loads((ROOT/'patch.json').read_text())
    for i in range(10):
        nm=h[16*i:16*i+8].rstrip(b'\0')
        if not nm:continue
        pos,size=get(h,16*i+8,'II');item=ex[512+pos:512+pos+size]
        require(sha(item)==h[0x1e0-i*32:0x200-i*32],'ExeFS source member hash mismatch')
        if nm==b'.code':
            item=blz(item);require(len(item)==0x43c000 and sha(item).hex()==CODE_SHA,'Unexpected ARM executable')
            for rec in patch['changes']:
                at=rec['offset'];old=bytes.fromhex(rec['before']);new=bytes.fromhex(rec['after'])
                require(len(old)==len(new) and item[at:at+len(old)]==old,'Patch source mismatch')
                item[at:at+len(new)]=new
            require(sha(item).hex()==patch['code_sha256'],'Patched code hash mismatch')
        put(h,16*i+8,'II',len(data),len(item));h[0x1e0-i*32:0x200-i*32]=sha(item);data+=pad(item)
    out=bytearray(n[:exo*512])+h+data
    out[0x20d]&=~1;put(out,0x218,'I',patch['text_size']);out[0x160:0x180]=sha(out[0x200:0x600]);out[0x1c0:0x1e0]=sha(h)
    put(out,0x1a4,'I',(len(h)+len(data))//512);put(out,0x104,'I',len(out)//512)
    require(get(out,0x1b0,'III')==(0,0,0) and out[0x18f]&2,'RomFS unexpectedly enabled')
    return cci(out)
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('cia',type=Path);p.add_argument('output',type=Path,nargs='?',default=Path(OUTPUT));a=p.parse_args()
    out=build(a.cia);expected=json.loads((ROOT/'patch.json').read_text()).get('rom_sha256')
    if expected:require(sha(out).hex()==expected,'Final ROM hash mismatch')
    with a.output.open('xb') as f:f.write(out)
    require(sha(a.output.read_bytes())==sha(out),'Readback verification failed')
    print('SUCCESS:',a.output);print('SHA256:',sha(out).hex())
if __name__=='__main__':main()
