// Educational AES-256 single-block implementation; not production crypto.
(function(root){
const mul=(a,b)=>{let r=0;while(b){if(b&1)r^=a;a=((a<<1)^((a&128)?283:0))&255;b>>=1}return r};
const pow=(a,n)=>{let r=1;while(n){if(n&1)r=mul(r,a);a=mul(a,a);n>>=1}return r};
const rot=(a,n)=>((a<<n)|(a>>(8-n)))&255;
const S=Array.from({length:256},(_,i)=>{let a=i?pow(i,254):0;return a^rot(a,1)^rot(a,2)^rot(a,3)^rot(a,4)^99});
const I=Array(256);S.forEach((v,i)=>I[v]=i);
const hex=a=>Array.from(a,x=>x.toString(16).padStart(2,'0')).join('');
function parse(s,n){s=s.replace(/\s/g,'');if(s.length!==n*2||!/^[0-9a-f]+$/i.test(s))throw Error('Expected '+n+' hexadecimal bytes');return s.match(/../g).map(x=>parseInt(x,16))}
function expand(k){let w=k.slice(),rc=1;while(w.length<240){let t=w.slice(-4),n=w.length;if(n%32===0){t.push(t.shift());t=t.map(x=>S[x]);t[0]^=rc;rc=mul(rc,2)}else if(n%32===16)t=t.map(x=>S[x]);for(let i=0;i<4;i++)w.push(w[n-32+i]^t[i])}return Array.from({length:15},(_,i)=>w.slice(i*16,i*16+16))}
function shift(s,inv){return s.map((_,i)=>{let r=i%4,c=i>>2;return s[4*((c+(inv?4-r:r))%4)+r]})}
function mix(s,inv){let a=inv?[14,11,13,9]:[2,3,1,1];return s.map((_,i)=>{let r=i%4,c=i>>2;return a.reduce((v,k,j)=>v^mul(k,s[4*c+(r+j)%4]),0)})}
function trace(input,key,decrypt=false){let s=parse(input,16),keys=expand(parse(key,32)),steps=[];const record=(round,op)=>steps.push({round,op,state:s.slice(),key:keys[round]});const add=r=>{s=s.map((v,i)=>v^keys[r][i]);record(r,'AddRoundKey')};record(decrypt?14:0,'Input');if(!decrypt){add(0);for(let r=1;r<=14;r++){s=s.map(x=>S[x]);record(r,'SubBytes');s=shift(s,false);record(r,'ShiftRows');if(r!==14){s=mix(s,false);record(r,'MixColumns')}add(r)}}else{add(14);for(let r=13;r>=0;r--){s=shift(s,true);record(r,'InvShiftRows');s=s.map(x=>I[x]);record(r,'InvSubBytes');add(r);if(r!==0){s=mix(s,true);record(r,'InvMixColumns')}}}return {steps,output:hex(s),keys}}
const api={trace,hex,parse,expand,S,I,mul};if(typeof module!=='undefined')module.exports=api;else root.AESLab=api;
})(globalThis);
