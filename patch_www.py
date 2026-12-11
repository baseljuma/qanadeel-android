import sys
p=sys.argv[1];t=open(p,encoding="utf-8").read()
C="function clean(o,d){d=d||0;if(d>4||o===null||typeof o!=='object')return undefined;const A=Array.isArray(o),r=A?[]:{};let n=0;for(const k of Object.keys(o)){if(++n>5000)break;if(k==='__proto__'||k==='constructor'||k==='prototype'||!/^[\\w\\-:.]{1,40}$/.test(k))continue;const v=o[k];let x;if(typeof v==='number')x=isFinite(v)?v:undefined;else if(typeof v==='boolean')x=v;else if(typeof v==='string')x=/^[\\w\\-:. ]{0,64}$/.test(v)?v:undefined;else if(v&&typeof v==='object')x=clean(v,d+1);if(x!==undefined){if(A)r.push(x);else r[k]=x}}if(!d){r.fs=Math.min(46,Math.max(20,+r.fs||28));r.lh=Math.min(2.7,Math.max(1.8,+r.lh||2.15));if(!['auto','light','ivory','night'].includes(r.paper))delete r.paper;if(!['ar','en'].includes(r.dig))delete r.dig}return r}"
P="default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; font-src 'self' data:; connect-src 'self'; worker-src 'self'; manifest-src 'self'; object-src 'none'; base-uri 'none'; form-action 'none'; frame-src 'none'"
if "function clean(" not in t:
    n=t.count("S=Object.assign(S,o)")
    assert n==2,("assign count",n)
    t=t.replace("S=Object.assign(S,o)","S=Object.assign(S,clean(o)||{})")
    assert "let S={" in t
    t=t.replace("let S={",C+"\nlet S={",1)
if "Content-Security-Policy" not in t:
    assert '<meta charset="utf-8">' in t
    t=t.replace('<meta charset="utf-8">','<meta charset="utf-8">\n<meta http-equiv="Content-Security-Policy" content="'+P+'">',1)
open(p,"w",encoding="utf-8").write(t)
print("patched",p,len(t))
