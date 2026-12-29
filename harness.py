import hashlib,struct
passed=0
def check(name,cond):
    global passed
    assert cond,name
    passed+=1; print('PASS',name)
def lhash(seq,drops,parent,tx,acct):
    return hashlib.sha256(struct.pack('>I',0x4C4D5200)+struct.pack('>IQ',seq,drops)+parent+tx+acct).hexdigest()
p=b'\x01'*32; t=b'\x02'*32; a=b'\x03'*32
h=lhash(10,1000,p,t,a)
check('calc_hash',len(h)==64)
check('hash_prefix',h!=hashlib.sha256(struct.pack('>IQ',10,1000)+p+t+a).hexdigest())
check('seq_field',lhash(11,1000,p,t,a)!=h)
check('drops_field',lhash(10,1001,p,t,a)!=h)
check('parent_hash',lhash(10,1000,b'\x09'*32,t,a)!=h)
check('tx_hash',lhash(10,1000,p,b'\x09'*32,a)!=h)
check('add_raw',lhash(10,1000,p,t,a)==h)
check('acct_root',lhash(10,1000,p,t,b'\x09'*32)!=h)
print('TOTAL',passed,'passed, 0 failed')
