var xg=Object.create;var qf=Object.defineProperty;var vg=Object.getOwnPropertyDescriptor;var yg=Object.getOwnPropertyNames;var _g=Object.getPrototypeOf,Mg=Object.prototype.hasOwnProperty;var wg=(i,e)=>()=>{try{return e||i((e={exports:{}}).exports,e),e.exports}catch(t){throw e=0,t}};var Sg=(i,e,t,n)=>{if(e&&typeof e=="object"||typeof e=="function")for(let a of yg(e))!Mg.call(i,a)&&a!==t&&qf(i,a,{get:()=>e[a],enumerable:!(n=vg(e,a))||n.enumerable});return i};var Ag=(i,e,t)=>(t=i!=null?xg(_g(i)):{},Sg(e||!i||!i.__esModule?qf(t,"default",{value:i,enumerable:!0}):t,i));var $0=wg((BA,Q0)=>{function T_(i,e=!1){let t=new DataView(i.buffer,i.byteOffset,i.byteLength);if(t.getUint32(0,!0)!==1179937895)throw Error("Expected GLB");let n=t.getUint32(12,!0),a=JSON.parse(new TextDecoder().decode(i.subarray(20,20+n))),r=28+n,s=new Set,o={SCALAR:1,VEC2:2,VEC3:3,VEC4:4};for(let c of a.accessors){let l=c.bufferView;if(l==null||s.has(l)||c.byteOffset||!o[c.type])continue;let d=o[c.type],f=a.bufferViews[l],h={5121:1,5123:2,5125:4,5126:4}[c.componentType],p=c.count,b=f.byteLength;if(!h||p*d*h!==b||b<64||f.byteStride)continue;s.add(l);let g=r+f.byteOffset,u=i.subarray(g,g+b),m=Uint8Array.from(u);for(let v=0;v<d;v++){let M=0;for(let _=0,S=v*h,w=v*p*h;_<p;_++,S+=d*h,w++){if(h===1){e?u[S]=m[w]:u[w]=m[S];continue}if(e){let x=m[w]|m[w+p]<<8;h===4&&(x|=m[w+2*p]<<16|m[w+3*p]<<24);let y=M+(x>>>1^-(x&1))|0;u[S]=y,u[S+1]=y>>>8,h===4&&(u[S+2]=y>>>16,u[S+3]=y>>>24),M=y}else{let x=m[S]|m[S+1]<<8;h===4&&(x|=m[S+2]<<16|m[S+3]<<24);let y=x-M|0;h===2&&(y=y<<16>>16);let A=y<<1^y>>31;u[w]=A,u[w+p]=A>>>8,h===4&&(u[w+2*p]=A>>>16,u[w+3*p]=A>>>24),M=x}}}}return i}Q0.exports={meshStreams:T_}});var Nu=0,jd=1,Uu=2;var lr=1,Ou=2,ls=3,Bi=0,Mn=1,yt=2,dr=0,ds=1,mo=2,Wd=3,qd=4,Xc=5;var ba=100,Bu=101,zu=102,Hu=103,Gu=104,Vu=200,bo=201,ju=202,Wu=203,Xd=204,Kd=205,qu=206,Xu=207,Ku=208,Ju=209,Yu=210,Zu=211,Qu=212,$u=213,ep=214,Sc=0,Ac=1,Tc=2,Xr=3,Ec=4,Rc=5,Cc=6,Ic=7,Jd=0,tp=1,np=2,zi=0,Yd=1,Zd=2,Qd=3,go=4,$d=5,eh=6,th=7,Pd="attached",ip="detached",nh=300,ga=301,Ua=302,Oa=303,xo=304,bn=1e3,ii=1001,Kr=1002,bt=1003,hs=1004;var vo=1005;var Vt=1006,Kc=1007;var si=1008;var Pn=1009,ih=1010,ah=1011,fs=1012,Jc=1013,jn=1014,Wn=1015,wn=1016,Yc=1017,Zc=1018,hr=1020,rh=35902,sh=35899,oh=1021,ch=1022,oi=1023,Di=1026,Hi=1027,us=1028,Qc=1029,Gi=1030,$c=1031;var el=1033,yo=33776,_o=33777,Mo=33778,wo=33779,tl=35840,nl=35841,il=35842,al=35843,rl=36196,sl=37492,ol=37496,cl=37488,ll=37489,So=37490,dl=37491,hl=37808,fl=37809,ul=37810,pl=37811,ml=37812,bl=37813,gl=37814,xl=37815,vl=37816,yl=37817,_l=37818,Ml=37819,wl=37820,Sl=37821,Al=36492,Tl=36494,El=36495,Rl=36283,Cl=36284,Ao=36285,Il=36286;var Qa=2300,$a=2301,Mc=2302,Ld=2303,Dd=2400,Fd=2401,Nd=2402,ap=2500;var lh=0,To=1,ps=2,rp=3200;var kl=0,sp=1,xa="",kt="srgb",Bn="srgb-linear",Js="linear",At="srgb";var wc=7680;var op=519,cp=512,lp=513,dp=514,dh=515,hp=516,fp=517,hh=518,fh=519,uh=35044;var ph="300 es",ai=2e3,Jr=2001;function Tg(i){for(let e=i.length-1;e>=0;--e)if(i[e]>=65535)return!0;return!1}var Eg={Int8Array,Uint8Array,Uint8ClampedArray,Int16Array,Uint16Array,Int32Array,Uint32Array,Float32Array,Float64Array};typeof Float16Array<"u"&&(Eg.Float16Array=Float16Array);function Rg(i){return ArrayBuffer.isView(i)&&!(i instanceof DataView)}function Yr(i){return document.createElementNS("http://www.w3.org/1999/xhtml",i)}function up(){let i=Yr("canvas");return i.style.display="block",i}var Xf={},Zr=null;function Ys(...i){let e="THREE."+i.shift();Zr?Zr("log",e,...i):console.log(e,...i)}function pp(i){let e=i[0];if(typeof e=="string"&&e.startsWith("TSL:")){let t=i[1];t&&t.isStackTrace?i[0]+=" "+t.getLocation():i[1]='Stack trace not available. Enable "THREE.Node.captureStackTrace" to capture stack traces.'}return i}function Oe(...i){i=pp(i);let e="THREE."+i.shift();if(Zr)Zr("warn",e,...i);else{let t=i[0];t&&t.isStackTrace?console.warn(t.getError(e)):console.warn(e,...i)}}function Je(...i){i=pp(i);let e="THREE."+i.shift();if(Zr)Zr("error",e,...i);else{let t=i[0];t&&t.isStackTrace?console.error(t.getError(e)):console.error(e,...i)}}function ri(...i){let e=i.join(" ");e in Xf||(Xf[e]=!0,Oe(...i))}function mp(i,e,t){return new Promise(function(n,a){function r(){switch(i.clientWaitSync(e,i.SYNC_FLUSH_COMMANDS_BIT,0)){case i.WAIT_FAILED:a();break;case i.TIMEOUT_EXPIRED:setTimeout(r,t);break;default:n()}}setTimeout(r,t)})}var bp={[Sc]:Sc,[Tc]:Cc,[Ec]:Ec,[Xr]:Rc,[Ac]:Ac,[Cc]:Tc,[Ic]:Ic,[Rc]:Xr},Fi=class{addEventListener(e,t){this._listeners===void 0&&(this._listeners={});let n=this._listeners;n[e]===void 0&&(n[e]=[]),n[e].indexOf(t)===-1&&n[e].push(t)}hasEventListener(e,t){let n=this._listeners;return n===void 0?!1:n[e]!==void 0&&n[e].indexOf(t)!==-1}removeEventListener(e,t){let n=this._listeners;if(n===void 0)return;let a=n[e];if(a!==void 0){let r=a.indexOf(t);r!==-1&&a.splice(r,1)}}dispatchEvent(e){let t=this._listeners;if(t===void 0)return;let n=t[e.type];if(n!==void 0){e.target=this;let a=n.slice(0);for(let r=0,s=a.length;r<s;r++)a[r].call(this,e);e.target=null}}},In=["00","01","02","03","04","05","06","07","08","09","0a","0b","0c","0d","0e","0f","10","11","12","13","14","15","16","17","18","19","1a","1b","1c","1d","1e","1f","20","21","22","23","24","25","26","27","28","29","2a","2b","2c","2d","2e","2f","30","31","32","33","34","35","36","37","38","39","3a","3b","3c","3d","3e","3f","40","41","42","43","44","45","46","47","48","49","4a","4b","4c","4d","4e","4f","50","51","52","53","54","55","56","57","58","59","5a","5b","5c","5d","5e","5f","60","61","62","63","64","65","66","67","68","69","6a","6b","6c","6d","6e","6f","70","71","72","73","74","75","76","77","78","79","7a","7b","7c","7d","7e","7f","80","81","82","83","84","85","86","87","88","89","8a","8b","8c","8d","8e","8f","90","91","92","93","94","95","96","97","98","99","9a","9b","9c","9d","9e","9f","a0","a1","a2","a3","a4","a5","a6","a7","a8","a9","aa","ab","ac","ad","ae","af","b0","b1","b2","b3","b4","b5","b6","b7","b8","b9","ba","bb","bc","bd","be","bf","c0","c1","c2","c3","c4","c5","c6","c7","c8","c9","ca","cb","cc","cd","ce","cf","d0","d1","d2","d3","d4","d5","d6","d7","d8","d9","da","db","dc","dd","de","df","e0","e1","e2","e3","e4","e5","e6","e7","e8","e9","ea","eb","ec","ed","ee","ef","f0","f1","f2","f3","f4","f5","f6","f7","f8","f9","fa","fb","fc","fd","fe","ff"],Kf=1234567,Xs=Math.PI/180,er=180/Math.PI;function Vi(){let i=Math.random()*4294967295|0,e=Math.random()*4294967295|0,t=Math.random()*4294967295|0,n=Math.random()*4294967295|0;return(In[i&255]+In[i>>8&255]+In[i>>16&255]+In[i>>24&255]+"-"+In[e&255]+In[e>>8&255]+"-"+In[e>>16&15|64]+In[e>>24&255]+"-"+In[t&63|128]+In[t>>8&255]+"-"+In[t>>16&255]+In[t>>24&255]+In[n&255]+In[n>>8&255]+In[n>>16&255]+In[n>>24&255]).toLowerCase()}function lt(i,e,t){return Math.max(e,Math.min(t,i))}function mh(i,e){return(i%e+e)%e}function Cg(i,e,t,n,a){return n+(i-e)*(a-n)/(t-e)}function Ig(i,e,t){return i!==e?(t-i)/(e-i):0}function Ks(i,e,t){return(1-t)*i+t*e}function kg(i,e,t,n){return Ks(i,e,1-Math.exp(-t*n))}function Pg(i,e=1){return e-Math.abs(mh(i,e*2)-e)}function Lg(i,e,t){return i<=e?0:i>=t?1:(i=(i-e)/(t-e),i*i*(3-2*i))}function Dg(i,e,t){return i<=e?0:i>=t?1:(i=(i-e)/(t-e),i*i*i*(i*(i*6-15)+10))}function Fg(i,e){return i+Math.floor(Math.random()*(e-i+1))}function Ng(i,e){return i+Math.random()*(e-i)}function Ug(i){return i*(.5-Math.random())}function Og(i){i!==void 0&&(Kf=i);let e=Kf+=1831565813;return e=Math.imul(e^e>>>15,e|1),e^=e+Math.imul(e^e>>>7,e|61),((e^e>>>14)>>>0)/4294967296}function Bg(i){return i*Xs}function zg(i){return i*er}function Hg(i){return i>0&&Number.isInteger(i)&&2**Math.round(Math.log2(i))===i}function Gg(i){return Math.pow(2,Math.ceil(Math.log2(i)))}function Eo(i){return Math.pow(2,Math.floor(Math.log2(i)))}function Vg(i,e,t,n,a){let r=Math.cos,s=Math.sin,o=r(t/2),c=s(t/2),l=r((e+n)/2),d=s((e+n)/2),f=r((e-n)/2),h=s((e-n)/2),p=r((n-e)/2),b=s((n-e)/2);switch(a){case"XYX":i.set(o*d,c*f,c*h,o*l);break;case"YZY":i.set(c*h,o*d,c*f,o*l);break;case"ZXZ":i.set(c*f,c*h,o*d,o*l);break;case"XZX":i.set(o*d,c*b,c*p,o*l);break;case"YXY":i.set(c*p,o*d,c*b,o*l);break;case"ZYZ":i.set(c*b,c*p,o*d,o*l);break;default:Oe("MathUtils: .setQuaternionFromProperEuler() encountered an unknown order: "+a)}}function Pl(i){switch(i.constructor){case Uint32Array:return 4294967295;case Uint16Array:return 65535;case Uint8Array:case Uint8ClampedArray:return 255;case Int32Array:return 2147483647;case Int16Array:return 32767;case Int8Array:return 127;default:return}}function bh(i,e){if(e.constructor===Float32Array||typeof Float16Array<"u"&&e.constructor===Float16Array)return i;let t=Pl(e);if(t===void 0)throw new Error("THREE.MathUtils: Invalid component type.");return Math.max(i/t,-1)}function gh(i,e){if(e.constructor===Float32Array||typeof Float16Array<"u"&&e.constructor===Float16Array)return i;let t=Pl(e);if(t===void 0)throw new Error("THREE.MathUtils: Invalid component type.");return Math.round(i*t)}var _t={DEG2RAD:Xs,RAD2DEG:er,generateUUID:Vi,clamp:lt,euclideanModulo:mh,mapLinear:Cg,inverseLerp:Ig,lerp:Ks,damp:kg,pingpong:Pg,smoothstep:Lg,smootherstep:Dg,randInt:Fg,randFloat:Ng,randFloatSpread:Ug,seededRandom:Og,degToRad:Bg,radToDeg:zg,isPowerOfTwo:Hg,ceilPowerOfTwo:Gg,floorPowerOfTwo:Eo,setQuaternionFromProperEuler:Vg,normalize:gh,denormalize:bh},Be=class{static{this.prototype.isVector2=!0}constructor(e=0,t=0){this.x=e,this.y=t}get width(){return this.x}set width(e){this.x=e}get height(){return this.y}set height(e){this.y=e}set(e,t){return this.x=e,this.y=t,this}setScalar(e){return this.x=e,this.y=e,this}setX(e){return this.x=e,this}setY(e){return this.y=e,this}setComponent(e,t){switch(e){case 0:this.x=t;break;case 1:this.y=t;break;default:throw new Error("THREE.Vector2: index is out of range: "+e)}return this}getComponent(e){switch(e){case 0:return this.x;case 1:return this.y;default:throw new Error("THREE.Vector2: index is out of range: "+e)}}clone(){return new this.constructor(this.x,this.y)}copy(e){return this.x=e.x,this.y=e.y,this}add(e){return this.x+=e.x,this.y+=e.y,this}addScalar(e){return this.x+=e,this.y+=e,this}addVectors(e,t){return this.x=e.x+t.x,this.y=e.y+t.y,this}addScaledVector(e,t){return this.x+=e.x*t,this.y+=e.y*t,this}sub(e){return this.x-=e.x,this.y-=e.y,this}subScalar(e){return this.x-=e,this.y-=e,this}subVectors(e,t){return this.x=e.x-t.x,this.y=e.y-t.y,this}multiply(e){return this.x*=e.x,this.y*=e.y,this}multiplyScalar(e){return this.x*=e,this.y*=e,this}divide(e){return this.x/=e.x,this.y/=e.y,this}divideScalar(e){return this.multiplyScalar(1/e)}applyMatrix3(e){let t=this.x,n=this.y,a=e.elements;return this.x=a[0]*t+a[3]*n+a[6],this.y=a[1]*t+a[4]*n+a[7],this}min(e){return this.x=Math.min(this.x,e.x),this.y=Math.min(this.y,e.y),this}max(e){return this.x=Math.max(this.x,e.x),this.y=Math.max(this.y,e.y),this}clamp(e,t){return this.x=lt(this.x,e.x,t.x),this.y=lt(this.y,e.y,t.y),this}clampScalar(e,t){return this.x=lt(this.x,e,t),this.y=lt(this.y,e,t),this}clampLength(e,t){let n=this.length();return this.divideScalar(n||1).multiplyScalar(lt(n,e,t))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this}negate(){return this.x=-this.x,this.y=-this.y,this}dot(e){return this.x*e.x+this.y*e.y}cross(e){return this.x*e.y-this.y*e.x}lengthSq(){return this.x*this.x+this.y*this.y}length(){return Math.sqrt(this.x*this.x+this.y*this.y)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)}normalize(){return this.divideScalar(this.length()||1)}angle(){return Math.atan2(-this.y,-this.x)+Math.PI}angleTo(e){let t=Math.sqrt(this.lengthSq()*e.lengthSq());if(t===0)return Math.PI/2;let n=this.dot(e)/t;return Math.acos(lt(n,-1,1))}distanceTo(e){return Math.sqrt(this.distanceToSquared(e))}distanceToSquared(e){let t=this.x-e.x,n=this.y-e.y;return t*t+n*n}manhattanDistanceTo(e){return Math.abs(this.x-e.x)+Math.abs(this.y-e.y)}setLength(e){return this.normalize().multiplyScalar(e)}lerp(e,t){return this.x+=(e.x-this.x)*t,this.y+=(e.y-this.y)*t,this}lerpVectors(e,t,n){return this.x=e.x+(t.x-e.x)*n,this.y=e.y+(t.y-e.y)*n,this}equals(e){return e.x===this.x&&e.y===this.y}fromArray(e,t=0){return this.x=e[t],this.y=e[t+1],this}toArray(e=[],t=0){return e[t]=this.x,e[t+1]=this.y,e}fromBufferAttribute(e,t){return this.x=e.getX(t),this.y=e.getY(t),this}rotateAround(e,t){let n=Math.cos(t),a=Math.sin(t),r=this.x-e.x,s=this.y-e.y;return this.x=r*n-s*a+e.x,this.y=r*a+s*n+e.y,this}random(){return this.x=Math.random(),this.y=Math.random(),this}*[Symbol.iterator](){yield this.x,yield this.y}},zn=class{constructor(e=0,t=0,n=0,a=1){this.isQuaternion=!0,this._x=e,this._y=t,this._z=n,this._w=a}static slerpFlat(e,t,n,a,r,s,o){let c=n[a+0],l=n[a+1],d=n[a+2],f=n[a+3],h=r[s+0],p=r[s+1],b=r[s+2],g=r[s+3];if(f!==g||c!==h||l!==p||d!==b){let u=c*h+l*p+d*b+f*g;u<0&&(h=-h,p=-p,b=-b,g=-g,u=-u);let m=1-o;if(u<.9995){let v=Math.acos(u),M=Math.sin(v);m=Math.sin(m*v)/M,o=Math.sin(o*v)/M,c=c*m+h*o,l=l*m+p*o,d=d*m+b*o,f=f*m+g*o}else{c=c*m+h*o,l=l*m+p*o,d=d*m+b*o,f=f*m+g*o;let v=1/Math.sqrt(c*c+l*l+d*d+f*f);c*=v,l*=v,d*=v,f*=v}}e[t]=c,e[t+1]=l,e[t+2]=d,e[t+3]=f}static multiplyQuaternionsFlat(e,t,n,a,r,s){let o=n[a],c=n[a+1],l=n[a+2],d=n[a+3],f=r[s],h=r[s+1],p=r[s+2],b=r[s+3];return e[t]=o*b+d*f+c*p-l*h,e[t+1]=c*b+d*h+l*f-o*p,e[t+2]=l*b+d*p+o*h-c*f,e[t+3]=d*b-o*f-c*h-l*p,e}get x(){return this._x}set x(e){this._x=e,this._onChangeCallback()}get y(){return this._y}set y(e){this._y=e,this._onChangeCallback()}get z(){return this._z}set z(e){this._z=e,this._onChangeCallback()}get w(){return this._w}set w(e){this._w=e,this._onChangeCallback()}set(e,t,n,a){return this._x=e,this._y=t,this._z=n,this._w=a,this._onChangeCallback(),this}clone(){return new this.constructor(this._x,this._y,this._z,this._w)}copy(e){return this._x=e.x,this._y=e.y,this._z=e.z,this._w=e.w,this._onChangeCallback(),this}setFromEuler(e,t=!0){let n=e._x,a=e._y,r=e._z,s=e._order,o=Math.cos,c=Math.sin,l=o(n/2),d=o(a/2),f=o(r/2),h=c(n/2),p=c(a/2),b=c(r/2);switch(s){case"XYZ":this._x=h*d*f+l*p*b,this._y=l*p*f-h*d*b,this._z=l*d*b+h*p*f,this._w=l*d*f-h*p*b;break;case"YXZ":this._x=h*d*f+l*p*b,this._y=l*p*f-h*d*b,this._z=l*d*b-h*p*f,this._w=l*d*f+h*p*b;break;case"ZXY":this._x=h*d*f-l*p*b,this._y=l*p*f+h*d*b,this._z=l*d*b+h*p*f,this._w=l*d*f-h*p*b;break;case"ZYX":this._x=h*d*f-l*p*b,this._y=l*p*f+h*d*b,this._z=l*d*b-h*p*f,this._w=l*d*f+h*p*b;break;case"YZX":this._x=h*d*f+l*p*b,this._y=l*p*f+h*d*b,this._z=l*d*b-h*p*f,this._w=l*d*f-h*p*b;break;case"XZY":this._x=h*d*f-l*p*b,this._y=l*p*f-h*d*b,this._z=l*d*b+h*p*f,this._w=l*d*f+h*p*b;break;default:Oe("Quaternion: .setFromEuler() encountered an unknown order: "+s)}return t===!0&&this._onChangeCallback(),this}setFromAxisAngle(e,t){let n=t/2,a=Math.sin(n);return this._x=e.x*a,this._y=e.y*a,this._z=e.z*a,this._w=Math.cos(n),this._onChangeCallback(),this}setFromRotationMatrix(e){let t=e.elements,n=t[0],a=t[4],r=t[8],s=t[1],o=t[5],c=t[9],l=t[2],d=t[6],f=t[10],h=n+o+f;if(h>0){let p=.5/Math.sqrt(h+1);this._w=.25/p,this._x=(d-c)*p,this._y=(r-l)*p,this._z=(s-a)*p}else if(n>o&&n>f){let p=2*Math.sqrt(1+n-o-f);this._w=(d-c)/p,this._x=.25*p,this._y=(a+s)/p,this._z=(r+l)/p}else if(o>f){let p=2*Math.sqrt(1+o-n-f);this._w=(r-l)/p,this._x=(a+s)/p,this._y=.25*p,this._z=(c+d)/p}else{let p=2*Math.sqrt(1+f-n-o);this._w=(s-a)/p,this._x=(r+l)/p,this._y=(c+d)/p,this._z=.25*p}return this._onChangeCallback(),this}setFromUnitVectors(e,t){let n=e.dot(t)+1;return n<1e-8?(n=0,Math.abs(e.x)>Math.abs(e.z)?(this._x=-e.y,this._y=e.x,this._z=0,this._w=n):(this._x=0,this._y=-e.z,this._z=e.y,this._w=n)):(this._x=e.y*t.z-e.z*t.y,this._y=e.z*t.x-e.x*t.z,this._z=e.x*t.y-e.y*t.x,this._w=n),this.normalize()}angleTo(e){return 2*Math.acos(Math.abs(lt(this.dot(e),-1,1)))}rotateTowards(e,t){let n=this.angleTo(e);if(n===0)return this;let a=Math.min(1,t/n);return this.slerp(e,a),this}identity(){return this.set(0,0,0,1)}invert(){return this.conjugate()}conjugate(){return this._x*=-1,this._y*=-1,this._z*=-1,this._onChangeCallback(),this}dot(e){return this._x*e._x+this._y*e._y+this._z*e._z+this._w*e._w}lengthSq(){return this._x*this._x+this._y*this._y+this._z*this._z+this._w*this._w}length(){return Math.sqrt(this._x*this._x+this._y*this._y+this._z*this._z+this._w*this._w)}normalize(){let e=this.length();return e===0?(this._x=0,this._y=0,this._z=0,this._w=1):(e=1/e,this._x=this._x*e,this._y=this._y*e,this._z=this._z*e,this._w=this._w*e),this._onChangeCallback(),this}multiply(e){return this.multiplyQuaternions(this,e)}premultiply(e){return this.multiplyQuaternions(e,this)}multiplyQuaternions(e,t){let n=e._x,a=e._y,r=e._z,s=e._w,o=t._x,c=t._y,l=t._z,d=t._w;return this._x=n*d+s*o+a*l-r*c,this._y=a*d+s*c+r*o-n*l,this._z=r*d+s*l+n*c-a*o,this._w=s*d-n*o-a*c-r*l,this._onChangeCallback(),this}slerp(e,t){let n=e._x,a=e._y,r=e._z,s=e._w,o=this.dot(e);o<0&&(n=-n,a=-a,r=-r,s=-s,o=-o);let c=1-t;if(o<.9995){let l=Math.acos(o),d=Math.sin(l);c=Math.sin(c*l)/d,t=Math.sin(t*l)/d,this._x=this._x*c+n*t,this._y=this._y*c+a*t,this._z=this._z*c+r*t,this._w=this._w*c+s*t,this._onChangeCallback()}else this._x=this._x*c+n*t,this._y=this._y*c+a*t,this._z=this._z*c+r*t,this._w=this._w*c+s*t,this.normalize();return this}slerpQuaternions(e,t,n){return this.copy(e).slerp(t,n)}random(){let e=2*Math.PI*Math.random(),t=2*Math.PI*Math.random(),n=Math.random(),a=Math.sqrt(1-n),r=Math.sqrt(n);return this.set(a*Math.sin(e),a*Math.cos(e),r*Math.sin(t),r*Math.cos(t))}equals(e){return e._x===this._x&&e._y===this._y&&e._z===this._z&&e._w===this._w}fromArray(e,t=0){return this._x=e[t],this._y=e[t+1],this._z=e[t+2],this._w=e[t+3],this._onChangeCallback(),this}toArray(e=[],t=0){return e[t]=this._x,e[t+1]=this._y,e[t+2]=this._z,e[t+3]=this._w,e}fromBufferAttribute(e,t){return this._x=e.getX(t),this._y=e.getY(t),this._z=e.getZ(t),this._w=e.getW(t),this._onChangeCallback(),this}toJSON(){return this.toArray()}_onChange(e){return this._onChangeCallback=e,this}_onChangeCallback(){}*[Symbol.iterator](){yield this._x,yield this._y,yield this._z,yield this._w}},N=class{static{this.prototype.isVector3=!0}constructor(e=0,t=0,n=0){this.x=e,this.y=t,this.z=n}set(e,t,n){return n===void 0&&(n=this.z),this.x=e,this.y=t,this.z=n,this}setScalar(e){return this.x=e,this.y=e,this.z=e,this}setX(e){return this.x=e,this}setY(e){return this.y=e,this}setZ(e){return this.z=e,this}setComponent(e,t){switch(e){case 0:this.x=t;break;case 1:this.y=t;break;case 2:this.z=t;break;default:throw new Error("THREE.Vector3: index is out of range: "+e)}return this}getComponent(e){switch(e){case 0:return this.x;case 1:return this.y;case 2:return this.z;default:throw new Error("THREE.Vector3: index is out of range: "+e)}}clone(){return new this.constructor(this.x,this.y,this.z)}copy(e){return this.x=e.x,this.y=e.y,this.z=e.z,this}add(e){return this.x+=e.x,this.y+=e.y,this.z+=e.z,this}addScalar(e){return this.x+=e,this.y+=e,this.z+=e,this}addVectors(e,t){return this.x=e.x+t.x,this.y=e.y+t.y,this.z=e.z+t.z,this}addScaledVector(e,t){return this.x+=e.x*t,this.y+=e.y*t,this.z+=e.z*t,this}sub(e){return this.x-=e.x,this.y-=e.y,this.z-=e.z,this}subScalar(e){return this.x-=e,this.y-=e,this.z-=e,this}subVectors(e,t){return this.x=e.x-t.x,this.y=e.y-t.y,this.z=e.z-t.z,this}multiply(e){return this.x*=e.x,this.y*=e.y,this.z*=e.z,this}multiplyScalar(e){return this.x*=e,this.y*=e,this.z*=e,this}multiplyVectors(e,t){return this.x=e.x*t.x,this.y=e.y*t.y,this.z=e.z*t.z,this}applyEuler(e){return this.applyQuaternion(Jf.setFromEuler(e))}applyAxisAngle(e,t){return this.applyQuaternion(Jf.setFromAxisAngle(e,t))}applyMatrix3(e){let t=this.x,n=this.y,a=this.z,r=e.elements;return this.x=r[0]*t+r[3]*n+r[6]*a,this.y=r[1]*t+r[4]*n+r[7]*a,this.z=r[2]*t+r[5]*n+r[8]*a,this}applyNormalMatrix(e){return this.applyMatrix3(e).normalize()}applyMatrix4(e){let t=this.x,n=this.y,a=this.z,r=e.elements,s=1/(r[3]*t+r[7]*n+r[11]*a+r[15]);return this.x=(r[0]*t+r[4]*n+r[8]*a+r[12])*s,this.y=(r[1]*t+r[5]*n+r[9]*a+r[13])*s,this.z=(r[2]*t+r[6]*n+r[10]*a+r[14])*s,this}applyQuaternion(e){let t=this.x,n=this.y,a=this.z,r=e.x,s=e.y,o=e.z,c=e.w,l=2*(s*a-o*n),d=2*(o*t-r*a),f=2*(r*n-s*t);return this.x=t+c*l+s*f-o*d,this.y=n+c*d+o*l-r*f,this.z=a+c*f+r*d-s*l,this}project(e){return this.applyMatrix4(e.matrixWorldInverse).applyMatrix4(e.projectionMatrix)}unproject(e){return this.applyMatrix4(e.projectionMatrixInverse).applyMatrix4(e.matrixWorld)}transformDirection(e){let t=this.x,n=this.y,a=this.z,r=e.elements;return this.x=r[0]*t+r[4]*n+r[8]*a,this.y=r[1]*t+r[5]*n+r[9]*a,this.z=r[2]*t+r[6]*n+r[10]*a,this.normalize()}divide(e){return this.x/=e.x,this.y/=e.y,this.z/=e.z,this}divideScalar(e){return this.multiplyScalar(1/e)}min(e){return this.x=Math.min(this.x,e.x),this.y=Math.min(this.y,e.y),this.z=Math.min(this.z,e.z),this}max(e){return this.x=Math.max(this.x,e.x),this.y=Math.max(this.y,e.y),this.z=Math.max(this.z,e.z),this}clamp(e,t){return this.x=lt(this.x,e.x,t.x),this.y=lt(this.y,e.y,t.y),this.z=lt(this.z,e.z,t.z),this}clampScalar(e,t){return this.x=lt(this.x,e,t),this.y=lt(this.y,e,t),this.z=lt(this.z,e,t),this}clampLength(e,t){let n=this.length();return this.divideScalar(n||1).multiplyScalar(lt(n,e,t))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this.z=Math.floor(this.z),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this.z=Math.ceil(this.z),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this.z=Math.round(this.z),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this.z=Math.trunc(this.z),this}negate(){return this.x=-this.x,this.y=-this.y,this.z=-this.z,this}dot(e){return this.x*e.x+this.y*e.y+this.z*e.z}lengthSq(){return this.x*this.x+this.y*this.y+this.z*this.z}length(){return Math.sqrt(this.x*this.x+this.y*this.y+this.z*this.z)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)+Math.abs(this.z)}normalize(){return this.divideScalar(this.length()||1)}setLength(e){return this.normalize().multiplyScalar(e)}lerp(e,t){return this.x+=(e.x-this.x)*t,this.y+=(e.y-this.y)*t,this.z+=(e.z-this.z)*t,this}lerpVectors(e,t,n){return this.x=e.x+(t.x-e.x)*n,this.y=e.y+(t.y-e.y)*n,this.z=e.z+(t.z-e.z)*n,this}cross(e){return this.crossVectors(this,e)}crossVectors(e,t){let n=e.x,a=e.y,r=e.z,s=t.x,o=t.y,c=t.z;return this.x=a*c-r*o,this.y=r*s-n*c,this.z=n*o-a*s,this}projectOnVector(e){let t=e.lengthSq();if(t===0)return this.set(0,0,0);let n=e.dot(this)/t;return this.copy(e).multiplyScalar(n)}projectOnPlane(e){return sd.copy(this).projectOnVector(e),this.sub(sd)}reflect(e){return this.sub(sd.copy(e).multiplyScalar(2*this.dot(e)))}angleTo(e){let t=Math.sqrt(this.lengthSq()*e.lengthSq());if(t===0)return Math.PI/2;let n=this.dot(e)/t;return Math.acos(lt(n,-1,1))}distanceTo(e){return Math.sqrt(this.distanceToSquared(e))}distanceToSquared(e){let t=this.x-e.x,n=this.y-e.y,a=this.z-e.z;return t*t+n*n+a*a}manhattanDistanceTo(e){return Math.abs(this.x-e.x)+Math.abs(this.y-e.y)+Math.abs(this.z-e.z)}setFromSpherical(e){return this.setFromSphericalCoords(e.radius,e.phi,e.theta)}setFromSphericalCoords(e,t,n){let a=Math.sin(t)*e;return this.x=a*Math.sin(n),this.y=Math.cos(t)*e,this.z=a*Math.cos(n),this}setFromCylindrical(e){return this.setFromCylindricalCoords(e.radius,e.theta,e.y)}setFromCylindricalCoords(e,t,n){return this.x=e*Math.sin(t),this.y=n,this.z=e*Math.cos(t),this}setFromMatrixPosition(e){let t=e.elements;return this.x=t[12],this.y=t[13],this.z=t[14],this}setFromMatrixScale(e){let t=this.setFromMatrixColumn(e,0).length(),n=this.setFromMatrixColumn(e,1).length(),a=this.setFromMatrixColumn(e,2).length();return this.x=t,this.y=n,this.z=a,this}setFromMatrixColumn(e,t){return this.fromArray(e.elements,t*4)}setFromMatrix3Column(e,t){return this.fromArray(e.elements,t*3)}setFromEuler(e){return this.x=e._x,this.y=e._y,this.z=e._z,this}setFromColor(e){return this.x=e.r,this.y=e.g,this.z=e.b,this}equals(e){return e.x===this.x&&e.y===this.y&&e.z===this.z}fromArray(e,t=0){return this.x=e[t],this.y=e[t+1],this.z=e[t+2],this}toArray(e=[],t=0){return e[t]=this.x,e[t+1]=this.y,e[t+2]=this.z,e}fromBufferAttribute(e,t){return this.x=e.getX(t),this.y=e.getY(t),this.z=e.getZ(t),this}random(){return this.x=Math.random(),this.y=Math.random(),this.z=Math.random(),this}randomDirection(){let e=Math.random()*Math.PI*2,t=Math.random()*2-1,n=Math.sqrt(1-t*t);return this.x=n*Math.cos(e),this.y=t,this.z=n*Math.sin(e),this}*[Symbol.iterator](){yield this.x,yield this.y,yield this.z}},sd=new N,Jf=new zn,Xe=class{static{this.prototype.isMatrix3=!0}constructor(e,t,n,a,r,s,o,c,l){this.elements=[1,0,0,0,1,0,0,0,1],e!==void 0&&this.set(e,t,n,a,r,s,o,c,l)}set(e,t,n,a,r,s,o,c,l){let d=this.elements;return d[0]=e,d[1]=a,d[2]=o,d[3]=t,d[4]=r,d[5]=c,d[6]=n,d[7]=s,d[8]=l,this}identity(){return this.set(1,0,0,0,1,0,0,0,1),this}copy(e){let t=this.elements,n=e.elements;return t[0]=n[0],t[1]=n[1],t[2]=n[2],t[3]=n[3],t[4]=n[4],t[5]=n[5],t[6]=n[6],t[7]=n[7],t[8]=n[8],this}extractBasis(e,t,n){return e.setFromMatrix3Column(this,0),t.setFromMatrix3Column(this,1),n.setFromMatrix3Column(this,2),this}setFromMatrix4(e){let t=e.elements;return this.set(t[0],t[4],t[8],t[1],t[5],t[9],t[2],t[6],t[10]),this}multiply(e){return this.multiplyMatrices(this,e)}premultiply(e){return this.multiplyMatrices(e,this)}multiplyMatrices(e,t){let n=e.elements,a=t.elements,r=this.elements,s=n[0],o=n[3],c=n[6],l=n[1],d=n[4],f=n[7],h=n[2],p=n[5],b=n[8],g=a[0],u=a[3],m=a[6],v=a[1],M=a[4],_=a[7],S=a[2],w=a[5],x=a[8];return r[0]=s*g+o*v+c*S,r[3]=s*u+o*M+c*w,r[6]=s*m+o*_+c*x,r[1]=l*g+d*v+f*S,r[4]=l*u+d*M+f*w,r[7]=l*m+d*_+f*x,r[2]=h*g+p*v+b*S,r[5]=h*u+p*M+b*w,r[8]=h*m+p*_+b*x,this}multiplyScalar(e){let t=this.elements;return t[0]*=e,t[3]*=e,t[6]*=e,t[1]*=e,t[4]*=e,t[7]*=e,t[2]*=e,t[5]*=e,t[8]*=e,this}determinant(){let e=this.elements,t=e[0],n=e[1],a=e[2],r=e[3],s=e[4],o=e[5],c=e[6],l=e[7],d=e[8];return t*s*d-t*o*l-n*r*d+n*o*c+a*r*l-a*s*c}invert(){let e=this.elements,t=e[0],n=e[1],a=e[2],r=e[3],s=e[4],o=e[5],c=e[6],l=e[7],d=e[8],f=d*s-o*l,h=o*c-d*r,p=l*r-s*c,b=t*f+n*h+a*p;if(b===0)return this.set(0,0,0,0,0,0,0,0,0);let g=1/b;return e[0]=f*g,e[1]=(a*l-d*n)*g,e[2]=(o*n-a*s)*g,e[3]=h*g,e[4]=(d*t-a*c)*g,e[5]=(a*r-o*t)*g,e[6]=p*g,e[7]=(n*c-l*t)*g,e[8]=(s*t-n*r)*g,this}transpose(){let e,t=this.elements;return e=t[1],t[1]=t[3],t[3]=e,e=t[2],t[2]=t[6],t[6]=e,e=t[5],t[5]=t[7],t[7]=e,this}getNormalMatrix(e){return this.setFromMatrix4(e).invert().transpose()}transposeIntoArray(e){let t=this.elements;return e[0]=t[0],e[1]=t[3],e[2]=t[6],e[3]=t[1],e[4]=t[4],e[5]=t[7],e[6]=t[2],e[7]=t[5],e[8]=t[8],this}setUvTransform(e,t,n,a,r,s,o){let c=Math.cos(r),l=Math.sin(r);return this.set(n*c,n*l,-n*(c*s+l*o)+s+e,-a*l,a*c,-a*(-l*s+c*o)+o+t,0,0,1),this}scale(e,t){return ri("Matrix3: .scale() is deprecated. Use .makeScale() instead."),this.premultiply(od.makeScale(e,t)),this}rotate(e){return ri("Matrix3: .rotate() is deprecated. Use .makeRotation() instead."),this.premultiply(od.makeRotation(-e)),this}translate(e,t){return ri("Matrix3: .translate() is deprecated. Use .makeTranslation() instead."),this.premultiply(od.makeTranslation(e,t)),this}makeTranslation(e,t){return e.isVector2?this.set(1,0,e.x,0,1,e.y,0,0,1):this.set(1,0,e,0,1,t,0,0,1),this}makeRotation(e){let t=Math.cos(e),n=Math.sin(e);return this.set(t,-n,0,n,t,0,0,0,1),this}makeScale(e,t){return this.set(e,0,0,0,t,0,0,0,1),this}equals(e){let t=this.elements,n=e.elements;for(let a=0;a<9;a++)if(t[a]!==n[a])return!1;return!0}fromArray(e,t=0){for(let n=0;n<9;n++)this.elements[n]=e[n+t];return this}toArray(e=[],t=0){let n=this.elements;return e[t]=n[0],e[t+1]=n[1],e[t+2]=n[2],e[t+3]=n[3],e[t+4]=n[4],e[t+5]=n[5],e[t+6]=n[6],e[t+7]=n[7],e[t+8]=n[8],e}clone(){return new this.constructor().fromArray(this.elements)}},od=new Xe,Yf=new Xe().set(.4123908,.3575843,.1804808,.212639,.7151687,.0721923,.0193308,.1191948,.9505322),Zf=new Xe().set(3.2409699,-1.5373832,-.4986108,-.9692436,1.8759675,.0415551,.0556301,-.203977,1.0569715);function jg(){let i={enabled:!0,workingColorSpace:Bn,spaces:{},convert:function(a,r,s){return this.enabled===!1||r===s||!r||!s||(this.spaces[r].transfer===At&&(a.r=ra(a.r),a.g=ra(a.g),a.b=ra(a.b)),this.spaces[r].primaries!==this.spaces[s].primaries&&(a.applyMatrix3(this.spaces[r].toXYZ),a.applyMatrix3(this.spaces[s].fromXYZ)),this.spaces[s].transfer===At&&(a.r=qr(a.r),a.g=qr(a.g),a.b=qr(a.b))),a},workingToColorSpace:function(a,r){return this.convert(a,this.workingColorSpace,r)},colorSpaceToWorking:function(a,r){return this.convert(a,r,this.workingColorSpace)},getPrimaries:function(a){return this.spaces[a].primaries},getTransfer:function(a){return a===xa?Js:this.spaces[a].transfer},getToneMappingMode:function(a){return this.spaces[a].outputColorSpaceConfig.toneMappingMode||"standard"},getLuminanceCoefficients:function(a,r=this.workingColorSpace){return a.fromArray(this.spaces[r].luminanceCoefficients)},define:function(a){Object.assign(this.spaces,a)},_getMatrix:function(a,r,s){return a.copy(this.spaces[s].fromXYZ).multiply(this.spaces[r].toXYZ)},_getDrawingBufferColorSpace:function(a){return this.spaces[a].outputColorSpaceConfig.drawingBufferColorSpace},_getUnpackColorSpace:function(a=this.workingColorSpace){return this.spaces[a].workingColorSpaceConfig.unpackColorSpace}},e=[.64,.33,.3,.6,.15,.06],t=[.2126,.7152,.0722],n=[.3127,.329];return i.define({[Bn]:{primaries:e,whitePoint:n,transfer:Js,toXYZ:Yf,fromXYZ:Zf,luminanceCoefficients:t,workingColorSpaceConfig:{unpackColorSpace:kt},outputColorSpaceConfig:{drawingBufferColorSpace:kt}},[kt]:{primaries:e,whitePoint:n,transfer:At,toXYZ:Yf,fromXYZ:Zf,luminanceCoefficients:t,outputColorSpaceConfig:{drawingBufferColorSpace:kt}}}),i}var rt=jg();function ra(i){return i<.04045?i*.0773993808:Math.pow(i*.9478672986+.0521327014,2.4)}function qr(i){return i<.0031308?i*12.92:1.055*Math.pow(i,.41666)-.055}var Pr,kc=class{static getDataURL(e,t="image/png"){if(/^data:/i.test(e.src)||typeof HTMLCanvasElement>"u")return e.src;let n;if(e instanceof HTMLCanvasElement)n=e;else{Pr===void 0&&(Pr=Yr("canvas")),Pr.width=e.width,Pr.height=e.height;let a=Pr.getContext("2d");e instanceof ImageData?a.putImageData(e,0,0):a.drawImage(e,0,0,e.width,e.height),n=Pr}return n.toDataURL(t)}static sRGBToLinear(e){if(typeof HTMLImageElement<"u"&&e instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&e instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&e instanceof ImageBitmap){let t=Yr("canvas");t.width=e.width,t.height=e.height;let n=t.getContext("2d");n.drawImage(e,0,0,e.width,e.height);let a=n.getImageData(0,0,e.width,e.height),r=a.data;for(let s=0;s<r.length;s++)r[s]=ra(r[s]/255)*255;return n.putImageData(a,0,0),t}else if(e.data){let t=e.data.slice(0);for(let n=0;n<t.length;n++)t instanceof Uint8Array||t instanceof Uint8ClampedArray?t[n]=Math.floor(ra(t[n]/255)*255):t[n]=ra(t[n]);return{data:t,width:e.width,height:e.height}}else return Oe("ImageUtils.sRGBToLinear(): Unsupported image type. No color space conversion applied."),e}},Wg=0,Qr=class{constructor(e=null){this.isTextureSource=!0,Object.defineProperty(this,"id",{value:Wg++}),this.uuid=Vi(),this.data=e,this.dataReady=!0,this.version=0}getSize(e){let t=this.data;return typeof HTMLVideoElement<"u"&&t instanceof HTMLVideoElement?e.set(t.videoWidth,t.videoHeight,0):typeof VideoFrame<"u"&&t instanceof VideoFrame?e.set(t.displayWidth,t.displayHeight,0):t!==null?e.set(t.width||0,t.height||0,t.depth||0):e.set(0,0,0),e}set needsUpdate(e){e===!0&&this.version++}toJSON(e){let t=e===void 0||typeof e=="string";if(!t&&e.images[this.uuid]!==void 0)return e.images[this.uuid];let n={uuid:this.uuid,url:""},a=this.data;if(a!==null){let r;if(Array.isArray(a)){r=[];for(let s=0,o=a.length;s<o;s++)a[s].isDataTexture?r.push(cd(a[s].image)):r.push(cd(a[s]))}else r=cd(a);n.url=r}return t||(e.images[this.uuid]=n),n}};function cd(i){return typeof HTMLImageElement<"u"&&i instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&i instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&i instanceof ImageBitmap?kc.getDataURL(i):i.data?{data:Array.from(i.data),width:i.width,height:i.height,type:i.data.constructor.name}:(Oe("Texture: Unable to serialize Texture."),{})}var qg=0,ld=new N,ln=class i extends Fi{constructor(e=i.DEFAULT_IMAGE,t=i.DEFAULT_MAPPING,n=ii,a=ii,r=Vt,s=si,o=oi,c=Pn,l=i.DEFAULT_ANISOTROPY,d=xa){super(),this.isTexture=!0,Object.defineProperty(this,"id",{value:qg++}),this.uuid=Vi(),this.name="",this.source=new Qr(e),this.mipmaps=[],this.mapping=t,this.channel=0,this.wrapS=n,this.wrapT=a,this.magFilter=r,this.minFilter=s,this.anisotropy=l,this.format=o,this.internalFormat=null,this.type=c,this.offset=new Be(0,0),this.repeat=new Be(1,1),this.center=new Be(0,0),this.rotation=0,this.matrixAutoUpdate=!0,this.matrix=new Xe,this.generateMipmaps=!0,this.mipmapsAutoUpdate=!0,this.premultiplyAlpha=!1,this.flipY=!0,this.unpackAlignment=4,this.colorSpace=d,this.userData={},this.updateRanges=[],this.version=0,this.onUpdate=null,this.renderTarget=null,this.isRenderTargetTexture=!1,this.isArrayTexture=!!(e&&e.depth&&e.depth>1),this.pmremVersion=0,this.isPMREMTexture=!1,this.normalized=!1}get width(){return this.source.getSize(ld).x}get height(){return this.source.getSize(ld).y}get depth(){return this.source.getSize(ld).z}get image(){return this.source.data}set image(e){this.source.data=e}updateMatrix(){this.matrix.setUvTransform(this.offset.x,this.offset.y,this.repeat.x,this.repeat.y,this.rotation,this.center.x,this.center.y)}addUpdateRange(e,t){this.updateRanges.push({start:e,count:t})}clearUpdateRanges(){this.updateRanges.length=0}clone(){return new this.constructor().copy(this)}copy(e){return this.name=e.name,this.source=e.source,this.mipmaps=e.mipmaps.slice(0),this.mapping=e.mapping,this.channel=e.channel,this.wrapS=e.wrapS,this.wrapT=e.wrapT,this.magFilter=e.magFilter,this.minFilter=e.minFilter,this.anisotropy=e.anisotropy,this.format=e.format,this.internalFormat=e.internalFormat,this.type=e.type,this.normalized=e.normalized,this.offset.copy(e.offset),this.repeat.copy(e.repeat),this.center.copy(e.center),this.rotation=e.rotation,this.matrixAutoUpdate=e.matrixAutoUpdate,this.matrix.copy(e.matrix),this.generateMipmaps=e.generateMipmaps,this.mipmapsAutoUpdate=e.mipmapsAutoUpdate,this.premultiplyAlpha=e.premultiplyAlpha,this.flipY=e.flipY,this.unpackAlignment=e.unpackAlignment,this.colorSpace=e.colorSpace,this.renderTarget=e.renderTarget,this.isRenderTargetTexture=e.isRenderTargetTexture,this.isPMREMTexture=e.isPMREMTexture,this.isArrayTexture=e.isArrayTexture,this.userData=JSON.parse(JSON.stringify(e.userData)),this.needsUpdate=!0,this}setValues(e){for(let t in e){let n=e[t];if(n===void 0){Oe(`Texture.setValues(): parameter '${t}' has value of undefined.`);continue}let a=this[t];if(a===void 0){Oe(`Texture.setValues(): property '${t}' does not exist.`);continue}a&&n&&a.isVector2&&n.isVector2||a&&n&&a.isVector3&&n.isVector3||a&&n&&a.isMatrix3&&n.isMatrix3?a.copy(n):this[t]=n}}toJSON(e){let t=e===void 0||typeof e=="string";if(!t&&e.textures[this.uuid]!==void 0)return e.textures[this.uuid];let n={metadata:{version:4.7,type:"Texture",generator:"Texture.toJSON"},uuid:this.uuid,name:this.name,image:this.source.toJSON(e).uuid,mapping:this.mapping,channel:this.channel,repeat:[this.repeat.x,this.repeat.y],offset:[this.offset.x,this.offset.y],center:[this.center.x,this.center.y],rotation:this.rotation,wrap:[this.wrapS,this.wrapT],format:this.format,internalFormat:this.internalFormat,type:this.type,normalized:this.normalized,colorSpace:this.colorSpace,minFilter:this.minFilter,magFilter:this.magFilter,anisotropy:this.anisotropy,flipY:this.flipY,generateMipmaps:this.generateMipmaps,mipmapsAutoUpdate:this.mipmapsAutoUpdate,premultiplyAlpha:this.premultiplyAlpha,unpackAlignment:this.unpackAlignment};return Object.keys(this.userData).length>0&&(n.userData=this.userData),t||(e.textures[this.uuid]=n),n}dispose(){this.dispatchEvent({type:"dispose"})}transformUv(e){if(this.mapping!==nh)return e;if(e.applyMatrix3(this.matrix),e.x<0||e.x>1)switch(this.wrapS){case bn:e.x=e.x-Math.floor(e.x);break;case ii:e.x=e.x<0?0:1;break;case Kr:Math.abs(Math.floor(e.x)%2)===1?e.x=Math.ceil(e.x)-e.x:e.x=e.x-Math.floor(e.x);break}if(e.y<0||e.y>1)switch(this.wrapT){case bn:e.y=e.y-Math.floor(e.y);break;case ii:e.y=e.y<0?0:1;break;case Kr:Math.abs(Math.floor(e.y)%2)===1?e.y=Math.ceil(e.y)-e.y:e.y=e.y-Math.floor(e.y);break}return this.flipY&&(e.y=1-e.y),e}set needsUpdate(e){e===!0&&(this.version++,this.source.needsUpdate=!0)}set needsPMREMUpdate(e){e===!0&&this.pmremVersion++}};ln.DEFAULT_IMAGE=null;ln.DEFAULT_MAPPING=nh;ln.DEFAULT_ANISOTROPY=1;var je=class{static{this.prototype.isVector4=!0}constructor(e=0,t=0,n=0,a=1){this.x=e,this.y=t,this.z=n,this.w=a}get width(){return this.z}set width(e){this.z=e}get height(){return this.w}set height(e){this.w=e}set(e,t,n,a){return this.x=e,this.y=t,this.z=n,this.w=a,this}setScalar(e){return this.x=e,this.y=e,this.z=e,this.w=e,this}setX(e){return this.x=e,this}setY(e){return this.y=e,this}setZ(e){return this.z=e,this}setW(e){return this.w=e,this}setComponent(e,t){switch(e){case 0:this.x=t;break;case 1:this.y=t;break;case 2:this.z=t;break;case 3:this.w=t;break;default:throw new Error("THREE.Vector4: index is out of range: "+e)}return this}getComponent(e){switch(e){case 0:return this.x;case 1:return this.y;case 2:return this.z;case 3:return this.w;default:throw new Error("THREE.Vector4: index is out of range: "+e)}}clone(){return new this.constructor(this.x,this.y,this.z,this.w)}copy(e){return this.x=e.x,this.y=e.y,this.z=e.z,this.w=e.w!==void 0?e.w:1,this}add(e){return this.x+=e.x,this.y+=e.y,this.z+=e.z,this.w+=e.w,this}addScalar(e){return this.x+=e,this.y+=e,this.z+=e,this.w+=e,this}addVectors(e,t){return this.x=e.x+t.x,this.y=e.y+t.y,this.z=e.z+t.z,this.w=e.w+t.w,this}addScaledVector(e,t){return this.x+=e.x*t,this.y+=e.y*t,this.z+=e.z*t,this.w+=e.w*t,this}sub(e){return this.x-=e.x,this.y-=e.y,this.z-=e.z,this.w-=e.w,this}subScalar(e){return this.x-=e,this.y-=e,this.z-=e,this.w-=e,this}subVectors(e,t){return this.x=e.x-t.x,this.y=e.y-t.y,this.z=e.z-t.z,this.w=e.w-t.w,this}multiply(e){return this.x*=e.x,this.y*=e.y,this.z*=e.z,this.w*=e.w,this}multiplyScalar(e){return this.x*=e,this.y*=e,this.z*=e,this.w*=e,this}applyMatrix4(e){let t=this.x,n=this.y,a=this.z,r=this.w,s=e.elements;return this.x=s[0]*t+s[4]*n+s[8]*a+s[12]*r,this.y=s[1]*t+s[5]*n+s[9]*a+s[13]*r,this.z=s[2]*t+s[6]*n+s[10]*a+s[14]*r,this.w=s[3]*t+s[7]*n+s[11]*a+s[15]*r,this}divide(e){return this.x/=e.x,this.y/=e.y,this.z/=e.z,this.w/=e.w,this}divideScalar(e){return this.multiplyScalar(1/e)}setAxisAngleFromQuaternion(e){let t=lt(e.w,-1,1);this.w=2*Math.acos(t);let n=Math.sqrt(1-t*t);return n<1e-4?(this.x=1,this.y=0,this.z=0):(this.x=e.x/n,this.y=e.y/n,this.z=e.z/n),this}setAxisAngleFromRotationMatrix(e){let t,n,a,r,c=e.elements,l=c[0],d=c[4],f=c[8],h=c[1],p=c[5],b=c[9],g=c[2],u=c[6],m=c[10];if(Math.abs(d-h)<.01&&Math.abs(f-g)<.01&&Math.abs(b-u)<.01){if(Math.abs(d+h)<.1&&Math.abs(f+g)<.1&&Math.abs(b+u)<.1&&Math.abs(l+p+m-3)<.1)return this.set(1,0,0,0),this;t=Math.PI;let M=(l+1)/2,_=(p+1)/2,S=(m+1)/2,w=(d+h)/4,x=(f+g)/4,y=(b+u)/4;return M>_&&M>S?M<.01?(n=0,a=.707106781,r=.707106781):(n=Math.sqrt(M),a=w/n,r=x/n):_>S?_<.01?(n=.707106781,a=0,r=.707106781):(a=Math.sqrt(_),n=w/a,r=y/a):S<.01?(n=.707106781,a=.707106781,r=0):(r=Math.sqrt(S),n=x/r,a=y/r),this.set(n,a,r,t),this}let v=Math.sqrt((u-b)*(u-b)+(f-g)*(f-g)+(h-d)*(h-d));return Math.abs(v)<.001&&(v=1),this.x=(u-b)/v,this.y=(f-g)/v,this.z=(h-d)/v,this.w=Math.acos((l+p+m-1)/2),this}setFromMatrixPosition(e){let t=e.elements;return this.x=t[12],this.y=t[13],this.z=t[14],this.w=t[15],this}min(e){return this.x=Math.min(this.x,e.x),this.y=Math.min(this.y,e.y),this.z=Math.min(this.z,e.z),this.w=Math.min(this.w,e.w),this}max(e){return this.x=Math.max(this.x,e.x),this.y=Math.max(this.y,e.y),this.z=Math.max(this.z,e.z),this.w=Math.max(this.w,e.w),this}clamp(e,t){return this.x=lt(this.x,e.x,t.x),this.y=lt(this.y,e.y,t.y),this.z=lt(this.z,e.z,t.z),this.w=lt(this.w,e.w,t.w),this}clampScalar(e,t){return this.x=lt(this.x,e,t),this.y=lt(this.y,e,t),this.z=lt(this.z,e,t),this.w=lt(this.w,e,t),this}clampLength(e,t){let n=this.length();return this.divideScalar(n||1).multiplyScalar(lt(n,e,t))}floor(){return this.x=Math.floor(this.x),this.y=Math.floor(this.y),this.z=Math.floor(this.z),this.w=Math.floor(this.w),this}ceil(){return this.x=Math.ceil(this.x),this.y=Math.ceil(this.y),this.z=Math.ceil(this.z),this.w=Math.ceil(this.w),this}round(){return this.x=Math.round(this.x),this.y=Math.round(this.y),this.z=Math.round(this.z),this.w=Math.round(this.w),this}roundToZero(){return this.x=Math.trunc(this.x),this.y=Math.trunc(this.y),this.z=Math.trunc(this.z),this.w=Math.trunc(this.w),this}negate(){return this.x=-this.x,this.y=-this.y,this.z=-this.z,this.w=-this.w,this}dot(e){return this.x*e.x+this.y*e.y+this.z*e.z+this.w*e.w}lengthSq(){return this.x*this.x+this.y*this.y+this.z*this.z+this.w*this.w}length(){return Math.sqrt(this.x*this.x+this.y*this.y+this.z*this.z+this.w*this.w)}manhattanLength(){return Math.abs(this.x)+Math.abs(this.y)+Math.abs(this.z)+Math.abs(this.w)}normalize(){return this.divideScalar(this.length()||1)}setLength(e){return this.normalize().multiplyScalar(e)}lerp(e,t){return this.x+=(e.x-this.x)*t,this.y+=(e.y-this.y)*t,this.z+=(e.z-this.z)*t,this.w+=(e.w-this.w)*t,this}lerpVectors(e,t,n){return this.x=e.x+(t.x-e.x)*n,this.y=e.y+(t.y-e.y)*n,this.z=e.z+(t.z-e.z)*n,this.w=e.w+(t.w-e.w)*n,this}equals(e){return e.x===this.x&&e.y===this.y&&e.z===this.z&&e.w===this.w}fromArray(e,t=0){return this.x=e[t],this.y=e[t+1],this.z=e[t+2],this.w=e[t+3],this}toArray(e=[],t=0){return e[t]=this.x,e[t+1]=this.y,e[t+2]=this.z,e[t+3]=this.w,e}fromBufferAttribute(e,t){return this.x=e.getX(t),this.y=e.getY(t),this.z=e.getZ(t),this.w=e.getW(t),this}random(){return this.x=Math.random(),this.y=Math.random(),this.z=Math.random(),this.w=Math.random(),this}*[Symbol.iterator](){yield this.x,yield this.y,yield this.z,yield this.w}},Pc=class extends Fi{constructor(e=1,t=1,n={}){super(),n=Object.assign({generateMipmaps:!1,internalFormat:null,minFilter:Vt,depthBuffer:!0,stencilBuffer:!1,resolveColorBuffer:!0,resolveDepthBuffer:!0,resolveStencilBuffer:!0,storeMultisampledColorBuffer:!0,storeMultisampledDepthBuffer:!0,storeMultisampledStencilBuffer:!0,depthTexture:null,samples:0,count:1,depth:1,multiview:!1,useArrayDepthTexture:!1},n),this.isRenderTarget=!0,this.width=e,this.height=t,this.depth=n.depth,this.scissor=new je(0,0,e,t),this.scissorTest=!1,this.viewport=new je(0,0,e,t),this.textures=[];let a=n.count;for(let r=0;r<a;r++)this.textures[r]=new ln({width:e,height:t,depth:n.depth}),this.textures[r].isRenderTargetTexture=!0,this.textures[r].renderTarget=this;this._setTextureOptions(n),this.depthBuffer=n.depthBuffer,this.stencilBuffer=n.stencilBuffer,this.resolveColorBuffer=n.resolveColorBuffer,this.resolveDepthBuffer=n.resolveDepthBuffer,this.resolveStencilBuffer=n.resolveStencilBuffer,this.storeMultisampledColorBuffer=n.storeMultisampledColorBuffer,this.storeMultisampledDepthBuffer=n.storeMultisampledDepthBuffer,this.storeMultisampledStencilBuffer=n.storeMultisampledStencilBuffer,this._depthTexture=null,this.depthTexture=n.depthTexture,this.samples=n.samples,this.multiview=n.multiview,this.useArrayDepthTexture=n.useArrayDepthTexture}_setTextureOptions(e={}){let t={minFilter:Vt,generateMipmaps:!1,flipY:!1,internalFormat:null};e.mapping!==void 0&&(t.mapping=e.mapping),e.wrapS!==void 0&&(t.wrapS=e.wrapS),e.wrapT!==void 0&&(t.wrapT=e.wrapT),e.wrapR!==void 0&&(t.wrapR=e.wrapR),e.magFilter!==void 0&&(t.magFilter=e.magFilter),e.minFilter!==void 0&&(t.minFilter=e.minFilter),e.format!==void 0&&(t.format=e.format),e.type!==void 0&&(t.type=e.type),e.anisotropy!==void 0&&(t.anisotropy=e.anisotropy),e.colorSpace!==void 0&&(t.colorSpace=e.colorSpace),e.flipY!==void 0&&(t.flipY=e.flipY),e.generateMipmaps!==void 0&&(t.generateMipmaps=e.generateMipmaps),e.mipmapsAutoUpdate!==void 0&&(t.mipmapsAutoUpdate=e.mipmapsAutoUpdate),e.internalFormat!==void 0&&(t.internalFormat=e.internalFormat);for(let n=0;n<this.textures.length;n++)this.textures[n].setValues(t)}get texture(){return this.textures[0]}set texture(e){this.textures[0]=e}set depthTexture(e){this._depthTexture!==null&&this._depthTexture.renderTarget===this&&(this._depthTexture.renderTarget=null),e!==null&&e.renderTarget===null&&(e.renderTarget=this),this._depthTexture=e}get depthTexture(){return this._depthTexture}setSize(e,t,n=1){if(this.width!==e||this.height!==t||this.depth!==n){this.width=e,this.height=t,this.depth=n;for(let r=0,s=this.textures.length;r<s;r++){let o=this.textures[r],c=o.images?o.images[0]:o.image;c.width=e,c.height=t,c.depth=n,o.isData3DTexture!==!0&&(o.isArrayTexture=c.depth>1)}let a=this._depthTexture;this.textures.length===0&&a!==null&&a.renderTarget===this&&(a.image.width=e,a.image.height=t,a.image.depth=n),this.dispose()}this.viewport.set(0,0,e,t),this.scissor.set(0,0,e,t)}clone(){return new this.constructor().copy(this)}copy(e){this.width=e.width,this.height=e.height,this.depth=e.depth,this.scissor.copy(e.scissor),this.scissorTest=e.scissorTest,this.viewport.copy(e.viewport),this.textures.length=0;for(let t=0,n=e.textures.length;t<n;t++){this.textures[t]=e.textures[t].clone(),this.textures[t].isRenderTargetTexture=!0,this.textures[t].renderTarget=this;let a=Object.assign({},e.textures[t].image);this.textures[t].source=new Qr(a)}if(this.depthBuffer=e.depthBuffer,this.stencilBuffer=e.stencilBuffer,this.resolveColorBuffer=e.resolveColorBuffer,this.resolveDepthBuffer=e.resolveDepthBuffer,this.resolveStencilBuffer=e.resolveStencilBuffer,this.storeMultisampledColorBuffer=e.storeMultisampledColorBuffer,this.storeMultisampledDepthBuffer=e.storeMultisampledDepthBuffer,this.storeMultisampledStencilBuffer=e.storeMultisampledStencilBuffer,e.depthTexture!==null)if(e.depthTexture.renderTarget===e){let t=e.depthTexture.clone();t.renderTarget=null,this.depthTexture=t}else this.depthTexture=e.depthTexture;else this.depthTexture=null;return this.samples=e.samples,this.multiview=e.multiview,this.useArrayDepthTexture=e.useArrayDepthTexture,this}dispose(){this.dispatchEvent({type:"dispose"})}},dn=class extends Pc{constructor(e=1,t=1,n={}){super(e,t,n),this.isWebGLRenderTarget=!0}},Zs=class extends ln{constructor(e=null,t=1,n=1,a=1){super(null),this.isDataArrayTexture=!0,this.image={data:e,width:t,height:n,depth:a},this.magFilter=bt,this.minFilter=bt,this.wrapR=ii,this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1,this.layerUpdates=new Set}copy(e){return super.copy(e),this.wrapR=e.wrapR,this}addLayerUpdate(e){this.layerUpdates.add(e)}clearLayerUpdates(){this.layerUpdates.clear()}};var Lc=class extends ln{constructor(e=null,t=1,n=1,a=1){super(null),this.isData3DTexture=!0,this.image={data:e,width:t,height:n,depth:a},this.magFilter=bt,this.minFilter=bt,this.wrapR=ii,this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1}copy(e){return super.copy(e),this.wrapR=e.wrapR,this}};var Ue=class i{static{this.prototype.isMatrix4=!0}constructor(e,t,n,a,r,s,o,c,l,d,f,h,p,b,g,u){this.elements=[1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1],e!==void 0&&this.set(e,t,n,a,r,s,o,c,l,d,f,h,p,b,g,u)}set(e,t,n,a,r,s,o,c,l,d,f,h,p,b,g,u){let m=this.elements;return m[0]=e,m[4]=t,m[8]=n,m[12]=a,m[1]=r,m[5]=s,m[9]=o,m[13]=c,m[2]=l,m[6]=d,m[10]=f,m[14]=h,m[3]=p,m[7]=b,m[11]=g,m[15]=u,this}identity(){return this.set(1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1),this}clone(){return new i().fromArray(this.elements)}copy(e){let t=this.elements,n=e.elements;return t[0]=n[0],t[1]=n[1],t[2]=n[2],t[3]=n[3],t[4]=n[4],t[5]=n[5],t[6]=n[6],t[7]=n[7],t[8]=n[8],t[9]=n[9],t[10]=n[10],t[11]=n[11],t[12]=n[12],t[13]=n[13],t[14]=n[14],t[15]=n[15],this}copyPosition(e){let t=this.elements,n=e.elements;return t[12]=n[12],t[13]=n[13],t[14]=n[14],this}setFromMatrix3(e){let t=e.elements;return this.set(t[0],t[3],t[6],0,t[1],t[4],t[7],0,t[2],t[5],t[8],0,0,0,0,1),this}extractBasis(e,t,n){return this.determinantAffine()===0?(e.set(1,0,0),t.set(0,1,0),n.set(0,0,1),this):(e.setFromMatrixColumn(this,0),t.setFromMatrixColumn(this,1),n.setFromMatrixColumn(this,2),this)}makeBasis(e,t,n){return this.set(e.x,t.x,n.x,0,e.y,t.y,n.y,0,e.z,t.z,n.z,0,0,0,0,1),this}extractRotation(e){if(e.determinantAffine()===0)return this.identity();let t=this.elements,n=e.elements,a=1/Lr.setFromMatrixColumn(e,0).length(),r=1/Lr.setFromMatrixColumn(e,1).length(),s=1/Lr.setFromMatrixColumn(e,2).length();return t[0]=n[0]*a,t[1]=n[1]*a,t[2]=n[2]*a,t[3]=0,t[4]=n[4]*r,t[5]=n[5]*r,t[6]=n[6]*r,t[7]=0,t[8]=n[8]*s,t[9]=n[9]*s,t[10]=n[10]*s,t[11]=0,t[12]=0,t[13]=0,t[14]=0,t[15]=1,this}makeRotationFromEuler(e){let t=this.elements,n=e.x,a=e.y,r=e.z,s=Math.cos(n),o=Math.sin(n),c=Math.cos(a),l=Math.sin(a),d=Math.cos(r),f=Math.sin(r);if(e.order==="XYZ"){let h=s*d,p=s*f,b=o*d,g=o*f;t[0]=c*d,t[4]=-c*f,t[8]=l,t[1]=p+b*l,t[5]=h-g*l,t[9]=-o*c,t[2]=g-h*l,t[6]=b+p*l,t[10]=s*c}else if(e.order==="YXZ"){let h=c*d,p=c*f,b=l*d,g=l*f;t[0]=h+g*o,t[4]=b*o-p,t[8]=s*l,t[1]=s*f,t[5]=s*d,t[9]=-o,t[2]=p*o-b,t[6]=g+h*o,t[10]=s*c}else if(e.order==="ZXY"){let h=c*d,p=c*f,b=l*d,g=l*f;t[0]=h-g*o,t[4]=-s*f,t[8]=b+p*o,t[1]=p+b*o,t[5]=s*d,t[9]=g-h*o,t[2]=-s*l,t[6]=o,t[10]=s*c}else if(e.order==="ZYX"){let h=s*d,p=s*f,b=o*d,g=o*f;t[0]=c*d,t[4]=b*l-p,t[8]=h*l+g,t[1]=c*f,t[5]=g*l+h,t[9]=p*l-b,t[2]=-l,t[6]=o*c,t[10]=s*c}else if(e.order==="YZX"){let h=s*c,p=s*l,b=o*c,g=o*l;t[0]=c*d,t[4]=g-h*f,t[8]=b*f+p,t[1]=f,t[5]=s*d,t[9]=-o*d,t[2]=-l*d,t[6]=p*f+b,t[10]=h-g*f}else if(e.order==="XZY"){let h=s*c,p=s*l,b=o*c,g=o*l;t[0]=c*d,t[4]=-f,t[8]=l*d,t[1]=h*f+g,t[5]=s*d,t[9]=p*f-b,t[2]=b*f-p,t[6]=o*d,t[10]=g*f+h}return t[3]=0,t[7]=0,t[11]=0,t[12]=0,t[13]=0,t[14]=0,t[15]=1,this}makeRotationFromQuaternion(e){return this.compose(Xg,e,Kg)}lookAt(e,t,n){let a=this.elements;return Zn.subVectors(e,t),Zn.lengthSq()===0&&(Zn.z=1),Zn.normalize(),Ea.crossVectors(n,Zn),Ea.lengthSq()===0&&(Math.abs(n.z)===1?Zn.x+=1e-4:Zn.z+=1e-4,Zn.normalize(),Ea.crossVectors(n,Zn)),Ea.normalize(),qo.crossVectors(Zn,Ea),a[0]=Ea.x,a[4]=qo.x,a[8]=Zn.x,a[1]=Ea.y,a[5]=qo.y,a[9]=Zn.y,a[2]=Ea.z,a[6]=qo.z,a[10]=Zn.z,this}multiply(e){return this.multiplyMatrices(this,e)}premultiply(e){return this.multiplyMatrices(e,this)}multiplyMatrices(e,t){let n=e.elements,a=t.elements,r=this.elements,s=n[0],o=n[4],c=n[8],l=n[12],d=n[1],f=n[5],h=n[9],p=n[13],b=n[2],g=n[6],u=n[10],m=n[14],v=n[3],M=n[7],_=n[11],S=n[15],w=a[0],x=a[4],y=a[8],A=a[12],T=a[1],I=a[5],k=a[9],E=a[13],L=a[2],F=a[6],z=a[10],U=a[14],V=a[3],G=a[7],q=a[11],te=a[15];return r[0]=s*w+o*T+c*L+l*V,r[4]=s*x+o*I+c*F+l*G,r[8]=s*y+o*k+c*z+l*q,r[12]=s*A+o*E+c*U+l*te,r[1]=d*w+f*T+h*L+p*V,r[5]=d*x+f*I+h*F+p*G,r[9]=d*y+f*k+h*z+p*q,r[13]=d*A+f*E+h*U+p*te,r[2]=b*w+g*T+u*L+m*V,r[6]=b*x+g*I+u*F+m*G,r[10]=b*y+g*k+u*z+m*q,r[14]=b*A+g*E+u*U+m*te,r[3]=v*w+M*T+_*L+S*V,r[7]=v*x+M*I+_*F+S*G,r[11]=v*y+M*k+_*z+S*q,r[15]=v*A+M*E+_*U+S*te,this}multiplyScalar(e){let t=this.elements;return t[0]*=e,t[4]*=e,t[8]*=e,t[12]*=e,t[1]*=e,t[5]*=e,t[9]*=e,t[13]*=e,t[2]*=e,t[6]*=e,t[10]*=e,t[14]*=e,t[3]*=e,t[7]*=e,t[11]*=e,t[15]*=e,this}determinant(){let e=this.elements,t=e[0],n=e[4],a=e[8],r=e[12],s=e[1],o=e[5],c=e[9],l=e[13],d=e[2],f=e[6],h=e[10],p=e[14],b=e[3],g=e[7],u=e[11],m=e[15],v=c*p-l*h,M=o*p-l*f,_=o*h-c*f,S=s*p-l*d,w=s*h-c*d,x=s*f-o*d;return t*(g*v-u*M+m*_)-n*(b*v-u*S+m*w)+a*(b*M-g*S+m*x)-r*(b*_-g*w+u*x)}determinantAffine(){let e=this.elements,t=e[0],n=e[4],a=e[8],r=e[1],s=e[5],o=e[9],c=e[2],l=e[6],d=e[10];return t*(s*d-o*l)-n*(r*d-o*c)+a*(r*l-s*c)}transpose(){let e=this.elements,t;return t=e[1],e[1]=e[4],e[4]=t,t=e[2],e[2]=e[8],e[8]=t,t=e[6],e[6]=e[9],e[9]=t,t=e[3],e[3]=e[12],e[12]=t,t=e[7],e[7]=e[13],e[13]=t,t=e[11],e[11]=e[14],e[14]=t,this}setPosition(e,t,n){let a=this.elements;return e.isVector3?(a[12]=e.x,a[13]=e.y,a[14]=e.z):(a[12]=e,a[13]=t,a[14]=n),this}invert(){let e=this.elements,t=e[0],n=e[1],a=e[2],r=e[3],s=e[4],o=e[5],c=e[6],l=e[7],d=e[8],f=e[9],h=e[10],p=e[11],b=e[12],g=e[13],u=e[14],m=e[15],v=t*o-n*s,M=t*c-a*s,_=t*l-r*s,S=n*c-a*o,w=n*l-r*o,x=a*l-r*c,y=d*g-f*b,A=d*u-h*b,T=d*m-p*b,I=f*u-h*g,k=f*m-p*g,E=h*m-p*u,L=v*E-M*k+_*I+S*T-w*A+x*y;if(L===0)return this.set(0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0);let F=1/L;return e[0]=(o*E-c*k+l*I)*F,e[1]=(a*k-n*E-r*I)*F,e[2]=(g*x-u*w+m*S)*F,e[3]=(h*w-f*x-p*S)*F,e[4]=(c*T-s*E-l*A)*F,e[5]=(t*E-a*T+r*A)*F,e[6]=(u*_-b*x-m*M)*F,e[7]=(d*x-h*_+p*M)*F,e[8]=(s*k-o*T+l*y)*F,e[9]=(n*T-t*k-r*y)*F,e[10]=(b*w-g*_+m*v)*F,e[11]=(f*_-d*w-p*v)*F,e[12]=(o*A-s*I-c*y)*F,e[13]=(t*I-n*A+a*y)*F,e[14]=(g*M-b*S-u*v)*F,e[15]=(d*S-f*M+h*v)*F,this}scale(e){let t=this.elements,n=e.x,a=e.y,r=e.z;return t[0]*=n,t[4]*=a,t[8]*=r,t[1]*=n,t[5]*=a,t[9]*=r,t[2]*=n,t[6]*=a,t[10]*=r,t[3]*=n,t[7]*=a,t[11]*=r,this}getMaxScaleOnAxis(){let e=this.elements,t=e[0]*e[0]+e[1]*e[1]+e[2]*e[2],n=e[4]*e[4]+e[5]*e[5]+e[6]*e[6],a=e[8]*e[8]+e[9]*e[9]+e[10]*e[10];return Math.sqrt(Math.max(t,n,a))}makeTranslation(e,t,n){return e.isVector3?this.set(1,0,0,e.x,0,1,0,e.y,0,0,1,e.z,0,0,0,1):this.set(1,0,0,e,0,1,0,t,0,0,1,n,0,0,0,1),this}makeRotationX(e){let t=Math.cos(e),n=Math.sin(e);return this.set(1,0,0,0,0,t,-n,0,0,n,t,0,0,0,0,1),this}makeRotationY(e){let t=Math.cos(e),n=Math.sin(e);return this.set(t,0,n,0,0,1,0,0,-n,0,t,0,0,0,0,1),this}makeRotationZ(e){let t=Math.cos(e),n=Math.sin(e);return this.set(t,-n,0,0,n,t,0,0,0,0,1,0,0,0,0,1),this}makeRotationAxis(e,t){let n=Math.cos(t),a=Math.sin(t),r=1-n,s=e.x,o=e.y,c=e.z,l=r*s,d=r*o;return this.set(l*s+n,l*o-a*c,l*c+a*o,0,l*o+a*c,d*o+n,d*c-a*s,0,l*c-a*o,d*c+a*s,r*c*c+n,0,0,0,0,1),this}makeScale(e,t,n){return this.set(e,0,0,0,0,t,0,0,0,0,n,0,0,0,0,1),this}makeShear(e,t,n,a,r,s){return this.set(1,n,r,0,e,1,s,0,t,a,1,0,0,0,0,1),this}compose(e,t,n){let a=this.elements,r=t._x,s=t._y,o=t._z,c=t._w,l=r+r,d=s+s,f=o+o,h=r*l,p=r*d,b=r*f,g=s*d,u=s*f,m=o*f,v=c*l,M=c*d,_=c*f,S=n.x,w=n.y,x=n.z;return a[0]=(1-(g+m))*S,a[1]=(p+_)*S,a[2]=(b-M)*S,a[3]=0,a[4]=(p-_)*w,a[5]=(1-(h+m))*w,a[6]=(u+v)*w,a[7]=0,a[8]=(b+M)*x,a[9]=(u-v)*x,a[10]=(1-(h+g))*x,a[11]=0,a[12]=e.x,a[13]=e.y,a[14]=e.z,a[15]=1,this}decompose(e,t,n){let a=this.elements;e.x=a[12],e.y=a[13],e.z=a[14];let r=this.determinantAffine();if(r===0)return n.set(1,1,1),t.identity(),this;let s=Lr.set(a[0],a[1],a[2]).length(),o=Lr.set(a[4],a[5],a[6]).length(),c=Lr.set(a[8],a[9],a[10]).length();r<0&&(s=-s),bi.copy(this);let l=1/s,d=1/o,f=1/c;return bi.elements[0]*=l,bi.elements[1]*=l,bi.elements[2]*=l,bi.elements[4]*=d,bi.elements[5]*=d,bi.elements[6]*=d,bi.elements[8]*=f,bi.elements[9]*=f,bi.elements[10]*=f,t.setFromRotationMatrix(bi),n.x=s,n.y=o,n.z=c,this}makePerspective(e,t,n,a,r,s,o=ai,c=!1){let l=this.elements,d=2*r/(t-e),f=2*r/(n-a),h=(t+e)/(t-e),p=(n+a)/(n-a),b,g;if(c)b=r/(s-r),g=s*r/(s-r);else if(o===ai)b=-(s+r)/(s-r),g=-2*s*r/(s-r);else if(o===Jr)b=-s/(s-r),g=-s*r/(s-r);else throw new Error("THREE.Matrix4.makePerspective(): Invalid coordinate system: "+o);return l[0]=d,l[4]=0,l[8]=h,l[12]=0,l[1]=0,l[5]=f,l[9]=p,l[13]=0,l[2]=0,l[6]=0,l[10]=b,l[14]=g,l[3]=0,l[7]=0,l[11]=-1,l[15]=0,this}makeOrthographic(e,t,n,a,r,s,o=ai,c=!1){let l=this.elements,d=2/(t-e),f=2/(n-a),h=-(t+e)/(t-e),p=-(n+a)/(n-a),b,g;if(c)b=1/(s-r),g=s/(s-r);else if(o===ai)b=-2/(s-r),g=-(s+r)/(s-r);else if(o===Jr)b=-1/(s-r),g=-r/(s-r);else throw new Error("THREE.Matrix4.makeOrthographic(): Invalid coordinate system: "+o);return l[0]=d,l[4]=0,l[8]=0,l[12]=h,l[1]=0,l[5]=f,l[9]=0,l[13]=p,l[2]=0,l[6]=0,l[10]=b,l[14]=g,l[3]=0,l[7]=0,l[11]=0,l[15]=1,this}equals(e){let t=this.elements,n=e.elements;for(let a=0;a<16;a++)if(t[a]!==n[a])return!1;return!0}fromArray(e,t=0){for(let n=0;n<16;n++)this.elements[n]=e[n+t];return this}toArray(e=[],t=0){let n=this.elements;return e[t]=n[0],e[t+1]=n[1],e[t+2]=n[2],e[t+3]=n[3],e[t+4]=n[4],e[t+5]=n[5],e[t+6]=n[6],e[t+7]=n[7],e[t+8]=n[8],e[t+9]=n[9],e[t+10]=n[10],e[t+11]=n[11],e[t+12]=n[12],e[t+13]=n[13],e[t+14]=n[14],e[t+15]=n[15],e}},Lr=new N,bi=new Ue,Xg=new N(0,0,0),Kg=new N(1,1,1),Ea=new N,qo=new N,Zn=new N,Qf=new Ue,$f=new zn,sa=class i{constructor(e=0,t=0,n=0,a=i.DEFAULT_ORDER){this.isEuler=!0,this._x=e,this._y=t,this._z=n,this._order=a}get x(){return this._x}set x(e){this._x=e,this._onChangeCallback()}get y(){return this._y}set y(e){this._y=e,this._onChangeCallback()}get z(){return this._z}set z(e){this._z=e,this._onChangeCallback()}get order(){return this._order}set order(e){this._order=e,this._onChangeCallback()}set(e,t,n,a=this._order){return this._x=e,this._y=t,this._z=n,this._order=a,this._onChangeCallback(),this}clone(){return new this.constructor(this._x,this._y,this._z,this._order)}copy(e){return this._x=e._x,this._y=e._y,this._z=e._z,this._order=e._order,this._onChangeCallback(),this}setFromRotationMatrix(e,t=this._order,n=!0){let a=e.elements,r=a[0],s=a[4],o=a[8],c=a[1],l=a[5],d=a[9],f=a[2],h=a[6],p=a[10];switch(t){case"XYZ":this._y=Math.asin(lt(o,-1,1)),Math.abs(o)<.9999999?(this._x=Math.atan2(-d,p),this._z=Math.atan2(-s,r)):(this._x=Math.atan2(h,l),this._z=0);break;case"YXZ":this._x=Math.asin(-lt(d,-1,1)),Math.abs(d)<.9999999?(this._y=Math.atan2(o,p),this._z=Math.atan2(c,l)):(this._y=Math.atan2(-f,r),this._z=0);break;case"ZXY":this._x=Math.asin(lt(h,-1,1)),Math.abs(h)<.9999999?(this._y=Math.atan2(-f,p),this._z=Math.atan2(-s,l)):(this._y=0,this._z=Math.atan2(c,r));break;case"ZYX":this._y=Math.asin(-lt(f,-1,1)),Math.abs(f)<.9999999?(this._x=Math.atan2(h,p),this._z=Math.atan2(c,r)):(this._x=0,this._z=Math.atan2(-s,l));break;case"YZX":this._z=Math.asin(lt(c,-1,1)),Math.abs(c)<.9999999?(this._x=Math.atan2(-d,l),this._y=Math.atan2(-f,r)):(this._x=0,this._y=Math.atan2(o,p));break;case"XZY":this._z=Math.asin(-lt(s,-1,1)),Math.abs(s)<.9999999?(this._x=Math.atan2(h,l),this._y=Math.atan2(o,r)):(this._x=Math.atan2(-d,p),this._y=0);break;default:Oe("Euler: .setFromRotationMatrix() encountered an unknown order: "+t)}return this._order=t,n===!0&&this._onChangeCallback(),this}setFromQuaternion(e,t,n){return Qf.makeRotationFromQuaternion(e),this.setFromRotationMatrix(Qf,t,n)}setFromVector3(e,t=this._order){return this.set(e.x,e.y,e.z,t)}reorder(e){return $f.setFromEuler(this),this.setFromQuaternion($f,e)}equals(e){return e._x===this._x&&e._y===this._y&&e._z===this._z&&e._order===this._order}fromArray(e){return this._x=e[0],this._y=e[1],this._z=e[2],e[3]!==void 0&&(this._order=e[3]),this._onChangeCallback(),this}toArray(e=[],t=0){return e[t]=this._x,e[t+1]=this._y,e[t+2]=this._z,e[t+3]=this._order,e}_onChange(e){return this._onChangeCallback=e,this}_onChangeCallback(){}*[Symbol.iterator](){yield this._x,yield this._y,yield this._z,yield this._order}};sa.DEFAULT_ORDER="XYZ";var Qs=class{constructor(){this.mask=1}set(e){this.mask=(1<<e|0)>>>0}enable(e){this.mask|=1<<e|0}enableAll(){this.mask=-1}toggle(e){this.mask^=1<<e|0}disable(e){this.mask&=~(1<<e|0)}disableAll(){this.mask=0}test(e){return(this.mask&e.mask)!==0}isEnabled(e){return(this.mask&(1<<e|0))!==0}},Jg=0,eu=new N,Dr=new zn,$i=new Ue,Xo=new N,Us=new N,Yg=new N,Zg=new zn,tu=new N(1,0,0),nu=new N(0,1,0),iu=new N(0,0,1),au={type:"added"},Qg={type:"removed"},Fr={type:"childadded",child:null},dd={type:"childremoved",child:null},hd=!0,fd=!0,Zt=class i extends Fi{constructor(){super(),this.isObject3D=!0,Object.defineProperty(this,"id",{value:Jg++}),this.uuid=Vi(),this.name="",this.type="Object3D",this.parent=null,this.children=[],this.up=i.DEFAULT_UP.clone();let e=new N,t=new sa,n=new zn,a=new N(1,1,1);function r(){n.setFromEuler(t,!1)}function s(){t.setFromQuaternion(n,void 0,!1)}t._onChange(r),n._onChange(s),Object.defineProperties(this,{position:{configurable:!0,enumerable:!0,value:e},rotation:{configurable:!0,enumerable:!0,value:t},quaternion:{configurable:!0,enumerable:!0,value:n},scale:{configurable:!0,enumerable:!0,value:a},modelViewMatrix:{value:new Ue},normalMatrix:{value:new Xe}}),this.matrix=new Ue,this.matrixWorld=new Ue,this.matrixAutoUpdate=hd,this.matrixWorldAutoUpdate=fd,this.matrixWorldNeedsUpdate=!1,this.layers=new Qs,this.visible=!0,this.castShadow=!1,this.receiveShadow=!1,this.frustumCulled=!0,this.renderOrder=0,this.animations=[],this.customDepthMaterial=void 0,this.customDistanceMaterial=void 0,this.static=!1,this.userData={},this.pivot=null}onBeforeShadow(){}onAfterShadow(){}onBeforeRender(){}onAfterRender(){}applyMatrix4(e){this.matrixAutoUpdate&&this.updateMatrix(),this.matrix.premultiply(e),this.matrix.decompose(this.position,this.quaternion,this.scale),this.pivot!==null&&this.position.copy(this.pivot).applyMatrix4(this.matrix).sub(this.pivot)}applyQuaternion(e){return this.quaternion.premultiply(e),this}setRotationFromAxisAngle(e,t){this.quaternion.setFromAxisAngle(e,t)}setRotationFromEuler(e){this.quaternion.setFromEuler(e,!0)}setRotationFromMatrix(e){this.quaternion.setFromRotationMatrix(e)}setRotationFromQuaternion(e){this.quaternion.copy(e)}rotateOnAxis(e,t){return Dr.setFromAxisAngle(e,t),this.quaternion.multiply(Dr),this}rotateOnWorldAxis(e,t){return Dr.setFromAxisAngle(e,t),this.quaternion.premultiply(Dr),this}rotateX(e){return this.rotateOnAxis(tu,e)}rotateY(e){return this.rotateOnAxis(nu,e)}rotateZ(e){return this.rotateOnAxis(iu,e)}translateOnAxis(e,t){return eu.copy(e).applyQuaternion(this.quaternion),this.position.add(eu.multiplyScalar(t)),this}translateX(e){return this.translateOnAxis(tu,e)}translateY(e){return this.translateOnAxis(nu,e)}translateZ(e){return this.translateOnAxis(iu,e)}localToWorld(e){return this.updateWorldMatrix(!0,!1),e.applyMatrix4(this.matrixWorld)}worldToLocal(e){return this.updateWorldMatrix(!0,!1),e.applyMatrix4($i.copy(this.matrixWorld).invert())}lookAt(e,t,n){e.isVector3?Xo.copy(e):Xo.set(e,t,n);let a=this.parent;this.updateWorldMatrix(!0,!1),Us.setFromMatrixPosition(this.matrixWorld),this.isCamera||this.isLight?$i.lookAt(Us,Xo,this.up):$i.lookAt(Xo,Us,this.up),this.quaternion.setFromRotationMatrix($i),a&&($i.extractRotation(a.matrixWorld),Dr.setFromRotationMatrix($i),this.quaternion.premultiply(Dr.invert()))}add(e){if(arguments.length>1){for(let t=0;t<arguments.length;t++)this.add(arguments[t]);return this}return e===this?(Je("Object3D.add: object can't be added as a child of itself.",e),this):(e&&e.isObject3D?(e.removeFromParent(),e.parent=this,this.children.push(e),e.dispatchEvent(au),Fr.child=e,this.dispatchEvent(Fr),Fr.child=null):Je("Object3D.add: object not an instance of THREE.Object3D.",e),this)}remove(e){if(arguments.length>1){for(let n=0;n<arguments.length;n++)this.remove(arguments[n]);return this}let t=this.children.indexOf(e);return t!==-1&&(e.parent=null,this.children.splice(t,1),e.dispatchEvent(Qg),dd.child=e,this.dispatchEvent(dd),dd.child=null),this}removeFromParent(){let e=this.parent;return e!==null&&e.remove(this),this}clear(){return this.remove(...this.children)}attach(e){return this.updateWorldMatrix(!0,!1),$i.copy(this.matrixWorld).invert(),e.parent!==null&&(e.parent.updateWorldMatrix(!0,!1),$i.multiply(e.parent.matrixWorld)),e.applyMatrix4($i),e.removeFromParent(),e.parent=this,this.children.push(e),e.updateWorldMatrix(!1,!0),e.dispatchEvent(au),Fr.child=e,this.dispatchEvent(Fr),Fr.child=null,this}getObjectById(e){return this.getObjectByProperty("id",e)}getObjectByName(e){return this.getObjectByProperty("name",e)}getObjectByProperty(e,t){if(this[e]===t)return this;for(let n=0,a=this.children.length;n<a;n++){let s=this.children[n].getObjectByProperty(e,t);if(s!==void 0)return s}}getObjectsByProperty(e,t,n=[]){this[e]===t&&n.push(this);let a=this.children;for(let r=0,s=a.length;r<s;r++)a[r].getObjectsByProperty(e,t,n);return n}getWorldPosition(e){return this.updateWorldMatrix(!0,!1),e.setFromMatrixPosition(this.matrixWorld)}getWorldQuaternion(e){return this.updateWorldMatrix(!0,!1),this.matrixWorld.decompose(Us,e,Yg),e}getWorldScale(e){return this.updateWorldMatrix(!0,!1),this.matrixWorld.decompose(Us,Zg,e),e}getWorldDirection(e){this.updateWorldMatrix(!0,!1);let t=this.matrixWorld.elements;return e.set(t[8],t[9],t[10]).normalize()}raycast(){}intersectsFrustum(){return!0}traverse(e){e(this);let t=this.children;for(let n=0,a=t.length;n<a;n++)t[n].traverse(e)}traverseVisible(e){if(this.visible===!1)return;e(this);let t=this.children;for(let n=0,a=t.length;n<a;n++)t[n].traverseVisible(e)}traverseAncestors(e){let t=this.parent;t!==null&&(e(t),t.traverseAncestors(e))}updateMatrix(){this.matrix.compose(this.position,this.quaternion,this.scale);let e=this.pivot;if(e!==null){let t=e.x,n=e.y,a=e.z,r=this.matrix.elements;r[12]+=t-r[0]*t-r[4]*n-r[8]*a,r[13]+=n-r[1]*t-r[5]*n-r[9]*a,r[14]+=a-r[2]*t-r[6]*n-r[10]*a}this.matrixWorldNeedsUpdate=!0}updateMatrixWorld(e){this.matrixAutoUpdate&&this.updateMatrix(),(this.matrixWorldNeedsUpdate||e)&&(this.matrixWorldAutoUpdate===!0&&(this.parent===null?this.matrixWorld.copy(this.matrix):this.matrixWorld.multiplyMatrices(this.parent.matrixWorld,this.matrix)),this.matrixWorldNeedsUpdate=!1,e=!0);let t=this.children;for(let n=0,a=t.length;n<a;n++)t[n].updateMatrixWorld(e)}updateWorldMatrix(e,t,n=!1){let a=this.parent;if(e===!0&&a!==null&&a.updateWorldMatrix(!0,!1)===!0&&(n=!0),this.matrixAutoUpdate&&this.updateMatrix(),(this.matrixWorldNeedsUpdate||n)&&(this.matrixWorldAutoUpdate===!0&&(this.parent===null?this.matrixWorld.copy(this.matrix):this.matrixWorld.multiplyMatrices(this.parent.matrixWorld,this.matrix)),this.matrixWorldNeedsUpdate=!1,n=!0),t===!0){let r=this.children;for(let s=0,o=r.length;s<o;s++)r[s].updateWorldMatrix(!1,!0,n)}return n}toJSON(e){let t=e===void 0||typeof e=="string",n={};t&&(e={geometries:{},materials:{},textures:{},images:{},shapes:{},skeletons:{},animations:{},nodes:{}},n.metadata={version:4.7,type:"Object",generator:"Object3D.toJSON"});let a={};a.uuid=this.uuid,a.type=this.type,a.name=this.name,a.castShadow=this.castShadow,a.receiveShadow=this.receiveShadow,a.visible=this.visible,a.frustumCulled=this.frustumCulled,a.renderOrder=this.renderOrder,a.static=this.static,a.matrixAutoUpdate=this.matrixAutoUpdate,a.matrixWorldAutoUpdate=this.matrixWorldAutoUpdate,Object.keys(this.userData).length>0&&(a.userData=this.userData),a.layers=this.layers.mask,a.matrix=this.matrix.toArray(),a.up=this.up.toArray(),this.pivot!==null&&(a.pivot=this.pivot.toArray()),this.morphTargetDictionary!==void 0&&(a.morphTargetDictionary=Object.assign({},this.morphTargetDictionary)),this.morphTargetInfluences!==void 0&&(a.morphTargetInfluences=this.morphTargetInfluences.slice()),this.isMesh&&(a.count=this.count),this.isInstancedMesh&&(a.type="InstancedMesh",a.instanceMatrix=this.instanceMatrix.toJSON(),this.instanceColor!==null&&(a.instanceColor=this.instanceColor.toJSON()),this.morphTexture!==null&&(a.morphTexture=this.morphTexture.toJSON(e))),this.isBatchedMesh&&(a.type="BatchedMesh",a.perObjectFrustumCulled=this.perObjectFrustumCulled,a.sortObjects=this.sortObjects,a.drawRanges=this._drawRanges,a.reservedRanges=this._reservedRanges,a.geometryInfo=this._geometryInfo.map(o=>({...o,boundingBox:o.boundingBox?o.boundingBox.toJSON():void 0,boundingSphere:o.boundingSphere?o.boundingSphere.toJSON():void 0})),a.instanceInfo=this._instanceInfo.map(o=>({...o})),a.availableInstanceIds=this._availableInstanceIds.slice(),a.availableGeometryIds=this._availableGeometryIds.slice(),a.nextIndexStart=this._nextIndexStart,a.nextVertexStart=this._nextVertexStart,a.geometryCount=this._geometryCount,a.maxInstanceCount=this._maxInstanceCount,a.maxVertexCount=this._maxVertexCount,a.maxIndexCount=this._maxIndexCount,a.geometryInitialized=this._geometryInitialized,a.matricesTexture=this._matricesTexture.toJSON(e),a.indirectTexture=this._indirectTexture.toJSON(e),this._colorsTexture!==null&&(a.colorsTexture=this._colorsTexture.toJSON(e)),this.boundingSphere!==null&&(a.boundingSphere=this.boundingSphere.toJSON()),this.boundingBox!==null&&(a.boundingBox=this.boundingBox.toJSON()));function r(o,c){return o[c.uuid]===void 0&&(o[c.uuid]=c.toJSON(e)),c.uuid}if(this.isScene)this.background&&(this.background.isColor?a.background=this.background.toJSON():this.background.isTexture&&(a.background=this.background.toJSON(e).uuid)),this.environment&&this.environment.isTexture&&this.environment.isRenderTargetTexture!==!0&&(a.environment=this.environment.toJSON(e).uuid);else if(this.isMesh||this.isLine||this.isPoints){a.geometry=r(e.geometries,this.geometry);let o=this.geometry.parameters;if(o!==void 0&&o.shapes!==void 0){let c=o.shapes;if(Array.isArray(c))for(let l=0,d=c.length;l<d;l++){let f=c[l];r(e.shapes,f)}else r(e.shapes,c)}}if(this.isSkinnedMesh&&(a.bindMode=this.bindMode,a.bindMatrix=this.bindMatrix.toArray(),this.skeleton!==void 0&&(r(e.skeletons,this.skeleton),a.skeleton=this.skeleton.uuid)),this.material!==void 0)if(Array.isArray(this.material)){let o=[];for(let c=0,l=this.material.length;c<l;c++)o.push(r(e.materials,this.material[c]));a.material=o}else a.material=r(e.materials,this.material);if(this.children.length>0){a.children=[];for(let o=0;o<this.children.length;o++)a.children.push(this.children[o].toJSON(e).object)}if(this.animations.length>0){a.animations=[];for(let o=0;o<this.animations.length;o++){let c=this.animations[o];a.animations.push(r(e.animations,c))}}if(t){let o=s(e.geometries),c=s(e.materials),l=s(e.textures),d=s(e.images),f=s(e.shapes),h=s(e.skeletons),p=s(e.animations),b=s(e.nodes);o.length>0&&(n.geometries=o),c.length>0&&(n.materials=c),l.length>0&&(n.textures=l),d.length>0&&(n.images=d),f.length>0&&(n.shapes=f),h.length>0&&(n.skeletons=h),p.length>0&&(n.animations=p),b.length>0&&(n.nodes=b)}return n.object=a,n;function s(o){let c=[];for(let l in o){let d=o[l];delete d.metadata,c.push(d)}return c}}clone(e){return new this.constructor().copy(this,e)}copy(e,t=!0){if(this.name=e.name,this.up.copy(e.up),this.position.copy(e.position),this.rotation.order=e.rotation.order,this.quaternion.copy(e.quaternion),this.scale.copy(e.scale),this.pivot=e.pivot!==null?e.pivot.clone():null,this.matrix.copy(e.matrix),this.matrixWorld.copy(e.matrixWorld),this.matrixAutoUpdate=e.matrixAutoUpdate,this.matrixWorldAutoUpdate=e.matrixWorldAutoUpdate,this.matrixWorldNeedsUpdate=e.matrixWorldNeedsUpdate,this.layers.mask=e.layers.mask,this.visible=e.visible,this.castShadow=e.castShadow,this.receiveShadow=e.receiveShadow,this.frustumCulled=e.frustumCulled,this.renderOrder=e.renderOrder,this.static=e.static,this.animations=e.animations.slice(),this.userData=JSON.parse(JSON.stringify(e.userData)),t===!0)for(let n=0;n<e.children.length;n++){let a=e.children[n];this.add(a.clone())}return this}dispose(){this.dispatchEvent({type:"dispose"})}static get DEFAULT_MATRIX_AUTO_UPDATE(){return ri('Object3D: "DEFAULT_MATRIX_AUTO_UPDATE" has been deprecated. Set "matrixAutoUpdate" per object instead.'),hd}static set DEFAULT_MATRIX_AUTO_UPDATE(e){ri('Object3D: "DEFAULT_MATRIX_AUTO_UPDATE" has been deprecated. Set "matrixAutoUpdate" per object instead.'),hd=e}static get DEFAULT_MATRIX_WORLD_AUTO_UPDATE(){return ri('Object3D: "DEFAULT_MATRIX_WORLD_AUTO_UPDATE" has been deprecated. Set "matrixWorldAutoUpdate" per object instead.'),fd}static set DEFAULT_MATRIX_WORLD_AUTO_UPDATE(e){ri('Object3D: "DEFAULT_MATRIX_WORLD_AUTO_UPDATE" has been deprecated. Set "matrixWorldAutoUpdate" per object instead.'),fd=e}};Zt.DEFAULT_UP=new N(0,1,0);var $t=class extends Zt{constructor(){super(),this.isGroup=!0,this.type="Group"}},$g={type:"move"},$r=class{constructor(){this._targetRay=null,this._grip=null,this._hand=null}getHandSpace(){return this._hand===null&&(this._hand=new $t,this._hand.matrixAutoUpdate=!1,this._hand.visible=!1,this._hand.joints={},this._hand.inputState={pinching:!1}),this._hand}getTargetRaySpace(){return this._targetRay===null&&(this._targetRay=new $t,this._targetRay.matrixAutoUpdate=!1,this._targetRay.visible=!1,this._targetRay.hasLinearVelocity=!1,this._targetRay.linearVelocity=new N,this._targetRay.hasAngularVelocity=!1,this._targetRay.angularVelocity=new N),this._targetRay}getGripSpace(){return this._grip===null&&(this._grip=new $t,this._grip.matrixAutoUpdate=!1,this._grip.visible=!1,this._grip.hasLinearVelocity=!1,this._grip.linearVelocity=new N,this._grip.hasAngularVelocity=!1,this._grip.angularVelocity=new N,this._grip.eventsEnabled=!1),this._grip}dispatchEvent(e){return this._targetRay!==null&&this._targetRay.dispatchEvent(e),this._grip!==null&&this._grip.dispatchEvent(e),this._hand!==null&&this._hand.dispatchEvent(e),this}connect(e){if(e&&e.hand){let t=this._hand;if(t)for(let n of e.hand.values())this._getHandJoint(t,n)}return this.dispatchEvent({type:"connected",data:e}),this}disconnect(e){return this.dispatchEvent({type:"disconnected",data:e}),this._targetRay!==null&&(this._targetRay.visible=!1),this._grip!==null&&(this._grip.visible=!1),this._hand!==null&&(this._hand.visible=!1),this}update(e,t,n){let a=null,r=null,s=null,o=this._targetRay,c=this._grip,l=this._hand;if(e&&t.session.visibilityState!=="visible-blurred"){if(l&&e.hand){s=!0;for(let g of e.hand.values()){let u=t.getJointPose(g,n),m=this._getHandJoint(l,g);u!==null&&(m.matrix.fromArray(u.transform.matrix),m.matrix.decompose(m.position,m.quaternion,m.scale),m.matrixWorldNeedsUpdate=!0,m.jointRadius=u.radius),m.visible=u!==null}let d=l.joints["index-finger-tip"],f=l.joints["thumb-tip"],h=d.position.distanceTo(f.position),p=.02,b=.005;l.inputState.pinching&&h>p+b?(l.inputState.pinching=!1,this.dispatchEvent({type:"pinchend",handedness:e.handedness,target:this})):!l.inputState.pinching&&h<=p-b&&(l.inputState.pinching=!0,this.dispatchEvent({type:"pinchstart",handedness:e.handedness,target:this}))}else c!==null&&e.gripSpace&&(r=t.getPose(e.gripSpace,n),r!==null&&(c.matrix.fromArray(r.transform.matrix),c.matrix.decompose(c.position,c.quaternion,c.scale),c.matrixWorldNeedsUpdate=!0,r.linearVelocity?(c.hasLinearVelocity=!0,c.linearVelocity.copy(r.linearVelocity)):c.hasLinearVelocity=!1,r.angularVelocity?(c.hasAngularVelocity=!0,c.angularVelocity.copy(r.angularVelocity)):c.hasAngularVelocity=!1,c.eventsEnabled&&c.dispatchEvent({type:"gripUpdated",data:e,target:this})));o!==null&&(a=t.getPose(e.targetRaySpace,n),a===null&&r!==null&&(a=r),a!==null&&(o.matrix.fromArray(a.transform.matrix),o.matrix.decompose(o.position,o.quaternion,o.scale),o.matrixWorldNeedsUpdate=!0,a.linearVelocity?(o.hasLinearVelocity=!0,o.linearVelocity.copy(a.linearVelocity)):o.hasLinearVelocity=!1,a.angularVelocity?(o.hasAngularVelocity=!0,o.angularVelocity.copy(a.angularVelocity)):o.hasAngularVelocity=!1,this.dispatchEvent($g)))}return o!==null&&(o.visible=a!==null),c!==null&&(c.visible=r!==null),l!==null&&(l.visible=s!==null),this}_getHandJoint(e,t){if(e.joints[t.jointName]===void 0){let n=new $t;n.matrixAutoUpdate=!1,n.visible=!1,e.joints[t.jointName]=n,e.add(n)}return e.joints[t.jointName]}},gp={aliceblue:15792383,antiquewhite:16444375,aqua:65535,aquamarine:8388564,azure:15794175,beige:16119260,bisque:16770244,black:0,blanchedalmond:16772045,blue:255,blueviolet:9055202,brown:10824234,burlywood:14596231,cadetblue:6266528,chartreuse:8388352,chocolate:13789470,coral:16744272,cornflowerblue:6591981,cornsilk:16775388,crimson:14423100,cyan:65535,darkblue:139,darkcyan:35723,darkgoldenrod:12092939,darkgray:11119017,darkgreen:25600,darkgrey:11119017,darkkhaki:12433259,darkmagenta:9109643,darkolivegreen:5597999,darkorange:16747520,darkorchid:10040012,darkred:9109504,darksalmon:15308410,darkseagreen:9419919,darkslateblue:4734347,darkslategray:3100495,darkslategrey:3100495,darkturquoise:52945,darkviolet:9699539,deeppink:16716947,deepskyblue:49151,dimgray:6908265,dimgrey:6908265,dodgerblue:2003199,firebrick:11674146,floralwhite:16775920,forestgreen:2263842,fuchsia:16711935,gainsboro:14474460,ghostwhite:16316671,gold:16766720,goldenrod:14329120,gray:8421504,green:32768,greenyellow:11403055,grey:8421504,honeydew:15794160,hotpink:16738740,indianred:13458524,indigo:4915330,ivory:16777200,khaki:15787660,lavender:15132410,lavenderblush:16773365,lawngreen:8190976,lemonchiffon:16775885,lightblue:11393254,lightcoral:15761536,lightcyan:14745599,lightgoldenrodyellow:16448210,lightgray:13882323,lightgreen:9498256,lightgrey:13882323,lightpink:16758465,lightsalmon:16752762,lightseagreen:2142890,lightskyblue:8900346,lightslategray:7833753,lightslategrey:7833753,lightsteelblue:11584734,lightyellow:16777184,lime:65280,limegreen:3329330,linen:16445670,magenta:16711935,maroon:8388608,mediumaquamarine:6737322,mediumblue:205,mediumorchid:12211667,mediumpurple:9662683,mediumseagreen:3978097,mediumslateblue:8087790,mediumspringgreen:64154,mediumturquoise:4772300,mediumvioletred:13047173,midnightblue:1644912,mintcream:16121850,mistyrose:16770273,moccasin:16770229,navajowhite:16768685,navy:128,oldlace:16643558,olive:8421376,olivedrab:7048739,orange:16753920,orangered:16729344,orchid:14315734,palegoldenrod:15657130,palegreen:10025880,paleturquoise:11529966,palevioletred:14381203,papayawhip:16773077,peachpuff:16767673,peru:13468991,pink:16761035,plum:14524637,powderblue:11591910,purple:8388736,rebeccapurple:6697881,red:16711680,rosybrown:12357519,royalblue:4286945,saddlebrown:9127187,salmon:16416882,sandybrown:16032864,seagreen:3050327,seashell:16774638,sienna:10506797,silver:12632256,skyblue:8900331,slateblue:6970061,slategray:7372944,slategrey:7372944,snow:16775930,springgreen:65407,steelblue:4620980,tan:13808780,teal:32896,thistle:14204888,tomato:16737095,turquoise:4251856,violet:15631086,wheat:16113331,white:16777215,whitesmoke:16119285,yellow:16776960,yellowgreen:10145074},gi={h:0,s:0,l:0},Xa={h:0,s:0,l:0};function ud(i,e,t){return t<0&&(t+=1),t>1&&(t-=1),t<1/6?i+(e-i)*6*t:t<1/2?e:t<2/3?i+(e-i)*6*(2/3-t):i}var Pe=class{constructor(e,t,n){return this.isColor=!0,this.r=1,this.g=1,this.b=1,this.set(e,t,n)}set(e,t,n){if(t===void 0&&n===void 0){let a=e;a&&a.isColor?this.copy(a):typeof a=="number"?this.setHex(a):typeof a=="string"&&this.setStyle(a)}else this.setRGB(e,t,n);return this}setScalar(e){return this.r=e,this.g=e,this.b=e,this}setHex(e,t=kt){return e=Math.floor(e),this.r=(e>>16&255)/255,this.g=(e>>8&255)/255,this.b=(e&255)/255,rt.colorSpaceToWorking(this,t),this}setRGB(e,t,n,a=rt.workingColorSpace){return this.r=e,this.g=t,this.b=n,rt.colorSpaceToWorking(this,a),this}setHSL(e,t,n,a=rt.workingColorSpace){if(e=mh(e,1),t=lt(t,0,1),n=lt(n,0,1),t===0)this.r=this.g=this.b=n;else{let r=n<=.5?n*(1+t):n+t-n*t,s=2*n-r;this.r=ud(s,r,e+1/3),this.g=ud(s,r,e),this.b=ud(s,r,e-1/3)}return rt.colorSpaceToWorking(this,a),this}setStyle(e,t=kt){function n(r){r!==void 0&&parseFloat(r)<1&&Oe("Color: Alpha component of "+e+" will be ignored.")}let a;if(a=/^(\w+)\(([^\)]*)\)/.exec(e)){let r,s=a[1],o=a[2];switch(s){case"rgb":case"rgba":if(r=/^\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*(?:,\s*(\d+(?:\.\d+)?|\.\d+)\s*)?$/.exec(o))return n(r[4]),this.setRGB(Math.min(255,parseInt(r[1],10))/255,Math.min(255,parseInt(r[2],10))/255,Math.min(255,parseInt(r[3],10))/255,t);if(r=/^\s*(\d+(?:\.\d+)?|\.\d+)\%\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*(?:,\s*(\d+(?:\.\d+)?|\.\d+)\s*)?$/.exec(o))return n(r[4]),this.setRGB(Math.min(100,parseFloat(r[1]))/100,Math.min(100,parseFloat(r[2]))/100,Math.min(100,parseFloat(r[3]))/100,t);break;case"hsl":case"hsla":if(r=/^\s*([+-]?(?:\d+(?:\.\d+)?|\.\d+))\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*,\s*(\d+(?:\.\d+)?|\.\d+)\%\s*(?:,\s*(\d+(?:\.\d+)?|\.\d+)\s*)?$/.exec(o))return n(r[4]),this.setHSL(parseFloat(r[1])/360,parseFloat(r[2])/100,parseFloat(r[3])/100,t);break;default:Oe("Color: Unknown color model "+e)}}else if(a=/^\#([A-Fa-f\d]+)$/.exec(e)){let r=a[1],s=r.length;if(s===3)return this.setRGB(parseInt(r.charAt(0),16)/15,parseInt(r.charAt(1),16)/15,parseInt(r.charAt(2),16)/15,t);if(s===6)return this.setHex(parseInt(r,16),t);Oe("Color: Invalid hex color "+e)}else if(e&&e.length>0)return this.setColorName(e,t);return this}setColorName(e,t=kt){let n=gp[e.toLowerCase()];return n!==void 0?this.setHex(n,t):Oe("Color: Unknown color "+e),this}clone(){return new this.constructor(this.r,this.g,this.b)}copy(e){return this.r=e.r,this.g=e.g,this.b=e.b,this}copySRGBToLinear(e){return this.r=ra(e.r),this.g=ra(e.g),this.b=ra(e.b),this}copyLinearToSRGB(e){return this.r=qr(e.r),this.g=qr(e.g),this.b=qr(e.b),this}convertSRGBToLinear(){return this.copySRGBToLinear(this),this}convertLinearToSRGB(){return this.copyLinearToSRGB(this),this}getHex(e=kt){return rt.workingToColorSpace(kn.copy(this),e),Math.round(lt(kn.r*255,0,255))*65536+Math.round(lt(kn.g*255,0,255))*256+Math.round(lt(kn.b*255,0,255))}getHexString(e=kt){return("000000"+this.getHex(e).toString(16)).slice(-6)}getHSL(e,t=rt.workingColorSpace){rt.workingToColorSpace(kn.copy(this),t);let n=kn.r,a=kn.g,r=kn.b,s=Math.max(n,a,r),o=Math.min(n,a,r),c,l,d=(o+s)/2;if(o===s)c=0,l=0;else{let f=s-o;switch(l=d<=.5?f/(s+o):f/(2-s-o),s){case n:c=(a-r)/f+(a<r?6:0);break;case a:c=(r-n)/f+2;break;case r:c=(n-a)/f+4;break}c/=6}return e.h=c,e.s=l,e.l=d,e}getRGB(e,t=rt.workingColorSpace){return rt.workingToColorSpace(kn.copy(this),t),e.r=kn.r,e.g=kn.g,e.b=kn.b,e}getStyle(e=kt){rt.workingToColorSpace(kn.copy(this),e);let t=kn.r,n=kn.g,a=kn.b;return e!==kt?`color(${e} ${t.toFixed(3)} ${n.toFixed(3)} ${a.toFixed(3)})`:`rgb(${Math.round(t*255)},${Math.round(n*255)},${Math.round(a*255)})`}offsetHSL(e,t,n){return this.getHSL(gi),this.setHSL(gi.h+e,gi.s+t,gi.l+n)}add(e){return this.r+=e.r,this.g+=e.g,this.b+=e.b,this}addColors(e,t){return this.r=e.r+t.r,this.g=e.g+t.g,this.b=e.b+t.b,this}addScalar(e){return this.r+=e,this.g+=e,this.b+=e,this}sub(e){return this.r=Math.max(0,this.r-e.r),this.g=Math.max(0,this.g-e.g),this.b=Math.max(0,this.b-e.b),this}multiply(e){return this.r*=e.r,this.g*=e.g,this.b*=e.b,this}multiplyScalar(e){return this.r*=e,this.g*=e,this.b*=e,this}lerp(e,t){return this.r+=(e.r-this.r)*t,this.g+=(e.g-this.g)*t,this.b+=(e.b-this.b)*t,this}lerpColors(e,t,n){return this.r=e.r+(t.r-e.r)*n,this.g=e.g+(t.g-e.g)*n,this.b=e.b+(t.b-e.b)*n,this}lerpHSL(e,t){this.getHSL(gi),e.getHSL(Xa),gi.s===0&&(gi.h=Xa.h),Xa.s===0&&(Xa.h=gi.h);let n=Ks(gi.h,Xa.h,t),a=Ks(gi.s,Xa.s,t),r=Ks(gi.l,Xa.l,t);return this.setHSL(n,a,r),this}setFromVector3(e){return this.r=e.x,this.g=e.y,this.b=e.z,this}applyMatrix3(e){let t=this.r,n=this.g,a=this.b,r=e.elements;return this.r=r[0]*t+r[3]*n+r[6]*a,this.g=r[1]*t+r[4]*n+r[7]*a,this.b=r[2]*t+r[5]*n+r[8]*a,this}equals(e){return e.r===this.r&&e.g===this.g&&e.b===this.b}fromArray(e,t=0){return this.r=e[t],this.g=e[t+1],this.b=e[t+2],this}toArray(e=[],t=0){return e[t]=this.r,e[t+1]=this.g,e[t+2]=this.b,e}fromBufferAttribute(e,t){return this.r=e.getX(t),this.g=e.getY(t),this.b=e.getZ(t),this}toJSON(){return this.getHex()}*[Symbol.iterator](){yield this.r,yield this.g,yield this.b}},kn=new Pe;Pe.NAMES=gp;var $s=class i{constructor(e,t=25e-5){this.isFogExp2=!0,this.name="",this.color=new Pe(e),this.density=t}clone(){return new i(this.color,this.density)}toJSON(){return{type:"FogExp2",name:this.name,color:this.color.getHex(),density:this.density}}};var oa=class extends Zt{constructor(){super(),this.isScene=!0,this.type="Scene",this.background=null,this.environment=null,this.fog=null,this.backgroundBlurriness=0,this.backgroundIntensity=1,this.backgroundRotation=new sa,this.environmentIntensity=1,this.environmentRotation=new sa,this.overrideMaterial=null,typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("observe",{detail:this}))}copy(e,t){return super.copy(e,t),this.background=e.background!==null?e.background.clone():null,this.environment=e.environment!==null?e.environment.clone():null,this.fog=e.fog!==null?e.fog.clone():null,this.backgroundBlurriness=e.backgroundBlurriness,this.backgroundIntensity=e.backgroundIntensity,this.backgroundRotation.copy(e.backgroundRotation),this.environmentIntensity=e.environmentIntensity,this.environmentRotation.copy(e.environmentRotation),this.overrideMaterial=e.overrideMaterial!==null?e.overrideMaterial.clone():null,this.matrixAutoUpdate=e.matrixAutoUpdate,this}toJSON(e){let t=super.toJSON(e);return this.fog!==null&&(t.object.fog=this.fog.toJSON()),t.object.backgroundBlurriness=this.backgroundBlurriness,t.object.backgroundIntensity=this.backgroundIntensity,t.object.backgroundRotation=this.backgroundRotation.toArray(),t.object.environmentIntensity=this.environmentIntensity,t.object.environmentRotation=this.environmentRotation.toArray(),t}},xi=new N,ea=new N,pd=new N,ta=new N,Nr=new N,Ur=new N,ru=new N,md=new N,bd=new N,gd=new N,xd=new je,vd=new je,yd=new je,eo=class i{constructor(e=new N,t=new N,n=new N){this.a=e,this.b=t,this.c=n}static getNormal(e,t,n,a){a.subVectors(n,t),xi.subVectors(e,t),a.cross(xi);let r=a.lengthSq();return r>0?a.multiplyScalar(1/Math.sqrt(r)):a.set(0,0,0)}static getBarycoord(e,t,n,a,r){xi.subVectors(a,t),ea.subVectors(n,t),pd.subVectors(e,t);let s=xi.dot(xi),o=xi.dot(ea),c=xi.dot(pd),l=ea.dot(ea),d=ea.dot(pd),f=s*l-o*o;if(f===0)return r.set(0,0,0),null;let h=1/f,p=(l*c-o*d)*h,b=(s*d-o*c)*h;return r.set(1-p-b,b,p)}static containsPoint(e,t,n,a){return this.getBarycoord(e,t,n,a,ta)===null?!1:ta.x>=0&&ta.y>=0&&ta.x+ta.y<=1}static getInterpolation(e,t,n,a,r,s,o,c){return this.getBarycoord(e,t,n,a,ta)===null?(c.x=0,c.y=0,"z"in c&&(c.z=0),"w"in c&&(c.w=0),null):(c.setScalar(0),c.addScaledVector(r,ta.x),c.addScaledVector(s,ta.y),c.addScaledVector(o,ta.z),c)}static getInterpolatedAttribute(e,t,n,a,r,s){return xd.setScalar(0),vd.setScalar(0),yd.setScalar(0),xd.fromBufferAttribute(e,t),vd.fromBufferAttribute(e,n),yd.fromBufferAttribute(e,a),s.setScalar(0),s.addScaledVector(xd,r.x),s.addScaledVector(vd,r.y),s.addScaledVector(yd,r.z),s}static isFrontFacing(e,t,n,a){return xi.subVectors(n,t),ea.subVectors(e,t),xi.cross(ea).dot(a)<0}set(e,t,n){return this.a.copy(e),this.b.copy(t),this.c.copy(n),this}setFromPointsAndIndices(e,t,n,a){return this.a.copy(e[t]),this.b.copy(e[n]),this.c.copy(e[a]),this}setFromAttributeAndIndices(e,t,n,a){return this.a.fromBufferAttribute(e,t),this.b.fromBufferAttribute(e,n),this.c.fromBufferAttribute(e,a),this}clone(){return new this.constructor().copy(this)}copy(e){return this.a.copy(e.a),this.b.copy(e.b),this.c.copy(e.c),this}getArea(){return xi.subVectors(this.c,this.b),ea.subVectors(this.a,this.b),xi.cross(ea).length()*.5}getMidpoint(e){return e.addVectors(this.a,this.b).add(this.c).multiplyScalar(1/3)}getNormal(e){return i.getNormal(this.a,this.b,this.c,e)}getPlane(e){return e.setFromCoplanarPoints(this.a,this.b,this.c)}getBarycoord(e,t){return i.getBarycoord(e,this.a,this.b,this.c,t)}getInterpolation(e,t,n,a,r){return i.getInterpolation(e,this.a,this.b,this.c,t,n,a,r)}containsPoint(e){return i.containsPoint(e,this.a,this.b,this.c)}isFrontFacing(e){return i.isFrontFacing(this.a,this.b,this.c,e)}intersectsBox(e){return e.intersectsTriangle(this)}closestPointToPoint(e,t){let n=this.a,a=this.b,r=this.c,s,o;Nr.subVectors(a,n),Ur.subVectors(r,n),md.subVectors(e,n);let c=Nr.dot(md),l=Ur.dot(md);if(c<=0&&l<=0)return t.copy(n);bd.subVectors(e,a);let d=Nr.dot(bd),f=Ur.dot(bd);if(d>=0&&f<=d)return t.copy(a);let h=c*f-d*l;if(h<=0&&c>=0&&d<=0&&c-d>0)return s=c/(c-d),t.copy(n).addScaledVector(Nr,s);gd.subVectors(e,r);let p=Nr.dot(gd),b=Ur.dot(gd);if(b>=0&&p<=b)return t.copy(r);let g=p*l-c*b;if(g<=0&&l>=0&&b<=0)return o=l/(l-b),t.copy(n).addScaledVector(Ur,o);let u=d*b-p*f;if(u<=0&&f-d>=0&&p-b>=0)return ru.subVectors(r,a),o=(f-d)/(f-d+(p-b)),t.copy(a).addScaledVector(ru,o);let m=1/(u+g+h);return s=g*m,o=h*m,t.copy(n).addScaledVector(Nr,s).addScaledVector(Ur,o)}equals(e){return e.a.equals(this.a)&&e.b.equals(this.b)&&e.c.equals(this.c)}},_n=class{constructor(e=new N(1/0,1/0,1/0),t=new N(-1/0,-1/0,-1/0)){this.isBox3=!0,this.min=e,this.max=t}set(e,t){return this.min.copy(e),this.max.copy(t),this}setFromArray(e){this.makeEmpty();for(let t=0,n=e.length;t<n;t+=3)this.expandByPoint(vi.fromArray(e,t));return this}setFromBufferAttribute(e){this.makeEmpty();for(let t=0,n=e.count;t<n;t++)this.expandByPoint(vi.fromBufferAttribute(e,t));return this}setFromPoints(e){this.makeEmpty();for(let t=0,n=e.length;t<n;t++)this.expandByPoint(e[t]);return this}setFromCenterAndSize(e,t){let n=vi.copy(t).multiplyScalar(.5);return this.min.copy(e).sub(n),this.max.copy(e).add(n),this}setFromObject(e,t=!1){return this.makeEmpty(),this.expandByObject(e,t)}clone(){return new this.constructor().copy(this)}copy(e){return this.min.copy(e.min),this.max.copy(e.max),this}makeEmpty(){return this.min.x=this.min.y=this.min.z=1/0,this.max.x=this.max.y=this.max.z=-1/0,this}isEmpty(){return this.max.x<this.min.x||this.max.y<this.min.y||this.max.z<this.min.z}getCenter(e){return this.isEmpty()?e.set(0,0,0):e.addVectors(this.min,this.max).multiplyScalar(.5)}getSize(e){return this.isEmpty()?e.set(0,0,0):e.subVectors(this.max,this.min)}expandByPoint(e){return this.min.min(e),this.max.max(e),this}expandByVector(e){return this.min.sub(e),this.max.add(e),this}expandByScalar(e){return this.min.addScalar(-e),this.max.addScalar(e),this}expandByObject(e,t=!1){e.updateWorldMatrix(!1,!1);let n=e.geometry;if(n!==void 0){let r=n.getAttribute("position");if(t===!0&&r!==void 0&&e.isInstancedMesh!==!0&&e.isBatchedMesh!==!0)for(let s=0,o=r.count;s<o;s++)e.isMesh===!0?e.getVertexPosition(s,vi):vi.fromBufferAttribute(r,s),vi.applyMatrix4(e.matrixWorld),this.expandByPoint(vi);else e.boundingBox!==void 0?(e.boundingBox===null&&e.computeBoundingBox(),Ko.copy(e.boundingBox)):(n.boundingBox===null&&n.computeBoundingBox(),Ko.copy(n.boundingBox)),Ko.applyMatrix4(e.matrixWorld),this.union(Ko)}let a=e.children;for(let r=0,s=a.length;r<s;r++)this.expandByObject(a[r],t);return this}containsPoint(e){return e.x>=this.min.x&&e.x<=this.max.x&&e.y>=this.min.y&&e.y<=this.max.y&&e.z>=this.min.z&&e.z<=this.max.z}containsBox(e){return this.min.x<=e.min.x&&e.max.x<=this.max.x&&this.min.y<=e.min.y&&e.max.y<=this.max.y&&this.min.z<=e.min.z&&e.max.z<=this.max.z}getParameter(e,t){return t.set((e.x-this.min.x)/(this.max.x-this.min.x),(e.y-this.min.y)/(this.max.y-this.min.y),(e.z-this.min.z)/(this.max.z-this.min.z))}intersectsBox(e){return e.max.x>=this.min.x&&e.min.x<=this.max.x&&e.max.y>=this.min.y&&e.min.y<=this.max.y&&e.max.z>=this.min.z&&e.min.z<=this.max.z}intersectsSphere(e){return e.isEmpty()?!1:(this.clampPoint(e.center,vi),vi.distanceToSquared(e.center)<=e.radius*e.radius)}intersectsPlane(e){let t,n;return e.normal.x>0?(t=e.normal.x*this.min.x,n=e.normal.x*this.max.x):(t=e.normal.x*this.max.x,n=e.normal.x*this.min.x),e.normal.y>0?(t+=e.normal.y*this.min.y,n+=e.normal.y*this.max.y):(t+=e.normal.y*this.max.y,n+=e.normal.y*this.min.y),e.normal.z>0?(t+=e.normal.z*this.min.z,n+=e.normal.z*this.max.z):(t+=e.normal.z*this.max.z,n+=e.normal.z*this.min.z),t<=-e.constant&&n>=-e.constant}intersectsTriangle(e){if(this.isEmpty()||(this.getCenter(Os),Jo.subVectors(this.max,Os),Or.subVectors(e.a,Os),Br.subVectors(e.b,Os),zr.subVectors(e.c,Os),!_d(e1,Or,Br,zr,Jo)))return!1;Ra.subVectors(Br,Or),Ca.subVectors(zr,Br),Ka.subVectors(Or,zr);let t=[0,-Ra.z,Ra.y,0,-Ca.z,Ca.y,0,-Ka.z,Ka.y,Ra.z,0,-Ra.x,Ca.z,0,-Ca.x,Ka.z,0,-Ka.x,-Ra.y,Ra.x,0,-Ca.y,Ca.x,0,-Ka.y,Ka.x,0];return _d(t,Or,Br,zr,Jo)?(Yo.crossVectors(Ra,Ca),t=[Yo.x,Yo.y,Yo.z],_d(t,Or,Br,zr,Jo)):!1}clampPoint(e,t){return t.copy(e).clamp(this.min,this.max)}distanceToPoint(e){return this.clampPoint(e,vi).distanceTo(e)}getBoundingSphere(e){return this.isEmpty()?e.makeEmpty():(this.getCenter(e.center),e.radius=this.getSize(vi).length()*.5),e}intersect(e){return this.min.max(e.min),this.max.min(e.max),this.isEmpty()&&this.makeEmpty(),this}union(e){return this.min.min(e.min),this.max.max(e.max),this}applyMatrix4(e){return this.isEmpty()?this:(na[0].set(this.min.x,this.min.y,this.min.z).applyMatrix4(e),na[1].set(this.min.x,this.min.y,this.max.z).applyMatrix4(e),na[2].set(this.min.x,this.max.y,this.min.z).applyMatrix4(e),na[3].set(this.min.x,this.max.y,this.max.z).applyMatrix4(e),na[4].set(this.max.x,this.min.y,this.min.z).applyMatrix4(e),na[5].set(this.max.x,this.min.y,this.max.z).applyMatrix4(e),na[6].set(this.max.x,this.max.y,this.min.z).applyMatrix4(e),na[7].set(this.max.x,this.max.y,this.max.z).applyMatrix4(e),this.setFromPoints(na),this)}translate(e){return this.min.add(e),this.max.add(e),this}equals(e){return e.min.equals(this.min)&&e.max.equals(this.max)}toJSON(){return{min:this.min.toArray(),max:this.max.toArray()}}fromJSON(e){return this.min.fromArray(e.min),this.max.fromArray(e.max),this}},na=[new N,new N,new N,new N,new N,new N,new N,new N],vi=new N,Ko=new _n,Or=new N,Br=new N,zr=new N,Ra=new N,Ca=new N,Ka=new N,Os=new N,Jo=new N,Yo=new N,Ja=new N,e1=[1,0,0,0,1,0,0,0,1];function _d(i,e,t,n,a){for(let r=0,s=i.length-3;r<=s;r+=3){Ja.fromArray(i,r);let o=a.x*Math.abs(Ja.x)+a.y*Math.abs(Ja.y)+a.z*Math.abs(Ja.z),c=e.dot(Ja),l=t.dot(Ja),d=n.dot(Ja);if(Math.max(-Math.max(c,l,d),Math.min(c,l,d))>o)return!1}return!0}var an=new N,Zo=new Be,t1=0,ut=class extends Fi{constructor(e,t,n=!1){if(super(),Array.isArray(e))throw new TypeError("THREE.BufferAttribute: array should be a Typed Array.");this.isBufferAttribute=!0,Object.defineProperty(this,"id",{value:t1++}),this.name="",this.array=e,this.itemSize=t,this.count=e!==void 0?e.length/t:0,this.normalized=n,this.usage=uh,this.updateRanges=[],this.gpuType=Wn,this.version=0,this._normalizationScale=e!==void 0?Pl(e):void 0}onUploadCallback(){}set needsUpdate(e){e===!0&&this.version++}setUsage(e){return this.usage=e,this}addUpdateRange(e,t){this.updateRanges.push({start:e,count:t})}clearUpdateRanges(){this.updateRanges.length=0}copy(e){return this.name=e.name,this.array=new e.array.constructor(e.array),this.itemSize=e.itemSize,this.count=e.count,this.normalized=e.normalized,this.usage=e.usage,this.gpuType=e.gpuType,this._normalizationScale=e._normalizationScale,this}copyAt(e,t,n){e*=this.itemSize,n*=t.itemSize;for(let a=0,r=this.itemSize;a<r;a++)this.array[e+a]=t.array[n+a];return this}copyArray(e){return this.array.set(e),this}applyMatrix3(e){if(this.itemSize===2)for(let t=0,n=this.count;t<n;t++)Zo.fromBufferAttribute(this,t),Zo.applyMatrix3(e),this.setXY(t,Zo.x,Zo.y);else if(this.itemSize===3)for(let t=0,n=this.count;t<n;t++)an.fromBufferAttribute(this,t),an.applyMatrix3(e),this.setXYZ(t,an.x,an.y,an.z);return this}applyMatrix4(e){for(let t=0,n=this.count;t<n;t++)an.fromBufferAttribute(this,t),an.applyMatrix4(e),this.setXYZ(t,an.x,an.y,an.z);return this}applyNormalMatrix(e){for(let t=0,n=this.count;t<n;t++)an.fromBufferAttribute(this,t),an.applyNormalMatrix(e),this.setXYZ(t,an.x,an.y,an.z);return this}transformDirection(e){for(let t=0,n=this.count;t<n;t++)an.fromBufferAttribute(this,t),an.transformDirection(e),this.setXYZ(t,an.x,an.y,an.z);return this}set(e,t=0){return this.array.set(e,t),this}getComponent(e,t){let n=this.array[e*this.itemSize+t];return this.normalized&&(n=this._denormalize(n)),n}setComponent(e,t,n){return this.normalized&&(n=this._normalize(n)),this.array[e*this.itemSize+t]=n,this}getX(e){let t=this.array[e*this.itemSize];return this.normalized&&(t=this._denormalize(t)),t}setX(e,t){return this.normalized&&(t=this._normalize(t)),this.array[e*this.itemSize]=t,this}getY(e){let t=this.array[e*this.itemSize+1];return this.normalized&&(t=this._denormalize(t)),t}setY(e,t){return this.normalized&&(t=this._normalize(t)),this.array[e*this.itemSize+1]=t,this}getZ(e){let t=this.array[e*this.itemSize+2];return this.normalized&&(t=this._denormalize(t)),t}setZ(e,t){return this.normalized&&(t=this._normalize(t)),this.array[e*this.itemSize+2]=t,this}getW(e){let t=this.array[e*this.itemSize+3];return this.normalized&&(t=this._denormalize(t)),t}setW(e,t){return this.normalized&&(t=this._normalize(t)),this.array[e*this.itemSize+3]=t,this}setXY(e,t,n){return e*=this.itemSize,this.normalized&&(t=this._normalize(t),n=this._normalize(n)),this.array[e+0]=t,this.array[e+1]=n,this}setXYZ(e,t,n,a){return e*=this.itemSize,this.normalized&&(t=this._normalize(t),n=this._normalize(n),a=this._normalize(a)),this.array[e+0]=t,this.array[e+1]=n,this.array[e+2]=a,this}setXYZW(e,t,n,a,r){return e*=this.itemSize,this.normalized&&(t=this._normalize(t),n=this._normalize(n),a=this._normalize(a),r=this._normalize(r)),this.array[e+0]=t,this.array[e+1]=n,this.array[e+2]=a,this.array[e+3]=r,this}onUpload(e){return this.onUploadCallback=e,this}clone(){return new this.constructor(this.array,this.itemSize).copy(this)}toJSON(){let e={itemSize:this.itemSize,type:this.array.constructor.name,array:Array.from(this.array),normalized:this.normalized};return e.name=this.name,e.usage=this.usage,e.gpuType=this.gpuType,e}dispose(){this.dispatchEvent({type:"dispose"})}_denormalize(e){let t=this._normalizationScale;return t!==void 0?Math.max(e/t,-1):bh(e,this.array)}_normalize(e){let t=this._normalizationScale;return t!==void 0?Math.round(e*t):gh(e,this.array)}};var es=class extends ut{constructor(e,t,n){super(new Uint16Array(e),t,n)}};var ts=class extends ut{constructor(e,t,n){super(new Uint32Array(e),t,n)}};var en=class extends ut{constructor(e,t,n){super(new Float32Array(e),t,n)}},n1=new _n,Bs=new N,Md=new N,gn=class{constructor(e=new N,t=-1){this.isSphere=!0,this.center=e,this.radius=t}set(e,t){return this.center.copy(e),this.radius=t,this}setFromPoints(e,t){let n=this.center;t!==void 0?n.copy(t):n1.setFromPoints(e).getCenter(n);let a=0;for(let r=0,s=e.length;r<s;r++)a=Math.max(a,n.distanceToSquared(e[r]));return this.radius=Math.sqrt(a),this}copy(e){return this.center.copy(e.center),this.radius=e.radius,this}isEmpty(){return this.radius<0}makeEmpty(){return this.center.set(0,0,0),this.radius=-1,this}containsPoint(e){return this.radius>=0&&e.distanceToSquared(this.center)<=this.radius*this.radius}distanceToPoint(e){return e.distanceTo(this.center)-this.radius}intersectsSphere(e){if(this.isEmpty()||e.isEmpty())return!1;let t=this.radius+e.radius;return e.center.distanceToSquared(this.center)<=t*t}intersectsBox(e){return e.intersectsSphere(this)}intersectsPlane(e){return Math.abs(e.distanceToPoint(this.center))<=this.radius}clampPoint(e,t){let n=this.center.distanceToSquared(e);return t.copy(e),n>this.radius*this.radius&&(t.sub(this.center).normalize(),t.multiplyScalar(this.radius).add(this.center)),t}getBoundingBox(e){return this.isEmpty()?(e.makeEmpty(),e):(e.set(this.center,this.center),e.expandByScalar(this.radius),e)}applyMatrix4(e){return this.center.applyMatrix4(e),this.radius=this.radius*e.getMaxScaleOnAxis(),this}translate(e){return this.center.add(e),this}expandByPoint(e){if(this.isEmpty())return this.center.copy(e),this.radius=0,this;Bs.subVectors(e,this.center);let t=Bs.lengthSq();if(t>this.radius*this.radius){let n=Math.sqrt(t),a=(n-this.radius)*.5;this.center.addScaledVector(Bs,a/n),this.radius+=a}return this}union(e){return e.isEmpty()?this:this.isEmpty()?(this.copy(e),this):(this.center.equals(e.center)===!0?this.radius=Math.max(this.radius,e.radius):(Md.subVectors(e.center,this.center).setLength(e.radius),this.expandByPoint(Bs.copy(e.center).add(Md)),this.expandByPoint(Bs.copy(e.center).sub(Md))),this)}equals(e){return e.center.equals(this.center)&&e.radius===this.radius}clone(){return new this.constructor().copy(this)}toJSON(){return{radius:this.radius,center:this.center.toArray()}}fromJSON(e){return this.radius=e.radius,this.center.fromArray(e.center),this}},i1=0,ni=new Ue,wd=new Zt,Hr=new N,Qn=new _n,zs=new _n,ki=new N,Qo=new N,$o=new N,St=class i extends Fi{constructor(){super(),this.isBufferGeometry=!0,Object.defineProperty(this,"id",{value:i1++}),this.uuid=Vi(),this.name="",this.type="BufferGeometry",this.index=null,this.indirect=null,this.indirectOffset=0,this.attributes={},this.morphAttributes={},this.morphTargetsRelative=!1,this.groups=[],this.boundingBox=null,this.boundingSphere=null,this.drawRange={start:0,count:1/0},this.userData={},this._transformed=!1}getIndex(){return this.index}setIndex(e){return Array.isArray(e)?this.index=new(Tg(e)?ts:es)(e,1):this.index=e,this}setIndirect(e,t=0){return this.indirect=e,this.indirectOffset=t,this}getIndirect(){return this.indirect}getAttribute(e){return this.attributes[e]}setAttribute(e,t){return this.attributes[e]=t,this}deleteAttribute(e){return delete this.attributes[e],this}hasAttribute(e){return this.attributes[e]!==void 0}addGroup(e,t,n=0){this.groups.push({start:e,count:t,materialIndex:n})}clearGroups(){this.groups=[]}setDrawRange(e,t){this.drawRange.start=e,this.drawRange.count=t}applyMatrix4(e){let t=this.attributes.position;t!==void 0&&(t.applyMatrix4(e),t.needsUpdate=!0);let n=this.attributes.normal;if(n!==void 0){let r=new Xe().getNormalMatrix(e);n.applyNormalMatrix(r),n.needsUpdate=!0}let a=this.attributes.tangent;return a!==void 0&&(a.transformDirection(e),a.needsUpdate=!0),this.boundingBox!==null&&this.computeBoundingBox(),this.boundingSphere!==null&&this.computeBoundingSphere(),this._transformed=!0,this}applyQuaternion(e){return ni.makeRotationFromQuaternion(e),this.applyMatrix4(ni),this}rotateX(e){return ni.makeRotationX(e),this.applyMatrix4(ni),this}rotateY(e){return ni.makeRotationY(e),this.applyMatrix4(ni),this}rotateZ(e){return ni.makeRotationZ(e),this.applyMatrix4(ni),this}translate(e,t,n){return ni.makeTranslation(e,t,n),this.applyMatrix4(ni),this}scale(e,t,n){return ni.makeScale(e,t,n),this.applyMatrix4(ni),this}lookAt(e){return wd.lookAt(e),wd.updateMatrix(),this.applyMatrix4(wd.matrix),this}center(){return this.computeBoundingBox(),this.boundingBox.getCenter(Hr).negate(),this.translate(Hr.x,Hr.y,Hr.z),this}setFromPoints(e){let t=this.getAttribute("position");if(t===void 0){let n=[];for(let a=0,r=e.length;a<r;a++){let s=e[a];n.push(s.x,s.y,s.z||0)}this.setAttribute("position",new en(n,3))}else{let n=Math.min(e.length,t.count);for(let a=0;a<n;a++){let r=e[a];t.setXYZ(a,r.x,r.y,r.z||0)}e.length>t.count&&Oe("BufferGeometry: Buffer size too small for points data. Use .dispose() and create a new geometry."),t.needsUpdate=!0}return this}computeBoundingBox(){this.boundingBox===null&&(this.boundingBox=new _n);let e=this.attributes.position,t=this.morphAttributes.position;if(e&&e.isGLBufferAttribute){Je("BufferGeometry.computeBoundingBox(): GLBufferAttribute requires a manual bounding box.",this),this.boundingBox.set(new N(-1/0,-1/0,-1/0),new N(1/0,1/0,1/0));return}if(e!==void 0){if(this.boundingBox.setFromBufferAttribute(e),t)for(let n=0,a=t.length;n<a;n++){let r=t[n];Qn.setFromBufferAttribute(r),this.morphTargetsRelative?(Qo.addVectors(this.boundingBox.min,Qn.min),$o.addVectors(this.boundingBox.max,Qn.max),this.boundingBox.expandByPoint(Qo),this.boundingBox.expandByPoint($o)):(this.boundingBox.expandByPoint(Qn.min),this.boundingBox.expandByPoint(Qn.max))}}else this.boundingBox.makeEmpty();(isNaN(this.boundingBox.min.x)||isNaN(this.boundingBox.min.y)||isNaN(this.boundingBox.min.z))&&Je('BufferGeometry.computeBoundingBox(): Computed min/max have NaN values. The "position" attribute is likely to have NaN values.',this)}computeBoundingSphere(){this.boundingSphere===null&&(this.boundingSphere=new gn);let e=this.attributes.position,t=this.morphAttributes.position;if(e&&e.isGLBufferAttribute){Je("BufferGeometry.computeBoundingSphere(): GLBufferAttribute requires a manual bounding sphere.",this),this.boundingSphere.set(new N,1/0);return}if(e){let n=this.boundingSphere.center;if(Qn.setFromBufferAttribute(e),t)for(let r=0,s=t.length;r<s;r++){let o=t[r];zs.setFromBufferAttribute(o),this.morphTargetsRelative?(Qo.addVectors(Qn.min,zs.min),$o.addVectors(Qn.max,zs.max),Qn.expandByPoint(Qo),Qn.expandByPoint($o)):(Qn.expandByPoint(zs.min),Qn.expandByPoint(zs.max))}Qn.getCenter(n);let a=0;for(let r=0,s=e.count;r<s;r++)ki.fromBufferAttribute(e,r),a=Math.max(a,n.distanceToSquared(ki));if(t)for(let r=0,s=t.length;r<s;r++){let o=t[r],c=this.morphTargetsRelative;for(let l=0,d=o.count;l<d;l++)ki.fromBufferAttribute(o,l),c&&(Hr.fromBufferAttribute(e,l),ki.add(Hr)),a=Math.max(a,n.distanceToSquared(ki))}this.boundingSphere.radius=Math.sqrt(a),isNaN(this.boundingSphere.radius)&&Je('BufferGeometry.computeBoundingSphere(): Computed radius is NaN. The "position" attribute is likely to have NaN values.',this)}}computeTangents(){let e=this.index,t=this.attributes;if(e===null||t.position===void 0||t.normal===void 0||t.uv===void 0){Je("BufferGeometry: .computeTangents() failed. Missing required attributes (index, position, normal or uv)");return}let n=t.position,a=t.normal,r=t.uv,s=this.getAttribute("tangent");(s===void 0||s.count!==n.count)&&(s=new ut(new Float32Array(4*n.count),4),this.setAttribute("tangent",s));let o=[],c=[],l=new Uint8Array(n.count);for(let A=0;A<n.count;A++)o[A]=new N,c[A]=new N;let d=new N,f=new N,h=new N,p=new Be,b=new Be,g=new Be,u=new N,m=new N;function v(A,T,I){l[A]=l[T]=l[I]=1,d.fromBufferAttribute(n,A),f.fromBufferAttribute(n,T),h.fromBufferAttribute(n,I),p.fromBufferAttribute(r,A),b.fromBufferAttribute(r,T),g.fromBufferAttribute(r,I),f.sub(d),h.sub(d),b.sub(p),g.sub(p);let k=1/(b.x*g.y-g.x*b.y);isFinite(k)&&(u.copy(f).multiplyScalar(g.y).addScaledVector(h,-b.y).multiplyScalar(k),m.copy(h).multiplyScalar(b.x).addScaledVector(f,-g.x).multiplyScalar(k),o[A].add(u),o[T].add(u),o[I].add(u),c[A].add(m),c[T].add(m),c[I].add(m))}let M=this.groups;M.length===0&&(M=[{start:0,count:e.count}]);for(let A=0,T=M.length;A<T;++A){let I=M[A],k=I.start,E=I.count;for(let L=k,F=Math.min(e.count,k+E);L<F;L+=3)v(e.getX(L+0),e.getX(L+1),e.getX(L+2))}let _=new N,S=new N,w=new N,x=new N;function y(A){w.fromBufferAttribute(a,A),x.copy(w);let T=o[A];_.copy(T),_.sub(w.multiplyScalar(w.dot(T))).normalize(),_.lengthSq()===0&&(Math.abs(x.x)<.9?_.set(1,0,0):_.set(0,1,0),_.crossVectors(x,_).normalize()),S.crossVectors(x,T);let k=S.dot(c[A])<0?-1:1;s.setXYZW(A,_.x,_.y,_.z,k)}for(let A=0,T=n.count;A<T;++A)l[A]&&y(A);this._transformed=!0}computeVertexNormals(){let e=this.index,t=this.getAttribute("position");if(t!==void 0){let n=this.getAttribute("normal");if(n===void 0||n.count!==t.count)n=new ut(new Float32Array(t.count*3),3),this.setAttribute("normal",n);else for(let h=0,p=n.count;h<p;h++)n.setXYZ(h,0,0,0);let a=new N,r=new N,s=new N,o=new N,c=new N,l=new N,d=new N,f=new N;if(e)for(let h=0,p=e.count;h<p;h+=3){let b=e.getX(h+0),g=e.getX(h+1),u=e.getX(h+2);a.fromBufferAttribute(t,b),r.fromBufferAttribute(t,g),s.fromBufferAttribute(t,u),d.subVectors(s,r),f.subVectors(a,r),d.cross(f),o.fromBufferAttribute(n,b),c.fromBufferAttribute(n,g),l.fromBufferAttribute(n,u),o.add(d),c.add(d),l.add(d),n.setXYZ(b,o.x,o.y,o.z),n.setXYZ(g,c.x,c.y,c.z),n.setXYZ(u,l.x,l.y,l.z)}else for(let h=0,p=t.count;h<p;h+=3)a.fromBufferAttribute(t,h+0),r.fromBufferAttribute(t,h+1),s.fromBufferAttribute(t,h+2),d.subVectors(s,r),f.subVectors(a,r),d.cross(f),n.setXYZ(h+0,d.x,d.y,d.z),n.setXYZ(h+1,d.x,d.y,d.z),n.setXYZ(h+2,d.x,d.y,d.z);this.normalizeNormals(),n.needsUpdate=!0}}normalizeNormals(){let e=this.attributes.normal;for(let t=0,n=e.count;t<n;t++)ki.fromBufferAttribute(e,t),ki.normalize(),e.setXYZ(t,ki.x,ki.y,ki.z)}toNonIndexed(){function e(o,c){let l=o.array,d=o.itemSize,f=o.normalized,h=new l.constructor(c.length*d),p=0,b=0;for(let g=0,u=c.length;g<u;g++){o.isInterleavedBufferAttribute?p=c[g]*o.data.stride+o.offset:p=c[g]*d;for(let m=0;m<d;m++)h[b++]=l[p++]}return new ut(h,d,f)}if(this.index===null)return Oe("BufferGeometry.toNonIndexed(): BufferGeometry is already non-indexed."),this;let t=new i,n=this.index.array,a=this.attributes;for(let o in a){let c=a[o],l=e(c,n);t.setAttribute(o,l)}let r=this.morphAttributes;for(let o in r){let c=[],l=r[o];for(let d=0,f=l.length;d<f;d++){let h=l[d],p=e(h,n);c.push(p)}t.morphAttributes[o]=c}t.morphTargetsRelative=this.morphTargetsRelative;let s=this.groups;for(let o=0,c=s.length;o<c;o++){let l=s[o];t.addGroup(l.start,l.count,l.materialIndex)}return t}toJSON(){let e={metadata:{version:4.7,type:"BufferGeometry",generator:"BufferGeometry.toJSON"}};if(e.uuid=this.uuid,e.type=this.parameters!==void 0&&this._transformed===!0?"BufferGeometry":this.type,e.name=this.name,Object.keys(this.userData).length>0&&(e.userData=this.userData),this.parameters!==void 0&&this._transformed!==!0){let c=this.parameters;for(let l in c)c[l]!==void 0&&(e[l]=c[l]);return e}e.data={attributes:{}};let t=this.index;t!==null&&(e.data.index={type:t.array.constructor.name,array:Array.prototype.slice.call(t.array)});let n=this.attributes;for(let c in n){let l=n[c];e.data.attributes[c]=l.toJSON(e.data)}let a={},r=!1;for(let c in this.morphAttributes){let l=this.morphAttributes[c],d=[];for(let f=0,h=l.length;f<h;f++){let p=l[f];d.push(p.toJSON(e.data))}d.length>0&&(a[c]=d,r=!0)}r&&(e.data.morphAttributes=a,e.data.morphTargetsRelative=this.morphTargetsRelative);let s=this.groups;s.length>0&&(e.data.groups=JSON.parse(JSON.stringify(s)));let o=this.boundingSphere;return o!==null&&(e.data.boundingSphere=o.toJSON()),e}clone(){return new this.constructor().copy(this)}copy(e){this.index=null,this.attributes={},this.morphAttributes={},this.groups=[],this.boundingBox=null,this.boundingSphere=null;let t={};this.name=e.name;let n=e.index;n!==null&&this.setIndex(n.clone());let a=e.attributes;for(let l in a){let d=a[l];this.setAttribute(l,d.clone(t))}let r=e.morphAttributes;for(let l in r){let d=[],f=r[l];for(let h=0,p=f.length;h<p;h++)d.push(f[h].clone(t));this.morphAttributes[l]=d}this.morphTargetsRelative=e.morphTargetsRelative;let s=e.groups;for(let l=0,d=s.length;l<d;l++){let f=s[l];this.addGroup(f.start,f.count,f.materialIndex)}let o=e.boundingBox;o!==null&&(this.boundingBox=o.clone());let c=e.boundingSphere;return c!==null&&(this.boundingSphere=c.clone()),this.drawRange.start=e.drawRange.start,this.drawRange.count=e.drawRange.count,this.userData=e.userData,this._transformed=e._transformed,this}dispose(){this.dispatchEvent({type:"dispose"})}},Hn=class{constructor(e,t){this.isInterleavedBuffer=!0,this.array=e,this.stride=t,this.count=e!==void 0?e.length/t:0,this.usage=uh,this.updateRanges=[],this.version=0,this.uuid=Vi()}onUploadCallback(){}set needsUpdate(e){e===!0&&this.version++}setUsage(e){return this.usage=e,this}addUpdateRange(e,t){this.updateRanges.push({start:e,count:t})}clearUpdateRanges(){this.updateRanges.length=0}copy(e){return this.array=new e.array.constructor(e.array),this.count=e.count,this.stride=e.stride,this.usage=e.usage,this}copyAt(e,t,n){e*=this.stride,n*=t.stride;for(let a=0,r=this.stride;a<r;a++)this.array[e+a]=t.array[n+a];return this}set(e,t=0){return this.array.set(e,t),this}clone(e){e.arrayBuffers===void 0&&(e.arrayBuffers={});let t=su(this.array);e.arrayBuffers[t]===void 0&&(e.arrayBuffers[t]=this.array.slice(0).buffer);let n=new this.array.constructor(e.arrayBuffers[t]),a=new this.constructor(n,this.stride);return a.setUsage(this.usage),a}onUpload(e){return this.onUploadCallback=e,this}toJSON(e){e.arrayBuffers===void 0&&(e.arrayBuffers={});let t=su(this.array);e.arrayBuffers[t]===void 0&&(e.arrayBuffers[t]=Array.from(new Uint32Array(this.array.slice(0).buffer)));let n={uuid:this.uuid,buffer:t,type:this.array.constructor.name,stride:this.stride};return n.usage=this.usage,n}};function su(i){return i.buffer._uuid===void 0&&(i.buffer._uuid=Vi()),i.byteOffset===0&&i.byteLength===i.buffer.byteLength?i.buffer._uuid:i.buffer._uuid+":"+i.byteOffset+":"+i.byteLength}var On=new N,Qt=class i{constructor(e,t,n,a=!1){this.isInterleavedBufferAttribute=!0,this.name="",this.data=e,this.itemSize=t,this.offset=n,this.normalized=a,this._normalizationScale=e!==void 0?Pl(e.array):void 0}get count(){return this.data.count}get array(){return this.data.array}set needsUpdate(e){this.data.needsUpdate=e}applyMatrix4(e){for(let t=0,n=this.data.count;t<n;t++)On.fromBufferAttribute(this,t),On.applyMatrix4(e),this.setXYZ(t,On.x,On.y,On.z);return this}applyNormalMatrix(e){for(let t=0,n=this.count;t<n;t++)On.fromBufferAttribute(this,t),On.applyNormalMatrix(e),this.setXYZ(t,On.x,On.y,On.z);return this}transformDirection(e){for(let t=0,n=this.count;t<n;t++)On.fromBufferAttribute(this,t),On.transformDirection(e),this.setXYZ(t,On.x,On.y,On.z);return this}getComponent(e,t){let n=this.array[e*this.data.stride+this.offset+t];return this.normalized&&(n=this._denormalize(n)),n}setComponent(e,t,n){return this.normalized&&(n=this._normalize(n)),this.data.array[e*this.data.stride+this.offset+t]=n,this}setX(e,t){return this.normalized&&(t=this._normalize(t)),this.data.array[e*this.data.stride+this.offset]=t,this}setY(e,t){return this.normalized&&(t=this._normalize(t)),this.data.array[e*this.data.stride+this.offset+1]=t,this}setZ(e,t){return this.normalized&&(t=this._normalize(t)),this.data.array[e*this.data.stride+this.offset+2]=t,this}setW(e,t){return this.normalized&&(t=this._normalize(t)),this.data.array[e*this.data.stride+this.offset+3]=t,this}getX(e){let t=this.data.array[e*this.data.stride+this.offset];return this.normalized&&(t=this._denormalize(t)),t}getY(e){let t=this.data.array[e*this.data.stride+this.offset+1];return this.normalized&&(t=this._denormalize(t)),t}getZ(e){let t=this.data.array[e*this.data.stride+this.offset+2];return this.normalized&&(t=this._denormalize(t)),t}getW(e){let t=this.data.array[e*this.data.stride+this.offset+3];return this.normalized&&(t=this._denormalize(t)),t}setXY(e,t,n){return e=e*this.data.stride+this.offset,this.normalized&&(t=this._normalize(t),n=this._normalize(n)),this.data.array[e+0]=t,this.data.array[e+1]=n,this}setXYZ(e,t,n,a){return e=e*this.data.stride+this.offset,this.normalized&&(t=this._normalize(t),n=this._normalize(n),a=this._normalize(a)),this.data.array[e+0]=t,this.data.array[e+1]=n,this.data.array[e+2]=a,this}setXYZW(e,t,n,a,r){return e=e*this.data.stride+this.offset,this.normalized&&(t=this._normalize(t),n=this._normalize(n),a=this._normalize(a),r=this._normalize(r)),this.data.array[e+0]=t,this.data.array[e+1]=n,this.data.array[e+2]=a,this.data.array[e+3]=r,this}clone(e){if(e===void 0){Ys("InterleavedBufferAttribute.clone(): Cloning an interleaved buffer attribute will de-interleave buffer data.");let t=[];for(let n=0;n<this.count;n++){let a=n*this.data.stride+this.offset;for(let r=0;r<this.itemSize;r++)t.push(this.data.array[a+r])}return new ut(new this.array.constructor(t),this.itemSize,this.normalized)}else return e.interleavedBuffers===void 0&&(e.interleavedBuffers={}),e.interleavedBuffers[this.data.uuid]===void 0&&(e.interleavedBuffers[this.data.uuid]=this.data.clone(e)),new i(e.interleavedBuffers[this.data.uuid],this.itemSize,this.offset,this.normalized)}toJSON(e){if(e===void 0){Ys("InterleavedBufferAttribute.toJSON(): Serializing an interleaved buffer attribute will de-interleave buffer data.");let t=[];for(let n=0;n<this.count;n++){let a=n*this.data.stride+this.offset;for(let r=0;r<this.itemSize;r++)t.push(this.data.array[a+r])}return{itemSize:this.itemSize,type:this.array.constructor.name,array:t,normalized:this.normalized}}else return e.interleavedBuffers===void 0&&(e.interleavedBuffers={}),e.interleavedBuffers[this.data.uuid]===void 0&&(e.interleavedBuffers[this.data.uuid]=this.data.toJSON(e)),{isInterleavedBufferAttribute:!0,itemSize:this.itemSize,data:this.data.uuid,offset:this.offset,normalized:this.normalized}}_denormalize(e){let t=this._normalizationScale;return t!==void 0?Math.max(e/t,-1):bh(e,this.data.array)}_normalize(e){let t=this._normalizationScale;return t!==void 0?Math.round(e*t):gh(e,this.data.array)}},Sd=new N,a1=new N,r1=new Xe,yi=class{constructor(e=new N(1,0,0),t=0){this.isPlane=!0,this.normal=e,this.constant=t}set(e,t){return this.normal.copy(e),this.constant=t,this}setComponents(e,t,n,a){return this.normal.set(e,t,n),this.constant=a,this}setFromNormalAndCoplanarPoint(e,t){return this.normal.copy(e),this.constant=-t.dot(this.normal),this}setFromCoplanarPoints(e,t,n){let a=Sd.subVectors(n,t).cross(a1.subVectors(e,t)).normalize();return this.setFromNormalAndCoplanarPoint(a,e),this}copy(e){return this.normal.copy(e.normal),this.constant=e.constant,this}normalize(){let e=1/this.normal.length();return this.normal.multiplyScalar(e),this.constant*=e,this}negate(){return this.constant*=-1,this.normal.negate(),this}distanceToPoint(e){return this.normal.dot(e)+this.constant}distanceToSphere(e){return this.distanceToPoint(e.center)-e.radius}projectPoint(e,t){return t.copy(e).addScaledVector(this.normal,-this.distanceToPoint(e))}intersectLine(e,t,n=!0){let a=e.delta(Sd),r=this.normal.dot(a);if(r===0)return this.distanceToPoint(e.start)===0?t.copy(e.start):null;let s=-(e.start.dot(this.normal)+this.constant)/r;return n===!0&&(s<0||s>1)?null:t.copy(e.start).addScaledVector(a,s)}intersectsLine(e){let t=this.distanceToPoint(e.start),n=this.distanceToPoint(e.end);return t<0&&n>0||n<0&&t>0}intersectsBox(e){return e.intersectsPlane(this)}intersectsSphere(e){return e.intersectsPlane(this)}coplanarPoint(e){return e.copy(this.normal).multiplyScalar(-this.constant)}applyMatrix4(e,t){let n=t||r1.getNormalMatrix(e),a=this.coplanarPoint(Sd).applyMatrix4(e),r=this.normal.applyMatrix3(n).normalize();return this.constant=-a.dot(r),this}translate(e){return this.constant-=e.dot(this.normal),this}equals(e){return e.normal.equals(this.normal)&&e.constant===this.constant}clone(){return new this.constructor().copy(this)}toJSON(){return{normal:this.normal.toArray(),constant:this.constant}}fromJSON(e){return this.normal.fromArray(e.normal),this.constant=e.constant,this}},s1=0,qn=class extends Fi{constructor(){super(),this.isMaterial=!0,Object.defineProperty(this,"id",{value:s1++}),this.uuid=Vi(),this.name="",this.type="Material",this.blending=ds,this.side=Bi,this.vertexColors=!1,this.opacity=1,this.transparent=!1,this.alphaHash=!1,this.blendSrc=Xd,this.blendDst=Kd,this.blendEquation=ba,this.blendSrcAlpha=null,this.blendDstAlpha=null,this.blendEquationAlpha=null,this.blendColor=new Pe(0,0,0),this.blendAlpha=0,this.depthFunc=Xr,this.depthTest=!0,this.depthWrite=!0,this.stencilWriteMask=255,this.stencilFunc=op,this.stencilRef=0,this.stencilFuncMask=255,this.stencilFail=wc,this.stencilZFail=wc,this.stencilZPass=wc,this.stencilWrite=!1,this.clippingPlanes=null,this.clipIntersection=!1,this.clipShadows=!1,this.shadowSide=null,this.colorWrite=!0,this.precision=null,this.polygonOffset=!1,this.polygonOffsetFactor=0,this.polygonOffsetUnits=0,this.dithering=!1,this.alphaToCoverage=!1,this.premultipliedAlpha=!1,this.forceSinglePass=!1,this.allowOverride=!0,this.visible=!0,this.toneMapped=!0,this.userData={},this.version=0,this._alphaTest=0}get alphaTest(){return this._alphaTest}set alphaTest(e){this._alphaTest>0!=e>0&&this.version++,this._alphaTest=e}onBeforeRender(){}onBeforeCompile(){}customProgramCacheKey(){return this.onBeforeCompile.toString()}setValues(e){if(e!==void 0)for(let t in e){let n=e[t];if(n===void 0){Oe(`Material: parameter '${t}' has value of undefined.`);continue}let a=this[t];if(a===void 0){Oe(`Material: '${t}' is not a property of THREE.${this.type}.`);continue}a&&a.isColor?a.set(n):a&&a.isVector2&&n&&n.isVector2||a&&a.isEuler&&n&&n.isEuler||a&&a.isVector3&&n&&n.isVector3?a.copy(n):this[t]=n}}toJSON(e){let t=e===void 0||typeof e=="string";t&&(e={textures:{},images:{}});let n={metadata:{version:4.7,type:"Material",generator:"Material.toJSON"}};n.uuid=this.uuid,n.type=this.type,n.blending=this.blending,n.side=this.side,n.shadowSide=this.shadowSide,n.vertexColors=this.vertexColors,n.opacity=this.opacity,n.transparent=this.transparent,n.blendSrc=this.blendSrc,n.blendDst=this.blendDst,n.blendEquation=this.blendEquation,n.blendSrcAlpha=this.blendSrcAlpha,n.blendDstAlpha=this.blendDstAlpha,n.blendEquationAlpha=this.blendEquationAlpha,n.blendColor=this.blendColor.getHex(),n.blendAlpha=this.blendAlpha,n.depthFunc=this.depthFunc,n.depthTest=this.depthTest,n.depthWrite=this.depthWrite,n.colorWrite=this.colorWrite,n.clipIntersection=this.clipIntersection,n.clipShadows=this.clipShadows,n.stencilWriteMask=this.stencilWriteMask,n.stencilFunc=this.stencilFunc,n.stencilRef=this.stencilRef,n.stencilFuncMask=this.stencilFuncMask,n.stencilFail=this.stencilFail,n.stencilZFail=this.stencilZFail,n.stencilZPass=this.stencilZPass,n.stencilWrite=this.stencilWrite,n.polygonOffset=this.polygonOffset,n.polygonOffsetFactor=this.polygonOffsetFactor,n.polygonOffsetUnits=this.polygonOffsetUnits,n.dithering=this.dithering,n.alphaTest=this.alphaTest,n.alphaHash=this.alphaHash,n.alphaToCoverage=this.alphaToCoverage,n.premultipliedAlpha=this.premultipliedAlpha,n.forceSinglePass=this.forceSinglePass,n.allowOverride=this.allowOverride,n.visible=this.visible,n.toneMapped=this.toneMapped,n.name=this.name,this.color&&this.color.isColor&&(n.color=this.color.getHex()),this.roughness!==void 0&&(n.roughness=this.roughness),this.metalness!==void 0&&(n.metalness=this.metalness),this.sheen!==void 0&&(n.sheen=this.sheen),this.sheenColor&&this.sheenColor.isColor&&(n.sheenColor=this.sheenColor.getHex()),this.sheenRoughness!==void 0&&(n.sheenRoughness=this.sheenRoughness),this.emissive&&this.emissive.isColor&&(n.emissive=this.emissive.getHex()),this.emissiveIntensity!==void 0&&(n.emissiveIntensity=this.emissiveIntensity),this.specular&&this.specular.isColor&&(n.specular=this.specular.getHex()),this.specularIntensity!==void 0&&(n.specularIntensity=this.specularIntensity),this.specularColor&&this.specularColor.isColor&&(n.specularColor=this.specularColor.getHex()),this.shininess!==void 0&&(n.shininess=this.shininess),this.clearcoat!==void 0&&(n.clearcoat=this.clearcoat),this.clearcoatRoughness!==void 0&&(n.clearcoatRoughness=this.clearcoatRoughness),this.diffuseRoughness!==void 0&&(n.diffuseRoughness=this.diffuseRoughness),this.diffuseRoughnessMap&&this.diffuseRoughnessMap.isTexture&&(n.diffuseRoughnessMap=this.diffuseRoughnessMap.toJSON(e).uuid),this.clearcoatMap&&this.clearcoatMap.isTexture&&(n.clearcoatMap=this.clearcoatMap.toJSON(e).uuid),this.clearcoatRoughnessMap&&this.clearcoatRoughnessMap.isTexture&&(n.clearcoatRoughnessMap=this.clearcoatRoughnessMap.toJSON(e).uuid),this.clearcoatNormalMap&&this.clearcoatNormalMap.isTexture&&(n.clearcoatNormalMap=this.clearcoatNormalMap.toJSON(e).uuid,n.clearcoatNormalScale=this.clearcoatNormalScale.toArray()),this.sheenColorMap&&this.sheenColorMap.isTexture&&(n.sheenColorMap=this.sheenColorMap.toJSON(e).uuid),this.sheenRoughnessMap&&this.sheenRoughnessMap.isTexture&&(n.sheenRoughnessMap=this.sheenRoughnessMap.toJSON(e).uuid),this.dispersion!==void 0&&(n.dispersion=this.dispersion),this.retroreflectivity!==void 0&&(n.retroreflectivity=this.retroreflectivity),this.iridescence!==void 0&&(n.iridescence=this.iridescence),this.iridescenceIOR!==void 0&&(n.iridescenceIOR=this.iridescenceIOR),this.iridescenceThicknessMinimum!==void 0&&(n.iridescenceThicknessMinimum=this.iridescenceThicknessMinimum),this.iridescenceThicknessMaximum!==void 0&&(n.iridescenceThicknessMaximum=this.iridescenceThicknessMaximum),this.iridescenceMap&&this.iridescenceMap.isTexture&&(n.iridescenceMap=this.iridescenceMap.toJSON(e).uuid),this.iridescenceThicknessMap&&this.iridescenceThicknessMap.isTexture&&(n.iridescenceThicknessMap=this.iridescenceThicknessMap.toJSON(e).uuid),this.anisotropy!==void 0&&(n.anisotropy=this.anisotropy),this.anisotropyRotation!==void 0&&(n.anisotropyRotation=this.anisotropyRotation),this.anisotropyMap&&this.anisotropyMap.isTexture&&(n.anisotropyMap=this.anisotropyMap.toJSON(e).uuid),this.map&&this.map.isTexture&&(n.map=this.map.toJSON(e).uuid),this.matcap&&this.matcap.isTexture&&(n.matcap=this.matcap.toJSON(e).uuid),this.alphaMap&&this.alphaMap.isTexture&&(n.alphaMap=this.alphaMap.toJSON(e).uuid),this.lightMap&&this.lightMap.isTexture&&(n.lightMap=this.lightMap.toJSON(e).uuid,n.lightMapIntensity=this.lightMapIntensity),this.aoMap&&this.aoMap.isTexture&&(n.aoMap=this.aoMap.toJSON(e).uuid,n.aoMapIntensity=this.aoMapIntensity),this.bumpMap&&this.bumpMap.isTexture&&(n.bumpMap=this.bumpMap.toJSON(e).uuid,n.bumpScale=this.bumpScale),this.normalMap&&this.normalMap.isTexture&&(n.normalMap=this.normalMap.toJSON(e).uuid,n.normalMapType=this.normalMapType,n.normalScale=this.normalScale.toArray()),this.displacementMap&&this.displacementMap.isTexture&&(n.displacementMap=this.displacementMap.toJSON(e).uuid,n.displacementScale=this.displacementScale,n.displacementBias=this.displacementBias),this.roughnessMap&&this.roughnessMap.isTexture&&(n.roughnessMap=this.roughnessMap.toJSON(e).uuid),this.metalnessMap&&this.metalnessMap.isTexture&&(n.metalnessMap=this.metalnessMap.toJSON(e).uuid),this.emissiveMap&&this.emissiveMap.isTexture&&(n.emissiveMap=this.emissiveMap.toJSON(e).uuid),this.specularMap&&this.specularMap.isTexture&&(n.specularMap=this.specularMap.toJSON(e).uuid),this.specularIntensityMap&&this.specularIntensityMap.isTexture&&(n.specularIntensityMap=this.specularIntensityMap.toJSON(e).uuid),this.specularColorMap&&this.specularColorMap.isTexture&&(n.specularColorMap=this.specularColorMap.toJSON(e).uuid),this.envMap&&this.envMap.isTexture&&(n.envMap=this.envMap.toJSON(e).uuid,this.combine!==void 0&&(n.combine=this.combine)),this.envMapRotation!==void 0&&(n.envMapRotation=this.envMapRotation.toArray()),this.envMapIntensity!==void 0&&(n.envMapIntensity=this.envMapIntensity),this.reflectivity!==void 0&&(n.reflectivity=this.reflectivity),this.refractionRatio!==void 0&&(n.refractionRatio=this.refractionRatio),this.gradientMap&&this.gradientMap.isTexture&&(n.gradientMap=this.gradientMap.toJSON(e).uuid),this.transmission!==void 0&&(n.transmission=this.transmission),this.transmissionMap&&this.transmissionMap.isTexture&&(n.transmissionMap=this.transmissionMap.toJSON(e).uuid),this.thickness!==void 0&&(n.thickness=this.thickness),this.thicknessMap&&this.thicknessMap.isTexture&&(n.thicknessMap=this.thicknessMap.toJSON(e).uuid),this.attenuationDistance!==void 0&&(n.attenuationDistance=this.attenuationDistance),this.attenuationColor!==void 0&&(n.attenuationColor=this.attenuationColor.getHex()),this.size!==void 0&&(n.size=this.size),this.sizeAttenuation!==void 0&&(n.sizeAttenuation=this.sizeAttenuation),Array.isArray(this.clippingPlanes)&&this.clippingPlanes.length>0&&(n.clippingPlanes=this.clippingPlanes.map(r=>r.toJSON())),this.rotation!==void 0&&(n.rotation=this.rotation),this.depthPacking!==void 0&&(n.depthPacking=this.depthPacking),this.linewidth!==void 0&&(n.linewidth=this.linewidth),this.linecap!==void 0&&(n.linecap=this.linecap),this.linejoin!==void 0&&(n.linejoin=this.linejoin),this.dashSize!==void 0&&(n.dashSize=this.dashSize),this.gapSize!==void 0&&(n.gapSize=this.gapSize),this.scale!==void 0&&(n.scale=this.scale),this.wireframe!==void 0&&(n.wireframe=this.wireframe),this.wireframeLinewidth!==void 0&&(n.wireframeLinewidth=this.wireframeLinewidth),this.wireframeLinecap!==void 0&&(n.wireframeLinecap=this.wireframeLinecap),this.wireframeLinejoin!==void 0&&(n.wireframeLinejoin=this.wireframeLinejoin),this.flatShading!==void 0&&(n.flatShading=this.flatShading),this.fog!==void 0&&(n.fog=this.fog),Object.keys(this.userData).length>0&&(n.userData=this.userData);function a(r){let s=[];for(let o in r){let c=r[o];delete c.metadata,s.push(c)}return s}if(t){let r=a(e.textures),s=a(e.images);r.length>0&&(n.textures=r),s.length>0&&(n.images=s)}return n}fromJSON(e,t){if(e.uuid!==void 0&&(this.uuid=e.uuid),e.name!==void 0&&(this.name=e.name),e.color!==void 0&&this.color!==void 0&&this.color.setHex(e.color),e.roughness!==void 0&&(this.roughness=e.roughness),e.metalness!==void 0&&(this.metalness=e.metalness),e.sheen!==void 0&&(this.sheen=e.sheen),e.sheenColor!==void 0&&(this.sheenColor=new Pe().setHex(e.sheenColor)),e.sheenRoughness!==void 0&&(this.sheenRoughness=e.sheenRoughness),e.emissive!==void 0&&this.emissive!==void 0&&this.emissive.setHex(e.emissive),e.specular!==void 0&&this.specular!==void 0&&this.specular.setHex(e.specular),e.specularIntensity!==void 0&&(this.specularIntensity=e.specularIntensity),e.specularColor!==void 0&&this.specularColor!==void 0&&this.specularColor.setHex(e.specularColor),e.shininess!==void 0&&(this.shininess=e.shininess),e.clearcoat!==void 0&&(this.clearcoat=e.clearcoat),e.clearcoatRoughness!==void 0&&(this.clearcoatRoughness=e.clearcoatRoughness),e.diffuseRoughness!==void 0&&(this.diffuseRoughness=e.diffuseRoughness),e.dispersion!==void 0&&(this.dispersion=e.dispersion),e.retroreflectivity!==void 0&&(this.retroreflectivity=e.retroreflectivity),e.iridescence!==void 0&&(this.iridescence=e.iridescence),e.iridescenceIOR!==void 0&&(this.iridescenceIOR=e.iridescenceIOR),e.iridescenceThicknessMinimum!==void 0&&(this.iridescenceThicknessMinimum=e.iridescenceThicknessMinimum),e.iridescenceThicknessMaximum!==void 0&&(this.iridescenceThicknessMaximum=e.iridescenceThicknessMaximum),e.iridescenceThicknessRange!==void 0&&(this.iridescenceThicknessMinimum=e.iridescenceThicknessRange[0],this.iridescenceThicknessMaximum=e.iridescenceThicknessRange[1]),e.transmission!==void 0&&(this.transmission=e.transmission),e.thickness!==void 0&&(this.thickness=e.thickness),e.attenuationDistance!==void 0&&(this.attenuationDistance=e.attenuationDistance===null?1/0:e.attenuationDistance),e.attenuationColor!==void 0&&this.attenuationColor!==void 0&&this.attenuationColor.setHex(e.attenuationColor),e.anisotropy!==void 0&&(this.anisotropy=e.anisotropy),e.anisotropyRotation!==void 0&&(this.anisotropyRotation=e.anisotropyRotation),e.fog!==void 0&&(this.fog=e.fog),e.flatShading!==void 0&&(this.flatShading=e.flatShading),e.blending!==void 0&&(this.blending=e.blending),e.combine!==void 0&&(this.combine=e.combine),e.side!==void 0&&(this.side=e.side),e.shadowSide!==void 0&&(this.shadowSide=e.shadowSide),e.opacity!==void 0&&(this.opacity=e.opacity),e.transparent!==void 0&&(this.transparent=e.transparent),e.alphaTest!==void 0&&(this.alphaTest=e.alphaTest),e.alphaHash!==void 0&&(this.alphaHash=e.alphaHash),e.depthFunc!==void 0&&(this.depthFunc=e.depthFunc),e.depthTest!==void 0&&(this.depthTest=e.depthTest),e.depthWrite!==void 0&&(this.depthWrite=e.depthWrite),e.colorWrite!==void 0&&(this.colorWrite=e.colorWrite),e.clippingPlanes!==void 0&&(this.clippingPlanes=e.clippingPlanes.map(n=>new yi().fromJSON(n))),e.clipIntersection!==void 0&&(this.clipIntersection=e.clipIntersection),e.clipShadows!==void 0&&(this.clipShadows=e.clipShadows),e.depthPacking!==void 0&&(this.depthPacking=e.depthPacking),e.blendSrc!==void 0&&(this.blendSrc=e.blendSrc),e.blendDst!==void 0&&(this.blendDst=e.blendDst),e.blendEquation!==void 0&&(this.blendEquation=e.blendEquation),e.blendSrcAlpha!==void 0&&(this.blendSrcAlpha=e.blendSrcAlpha),e.blendDstAlpha!==void 0&&(this.blendDstAlpha=e.blendDstAlpha),e.blendEquationAlpha!==void 0&&(this.blendEquationAlpha=e.blendEquationAlpha),e.blendColor!==void 0&&this.blendColor!==void 0&&this.blendColor.setHex(e.blendColor),e.blendAlpha!==void 0&&(this.blendAlpha=e.blendAlpha),e.stencilWriteMask!==void 0&&(this.stencilWriteMask=e.stencilWriteMask),e.stencilFunc!==void 0&&(this.stencilFunc=e.stencilFunc),e.stencilRef!==void 0&&(this.stencilRef=e.stencilRef),e.stencilFuncMask!==void 0&&(this.stencilFuncMask=e.stencilFuncMask),e.stencilFail!==void 0&&(this.stencilFail=e.stencilFail),e.stencilZFail!==void 0&&(this.stencilZFail=e.stencilZFail),e.stencilZPass!==void 0&&(this.stencilZPass=e.stencilZPass),e.stencilWrite!==void 0&&(this.stencilWrite=e.stencilWrite),e.wireframe!==void 0&&(this.wireframe=e.wireframe),e.wireframeLinewidth!==void 0&&(this.wireframeLinewidth=e.wireframeLinewidth),e.wireframeLinecap!==void 0&&(this.wireframeLinecap=e.wireframeLinecap),e.wireframeLinejoin!==void 0&&(this.wireframeLinejoin=e.wireframeLinejoin),e.rotation!==void 0&&(this.rotation=e.rotation),e.linewidth!==void 0&&(this.linewidth=e.linewidth),e.linecap!==void 0&&(this.linecap=e.linecap),e.linejoin!==void 0&&(this.linejoin=e.linejoin),e.dashSize!==void 0&&(this.dashSize=e.dashSize),e.gapSize!==void 0&&(this.gapSize=e.gapSize),e.scale!==void 0&&(this.scale=e.scale),e.polygonOffset!==void 0&&(this.polygonOffset=e.polygonOffset),e.polygonOffsetFactor!==void 0&&(this.polygonOffsetFactor=e.polygonOffsetFactor),e.polygonOffsetUnits!==void 0&&(this.polygonOffsetUnits=e.polygonOffsetUnits),e.dithering!==void 0&&(this.dithering=e.dithering),e.alphaToCoverage!==void 0&&(this.alphaToCoverage=e.alphaToCoverage),e.premultipliedAlpha!==void 0&&(this.premultipliedAlpha=e.premultipliedAlpha),e.forceSinglePass!==void 0&&(this.forceSinglePass=e.forceSinglePass),e.allowOverride!==void 0&&(this.allowOverride=e.allowOverride),e.visible!==void 0&&(this.visible=e.visible),e.toneMapped!==void 0&&(this.toneMapped=e.toneMapped),e.userData!==void 0&&(this.userData=e.userData),e.vertexColors!==void 0&&(typeof e.vertexColors=="number"?this.vertexColors=e.vertexColors>0:this.vertexColors=e.vertexColors),e.size!==void 0&&(this.size=e.size),e.sizeAttenuation!==void 0&&(this.sizeAttenuation=e.sizeAttenuation),e.map!==void 0&&(this.map=t[e.map]||null),e.matcap!==void 0&&(this.matcap=t[e.matcap]||null),e.alphaMap!==void 0&&(this.alphaMap=t[e.alphaMap]||null),e.bumpMap!==void 0&&(this.bumpMap=t[e.bumpMap]||null),e.bumpScale!==void 0&&(this.bumpScale=e.bumpScale),e.normalMap!==void 0&&(this.normalMap=t[e.normalMap]||null),e.normalMapType!==void 0&&(this.normalMapType=e.normalMapType),e.normalScale!==void 0){let n=e.normalScale;Array.isArray(n)===!1&&(n=[n,n]),this.normalScale=new Be().fromArray(n)}return e.displacementMap!==void 0&&(this.displacementMap=t[e.displacementMap]||null),e.displacementScale!==void 0&&(this.displacementScale=e.displacementScale),e.displacementBias!==void 0&&(this.displacementBias=e.displacementBias),e.roughnessMap!==void 0&&(this.roughnessMap=t[e.roughnessMap]||null),e.metalnessMap!==void 0&&(this.metalnessMap=t[e.metalnessMap]||null),e.emissiveMap!==void 0&&(this.emissiveMap=t[e.emissiveMap]||null),e.emissiveIntensity!==void 0&&(this.emissiveIntensity=e.emissiveIntensity),e.specularMap!==void 0&&(this.specularMap=t[e.specularMap]||null),e.specularIntensityMap!==void 0&&(this.specularIntensityMap=t[e.specularIntensityMap]||null),e.specularColorMap!==void 0&&(this.specularColorMap=t[e.specularColorMap]||null),e.envMap!==void 0&&(this.envMap=t[e.envMap]||null),e.envMapRotation!==void 0&&this.envMapRotation.fromArray(e.envMapRotation),e.envMapIntensity!==void 0&&(this.envMapIntensity=e.envMapIntensity),e.reflectivity!==void 0&&(this.reflectivity=e.reflectivity),e.refractionRatio!==void 0&&(this.refractionRatio=e.refractionRatio),e.lightMap!==void 0&&(this.lightMap=t[e.lightMap]||null),e.lightMapIntensity!==void 0&&(this.lightMapIntensity=e.lightMapIntensity),e.aoMap!==void 0&&(this.aoMap=t[e.aoMap]||null),e.aoMapIntensity!==void 0&&(this.aoMapIntensity=e.aoMapIntensity),e.gradientMap!==void 0&&(this.gradientMap=t[e.gradientMap]||null),e.clearcoatMap!==void 0&&(this.clearcoatMap=t[e.clearcoatMap]||null),e.clearcoatRoughnessMap!==void 0&&(this.clearcoatRoughnessMap=t[e.clearcoatRoughnessMap]||null),e.clearcoatNormalMap!==void 0&&(this.clearcoatNormalMap=t[e.clearcoatNormalMap]||null),e.clearcoatNormalScale!==void 0&&(this.clearcoatNormalScale=new Be().fromArray(e.clearcoatNormalScale)),e.diffuseRoughnessMap!==void 0&&(this.diffuseRoughnessMap=t[e.diffuseRoughnessMap]||null),e.iridescenceMap!==void 0&&(this.iridescenceMap=t[e.iridescenceMap]||null),e.iridescenceThicknessMap!==void 0&&(this.iridescenceThicknessMap=t[e.iridescenceThicknessMap]||null),e.transmissionMap!==void 0&&(this.transmissionMap=t[e.transmissionMap]||null),e.thicknessMap!==void 0&&(this.thicknessMap=t[e.thicknessMap]||null),e.anisotropyMap!==void 0&&(this.anisotropyMap=t[e.anisotropyMap]||null),e.sheenColorMap!==void 0&&(this.sheenColorMap=t[e.sheenColorMap]||null),e.sheenRoughnessMap!==void 0&&(this.sheenRoughnessMap=t[e.sheenRoughnessMap]||null),this}clone(){return new this.constructor().copy(this)}copy(e){this.name=e.name,this.blending=e.blending,this.side=e.side,this.vertexColors=e.vertexColors,this.opacity=e.opacity,this.transparent=e.transparent,this.blendSrc=e.blendSrc,this.blendDst=e.blendDst,this.blendEquation=e.blendEquation,this.blendSrcAlpha=e.blendSrcAlpha,this.blendDstAlpha=e.blendDstAlpha,this.blendEquationAlpha=e.blendEquationAlpha,this.blendColor.copy(e.blendColor),this.blendAlpha=e.blendAlpha,this.depthFunc=e.depthFunc,this.depthTest=e.depthTest,this.depthWrite=e.depthWrite,this.stencilWriteMask=e.stencilWriteMask,this.stencilFunc=e.stencilFunc,this.stencilRef=e.stencilRef,this.stencilFuncMask=e.stencilFuncMask,this.stencilFail=e.stencilFail,this.stencilZFail=e.stencilZFail,this.stencilZPass=e.stencilZPass,this.stencilWrite=e.stencilWrite;let t=e.clippingPlanes,n=null;if(t!==null){let a=t.length;n=new Array(a);for(let r=0;r!==a;++r)n[r]=t[r].clone()}return this.clippingPlanes=n,this.clipIntersection=e.clipIntersection,this.clipShadows=e.clipShadows,this.shadowSide=e.shadowSide,this.colorWrite=e.colorWrite,this.precision=e.precision,this.polygonOffset=e.polygonOffset,this.polygonOffsetFactor=e.polygonOffsetFactor,this.polygonOffsetUnits=e.polygonOffsetUnits,this.dithering=e.dithering,this.alphaTest=e.alphaTest,this.alphaHash=e.alphaHash,this.alphaToCoverage=e.alphaToCoverage,this.premultipliedAlpha=e.premultipliedAlpha,this.forceSinglePass=e.forceSinglePass,this.allowOverride=e.allowOverride,this.visible=e.visible,this.toneMapped=e.toneMapped,this.userData=JSON.parse(JSON.stringify(e.userData)),this}dispose(){this.dispatchEvent({type:"dispose"})}set needsUpdate(e){e===!0&&this.version++}};var ia=new N,Ad=new N,ec=new N,tc=new N,tr=class{constructor(e=new N,t=new N(0,0,-1)){this.origin=e,this.direction=t}set(e,t){return this.origin.copy(e),this.direction.copy(t),this}copy(e){return this.origin.copy(e.origin),this.direction.copy(e.direction),this}at(e,t){return t.copy(this.origin).addScaledVector(this.direction,e)}lookAt(e){return this.direction.copy(e).sub(this.origin).normalize(),this}recast(e){return this.origin.copy(this.at(e,ia)),this}closestPointToPoint(e,t){t.subVectors(e,this.origin);let n=t.dot(this.direction);return n<0?t.copy(this.origin):t.copy(this.origin).addScaledVector(this.direction,n)}distanceToPoint(e){return Math.sqrt(this.distanceSqToPoint(e))}distanceSqToPoint(e){let t=ia.subVectors(e,this.origin).dot(this.direction);return t<0?this.origin.distanceToSquared(e):(ia.copy(this.origin).addScaledVector(this.direction,t),ia.distanceToSquared(e))}distanceSqToSegment(e,t,n,a){Ad.copy(e).add(t).multiplyScalar(.5),ec.copy(t).sub(e).normalize(),tc.copy(this.origin).sub(Ad);let r=e.distanceTo(t)*.5,s=-this.direction.dot(ec),o=tc.dot(this.direction),c=-tc.dot(ec),l=tc.lengthSq(),d=Math.abs(1-s*s),f,h,p,b;if(d>0)if(f=s*c-o,h=s*o-c,b=r*d,f>=0)if(h>=-b)if(h<=b){let g=1/d;f*=g,h*=g,p=f*(f+s*h+2*o)+h*(s*f+h+2*c)+l}else h=r,f=Math.max(0,-(s*h+o)),p=-f*f+h*(h+2*c)+l;else h=-r,f=Math.max(0,-(s*h+o)),p=-f*f+h*(h+2*c)+l;else h<=-b?(f=Math.max(0,-(-s*r+o)),h=f>0?-r:Math.min(Math.max(-r,-c),r),p=-f*f+h*(h+2*c)+l):h<=b?(f=0,h=Math.min(Math.max(-r,-c),r),p=h*(h+2*c)+l):(f=Math.max(0,-(s*r+o)),h=f>0?r:Math.min(Math.max(-r,-c),r),p=-f*f+h*(h+2*c)+l);else h=s>0?-r:r,f=Math.max(0,-(s*h+o)),p=-f*f+h*(h+2*c)+l;return n&&n.copy(this.origin).addScaledVector(this.direction,f),a&&a.copy(Ad).addScaledVector(ec,h),p}intersectSphere(e,t){if(e.radius<0)return null;ia.subVectors(e.center,this.origin);let n=ia.dot(this.direction),a=ia.dot(ia)-n*n,r=e.radius*e.radius;if(a>r)return null;let s=Math.sqrt(r-a),o=n-s,c=n+s;return c<0?null:o<0?this.at(c,t):this.at(o,t)}intersectsSphere(e){return e.radius<0?!1:this.distanceSqToPoint(e.center)<=e.radius*e.radius}distanceToPlane(e){let t=e.normal.dot(this.direction);if(t===0)return e.distanceToPoint(this.origin)===0?0:null;let n=-(this.origin.dot(e.normal)+e.constant)/t;return n>=0?n:null}intersectPlane(e,t){let n=this.distanceToPlane(e);return n===null?null:this.at(n,t)}intersectsPlane(e){let t=e.distanceToPoint(this.origin);return t===0||e.normal.dot(this.direction)*t<0}intersectBox(e,t){let n,a,r,s,o,c,l=1/this.direction.x,d=1/this.direction.y,f=1/this.direction.z,h=this.origin;return l>=0?(n=(e.min.x-h.x)*l,a=(e.max.x-h.x)*l):(n=(e.max.x-h.x)*l,a=(e.min.x-h.x)*l),d>=0?(r=(e.min.y-h.y)*d,s=(e.max.y-h.y)*d):(r=(e.max.y-h.y)*d,s=(e.min.y-h.y)*d),n>s||r>a||((r>n||isNaN(n))&&(n=r),(s<a||isNaN(a))&&(a=s),f>=0?(o=(e.min.z-h.z)*f,c=(e.max.z-h.z)*f):(o=(e.max.z-h.z)*f,c=(e.min.z-h.z)*f),n>c||o>a)||((o>n||n!==n)&&(n=o),(c<a||a!==a)&&(a=c),a<0)?null:this.at(n>=0?n:a,t)}intersectsBox(e){return this.intersectBox(e,ia)!==null}intersectTriangle(e,t,n,a,r){let s=this.origin,o=this.direction,c=o.x,l=o.y,d=o.z,f=e.x-s.x,h=e.y-s.y,p=e.z-s.z,b=t.x-s.x,g=t.y-s.y,u=t.z-s.z,m=n.x-s.x,v=n.y-s.y,M=n.z-s.z,_=Math.abs(c),S=Math.abs(l),w=Math.abs(d),x,y,A,T,I,k,E,L,F,z,U,V;if(_>=S&&_>=w?(A=c,k=f,F=b,V=m,c>=0?(x=l,y=d,T=h,I=p,E=g,L=u,z=v,U=M):(x=d,y=l,T=p,I=h,E=u,L=g,z=M,U=v)):S>=w?(A=l,k=h,F=g,V=v,l>=0?(x=d,y=c,T=p,I=f,E=u,L=b,z=M,U=m):(x=c,y=d,T=f,I=p,E=b,L=u,z=m,U=M)):(A=d,k=p,F=u,V=M,d>=0?(x=c,y=l,T=f,I=h,E=b,L=g,z=m,U=v):(x=l,y=c,T=h,I=f,E=g,L=b,z=v,U=m)),A===0)return null;let G=x/A,q=y/A,te=1/A,ie=T-G*k,Le=I-q*k,K=E-G*F,ce=L-q*F,he=z-G*V,Ee=U-q*V,le=he*ce-Ee*K,Te=ie*Ee-Le*he,ht=K*Le-ce*ie;if(a){if(le<0||Te<0||ht<0)return null}else if((le<0||Te<0||ht<0)&&(le>0||Te>0||ht>0))return null;let re=le+Te+ht;if(re===0)return null;let ze=te*(le*k+Te*F+ht*V);return(re>0?ze<0:ze>0)?null:this.at(ze/re,r)}applyMatrix4(e){return this.origin.applyMatrix4(e),this.direction.transformDirection(e),this}equals(e){return e.origin.equals(this.origin)&&e.direction.equals(this.direction)}clone(){return new this.constructor().copy(this)}},Xn=class extends qn{constructor(e){super(),this.isMeshBasicMaterial=!0,this.type="MeshBasicMaterial",this.color=new Pe(16777215),this.map=null,this.lightMap=null,this.lightMapIntensity=1,this.aoMap=null,this.aoMapIntensity=1,this.specularMap=null,this.alphaMap=null,this.envMap=null,this.envMapRotation=new sa,this.combine=Jd,this.reflectivity=1,this.refractionRatio=.98,this.wireframe=!1,this.wireframeLinewidth=1,this.wireframeLinecap="round",this.wireframeLinejoin="round",this.fog=!0,this.setValues(e)}copy(e){return super.copy(e),this.color.copy(e.color),this.map=e.map,this.lightMap=e.lightMap,this.lightMapIntensity=e.lightMapIntensity,this.aoMap=e.aoMap,this.aoMapIntensity=e.aoMapIntensity,this.specularMap=e.specularMap,this.alphaMap=e.alphaMap,this.envMap=e.envMap,this.envMapRotation.copy(e.envMapRotation),this.combine=e.combine,this.reflectivity=e.reflectivity,this.refractionRatio=e.refractionRatio,this.wireframe=e.wireframe,this.wireframeLinewidth=e.wireframeLinewidth,this.wireframeLinecap=e.wireframeLinecap,this.wireframeLinejoin=e.wireframeLinejoin,this.fog=e.fog,this}},ou=new Ue,Ya=new tr,nc=new gn,cu=new N,ic=new N,ac=new N,rc=new N,lu=new N,du=new N,hu=new N,sc=new Be,oc=new Be,cc=new Be,Td=new je,lc=new je,fu=new N,dc=new N,Tt=class extends Zt{constructor(e=new St,t=new Xn){super(),this.isMesh=!0,this.type="Mesh",this.geometry=e,this.material=t,this.morphTargetDictionary=void 0,this.morphTargetInfluences=void 0,this.count=1,this.updateMorphTargets()}copy(e,t){return super.copy(e,t),e.morphTargetInfluences!==void 0?this.morphTargetInfluences=e.morphTargetInfluences.slice():this.morphTargetInfluences=void 0,e.morphTargetDictionary!==void 0?this.morphTargetDictionary=Object.assign({},e.morphTargetDictionary):this.morphTargetDictionary=void 0,this.material=Array.isArray(e.material)?e.material.slice():e.material,this.geometry=e.geometry,this.count=e.count,this}updateMorphTargets(){let t=this.geometry.morphAttributes,n=Object.keys(t);if(n.length>0){let a=t[n[0]];if(a!==void 0){this.morphTargetInfluences=[],this.morphTargetDictionary={};for(let r=0,s=a.length;r<s;r++){let o=a[r].name||String(r);this.morphTargetInfluences.push(0),this.morphTargetDictionary[o]=r}}}}getVertexPosition(e,t){return this.getVertexAttribute("position",e,t)}getVertexAttribute(e,t,n){let a=this.geometry,r=a.attributes[e],s=a.morphAttributes[e],o=a.morphTargetsRelative;n.fromBufferAttribute(r,t);let c=this.morphTargetInfluences;if(s&&c){lc.setScalar(0);for(let l=0,d=s.length;l<d;l++){let f=c[l];f!==0&&(Td.fromBufferAttribute(s[l],t),o?lc.addScaledVector(Td,f):lc.addScaledVector(Td.sub(n),f))}n.add(lc)}return n}intersectsFrustum(e){return e.intersectsObject(this)}raycast(e,t){let n=this.geometry,a=this.material,r=this.matrixWorld;a!==void 0&&(n.boundingSphere===null&&n.computeBoundingSphere(),nc.copy(n.boundingSphere),nc.applyMatrix4(r),Ya.copy(e.ray).recast(e.near),!(nc.containsPoint(Ya.origin)===!1&&(Ya.intersectSphere(nc,cu)===null||Ya.origin.distanceToSquared(cu)>(e.far-e.near)**2))&&(ou.copy(r).invert(),Ya.copy(e.ray).applyMatrix4(ou),!(n.boundingBox!==null&&Ya.intersectsBox(n.boundingBox)===!1)&&this._computeIntersections(e,t,Ya)))}_computeIntersections(e,t,n){let a,r=this.geometry,s=this.material,o=r.index,c=r.attributes.position,l=r.attributes.uv,d=r.attributes.uv1,f=r.attributes.normal,h=r.groups,p=r.drawRange;if(o!==null)if(Array.isArray(s))for(let b=0,g=h.length;b<g;b++){let u=h[b],m=s[u.materialIndex],v=Math.max(u.start,p.start),M=Math.min(o.count,Math.min(u.start+u.count,p.start+p.count));for(let _=v,S=M;_<S;_+=3){let w=o.getX(_),x=o.getX(_+1),y=o.getX(_+2);a=hc(this,m,e,n,l,d,f,w,x,y),a&&(a.faceIndex=Math.floor(_/3),a.face.materialIndex=u.materialIndex,t.push(a))}}else{let b=Math.max(0,p.start),g=Math.min(o.count,p.start+p.count);for(let u=b,m=g;u<m;u+=3){let v=o.getX(u),M=o.getX(u+1),_=o.getX(u+2);a=hc(this,s,e,n,l,d,f,v,M,_),a&&(a.faceIndex=Math.floor(u/3),t.push(a))}}else if(c!==void 0)if(Array.isArray(s))for(let b=0,g=h.length;b<g;b++){let u=h[b],m=s[u.materialIndex],v=Math.max(u.start,p.start),M=Math.min(c.count,Math.min(u.start+u.count,p.start+p.count));for(let _=v,S=M;_<S;_+=3){let w=_,x=_+1,y=_+2;a=hc(this,m,e,n,l,d,f,w,x,y),a&&(a.faceIndex=Math.floor(_/3),a.face.materialIndex=u.materialIndex,t.push(a))}}else{let b=Math.max(0,p.start),g=Math.min(c.count,p.start+p.count);for(let u=b,m=g;u<m;u+=3){let v=u,M=u+1,_=u+2;a=hc(this,s,e,n,l,d,f,v,M,_),a&&(a.faceIndex=Math.floor(u/3),t.push(a))}}}};function o1(i,e,t,n,a,r,s,o){let c;if(e.side===Mn?c=n.intersectTriangle(s,r,a,!0,o):c=n.intersectTriangle(a,r,s,e.side===Bi,o),c===null)return null;dc.copy(o),dc.applyMatrix4(i.matrixWorld);let l=t.ray.origin.distanceTo(dc);return l<t.near||l>t.far?null:{distance:l,point:dc.clone(),object:i}}function hc(i,e,t,n,a,r,s,o,c,l){i.getVertexAttribute("position",o,ic),i.getVertexAttribute("position",c,ac),i.getVertexAttribute("position",l,rc);let d=o1(i,e,t,n,ic,ac,rc,fu);if(d){let f=new N;eo.getBarycoord(fu,ic,ac,rc,f),a&&(i.getVertexAttribute("uv",o,sc),i.getVertexAttribute("uv",c,oc),i.getVertexAttribute("uv",l,cc),d.uv=new Be().addScaledVector(sc,f.x).addScaledVector(oc,f.y).addScaledVector(cc,f.z)),r&&(i.getVertexAttribute("uv1",o,sc),i.getVertexAttribute("uv1",c,oc),i.getVertexAttribute("uv1",l,cc),d.uv1=new Be().addScaledVector(sc,f.x).addScaledVector(oc,f.y).addScaledVector(cc,f.z)),s&&(i.getVertexAttribute("normal",o,lu),i.getVertexAttribute("normal",c,du),i.getVertexAttribute("normal",l,hu),d.normal=new N().addScaledVector(lu,f.x).addScaledVector(du,f.y).addScaledVector(hu,f.z),d.normal.dot(n.direction)>0&&d.normal.multiplyScalar(-1));let h={a:o,b:c,c:l,normal:new N,materialIndex:0};eo.getNormal(ic,ac,rc,h.normal),d.face=h,d.barycoord=f}return d}var Hs=new je,uu=new je,pu=new je,mu=new je,Gs=new je,fc=new N,Ed=new gn,bu=new Ue,Rd=new tr,to=class extends Tt{constructor(e,t){super(e,t),this.isSkinnedMesh=!0,this.type="SkinnedMesh",this.bindMode=Pd,this.bindMatrix=new Ue,this.bindMatrixInverse=new Ue,this.boundingBox=null,this.boundingSphere=null}computeBoundingBox(){let e=this.geometry;this.boundingBox===null&&(this.boundingBox=new _n),this.boundingBox.makeEmpty();let t=e.getAttribute("position");for(let n=0;n<t.count;n++)this.getVertexPosition(n,fc),this.boundingBox.expandByPoint(fc)}computeBoundingSphere(){let e=this.geometry;this.boundingSphere===null&&(this.boundingSphere=new gn),this.boundingSphere.makeEmpty();let t=e.getAttribute("position");for(let n=0;n<t.count;n++)this.getVertexPosition(n,fc),this.boundingSphere.expandByPoint(fc)}copy(e,t){return super.copy(e,t),this.bindMode=e.bindMode,this.bindMatrix.copy(e.bindMatrix),this.bindMatrixInverse.copy(e.bindMatrixInverse),this.skeleton=e.skeleton,this.boundingBox=e.boundingBox!==null?e.boundingBox.clone():null,this.boundingSphere=e.boundingSphere!==null?e.boundingSphere.clone():null,this}raycast(e,t){let n=this.material,a=this.matrixWorld;n!==void 0&&(this.boundingSphere===null&&this.computeBoundingSphere(),Ed.copy(this.boundingSphere),Ed.applyMatrix4(a),e.ray.intersectsSphere(Ed)!==!1&&(bu.copy(a).invert(),Rd.copy(e.ray).applyMatrix4(bu),!(this.boundingBox!==null&&Rd.intersectsBox(this.boundingBox)===!1)&&this._computeIntersections(e,t,Rd)))}getVertexAttribute(e,t,n){return super.getVertexAttribute(e,t,n),e==="position"?this.applyBoneTransform(t,n):(e==="normal"||e==="tangent")&&(Gs.set(n.x,n.y,n.z,0),this.applyBoneTransform(t,Gs),n.x=Gs.x,n.y=Gs.y,n.z=Gs.z),n}bind(e,t){this.skeleton=e,t===void 0&&(this.updateMatrixWorld(!0),this.skeleton.calculateInverses(),t=this.matrixWorld),this.bindMatrix.copy(t),this.bindMatrixInverse.copy(t).invert()}pose(){this.skeleton.pose()}normalizeSkinWeights(){let e=new je,t=this.geometry.attributes.skinWeight;for(let n=0,a=t.count;n<a;n++){e.fromBufferAttribute(t,n);let r=1/e.manhattanLength();r!==1/0?e.multiplyScalar(r):e.set(1,0,0,0),t.setXYZW(n,e.x,e.y,e.z,e.w)}}updateMatrixWorld(e){super.updateMatrixWorld(e),this.bindMode===Pd?this.bindMatrixInverse.copy(this.matrixWorld).invert():this.bindMode===ip?this.bindMatrixInverse.copy(this.bindMatrix).invert():Oe("SkinnedMesh: Unrecognized bindMode: "+this.bindMode)}applyBoneTransform(e,t){let n=this.skeleton,a=this.geometry;uu.fromBufferAttribute(a.attributes.skinIndex,e),pu.fromBufferAttribute(a.attributes.skinWeight,e),t.isVector4?(Hs.copy(t),t.set(0,0,0,0)):(Hs.set(t.x,t.y,t.z,1),t.set(0,0,0)),Hs.applyMatrix4(this.bindMatrix);for(let r=0;r<4;r++){let s=pu.getComponent(r);if(s!==0){let o=uu.getComponent(r);mu.copy(Hs).applyMatrix4(n.boneInverses[o]).applyMatrix4(n.bones[o].matrixWorld),t.addScaledVector(mu,s)}}return t.isVector4&&(t.w=Hs.w),t.applyMatrix4(this.bindMatrixInverse)}},ns=class extends Zt{constructor(){super(),this.isBone=!0,this.type="Bone"}},is=class extends ln{constructor(e=null,t=1,n=1,a,r,s,o,c,l=bt,d=bt,f,h){super(null,s,o,c,l,d,a,r,f,h),this.isDataTexture=!0,this.image={data:e,width:t,height:n},this.generateMipmaps=!1,this.flipY=!1,this.unpackAlignment=1}},gu=new Ue,c1=new Ue,no=class i{constructor(e=[],t=[]){this.uuid=Vi(),this.bones=e.slice(0),this.boneInverses=t,this.boneMatrices=null,this.previousBoneMatrices=null,this.boneTexture=null,this.previousBoneTexture=null,this.init()}init(){let e=this.bones,t=this.boneInverses;if(this.boneMatrices=new Float32Array(e.length*16),t.length===0)this.calculateInverses();else if(e.length!==t.length){Oe("Skeleton: Number of inverse bone matrices does not match amount of bones."),this.boneInverses=[];for(let n=0,a=this.bones.length;n<a;n++)this.boneInverses.push(new Ue)}}calculateInverses(){this.boneInverses.length=0;for(let e=0,t=this.bones.length;e<t;e++){let n=new Ue;this.bones[e]&&n.copy(this.bones[e].matrixWorld).invert(),this.boneInverses.push(n)}}pose(){for(let e=0,t=this.bones.length;e<t;e++){let n=this.bones[e];n&&n.matrixWorld.copy(this.boneInverses[e]).invert()}for(let e=0,t=this.bones.length;e<t;e++){let n=this.bones[e];n&&(n.parent&&n.parent.isBone?(n.matrix.copy(n.parent.matrixWorld).invert(),n.matrix.multiply(n.matrixWorld)):n.matrix.copy(n.matrixWorld),n.matrix.decompose(n.position,n.quaternion,n.scale))}}update(){let e=this.bones,t=this.boneInverses,n=this.boneMatrices,a=this.boneTexture;for(let r=0,s=e.length;r<s;r++){let o=e[r]?e[r].matrixWorld:c1;gu.multiplyMatrices(o,t[r]),gu.toArray(n,r*16)}a!==null&&(a.needsUpdate=!0)}clone(){return new i(this.bones,this.boneInverses)}computeBoneTexture(){let e=Math.sqrt(this.bones.length*4);e=Math.ceil(e/4)*4,e=Math.max(e,4);let t=new Float32Array(e*e*4);t.set(this.boneMatrices);let n=new is(t,e,e,oi,Wn);return n.needsUpdate=!0,this.boneMatrices=t,this.boneTexture=n,this}getBoneByName(e){for(let t=0,n=this.bones.length;t<n;t++){let a=this.bones[t];if(a.name===e)return a}}dispose(){this.boneTexture!==null&&(this.boneTexture.dispose(),this.boneTexture=null),this.previousBoneTexture!==null&&(this.previousBoneTexture.dispose(),this.previousBoneTexture=null)}fromJSON(e,t){this.uuid=e.uuid;for(let n=0,a=e.bones.length;n<a;n++){let r=e.bones[n],s=t[r];s===void 0&&(Oe("Skeleton: No bone found with UUID:",r),s=new ns),this.bones.push(s),this.boneInverses.push(new Ue().fromArray(e.boneInverses[n]))}return this.init(),this}toJSON(){let e={metadata:{version:4.7,type:"Skeleton",generator:"Skeleton.toJSON"},bones:[],boneInverses:[]};e.uuid=this.uuid;let t=this.bones,n=this.boneInverses;for(let a=0,r=t.length;a<r;a++){let s=t[a];e.bones.push(s.uuid);let o=n[a];e.boneInverses.push(o.toArray())}return e}},ca=class extends ut{constructor(e,t,n,a=1){super(e,t,n),this.isInstancedBufferAttribute=!0,this.meshPerAttribute=a}copy(e){return super.copy(e),this.meshPerAttribute=e.meshPerAttribute,this}toJSON(){let e=super.toJSON();return e.meshPerAttribute=this.meshPerAttribute,e.isInstancedBufferAttribute=!0,e}},Gr=new Ue,xu=new Ue,uc=[],vu=new _n,l1=new Ue,Vs=new Tt,js=new gn,nr=class extends Tt{constructor(e,t,n){super(e,t),this.isInstancedMesh=!0,this.instanceMatrix=new ca(new Float32Array(n*16),16),this.instanceColor=null,this.morphTexture=null,this.previousMorphTexture=null,this.count=n,this.boundingBox=null,this.boundingSphere=null;for(let a=0;a<n;a++)this.setMatrixAt(a,l1)}computeBoundingBox(){let e=this.geometry,t=this.count;this.boundingBox===null&&(this.boundingBox=new _n),e.boundingBox===null&&e.computeBoundingBox(),this.boundingBox.makeEmpty();for(let n=0;n<t;n++)this.getMatrixAt(n,Gr),vu.copy(e.boundingBox).applyMatrix4(Gr),this.boundingBox.union(vu)}computeBoundingSphere(){let e=this.geometry,t=this.count;this.boundingSphere===null&&(this.boundingSphere=new gn),e.boundingSphere===null&&e.computeBoundingSphere(),this.boundingSphere.makeEmpty();for(let n=0;n<t;n++)this.getMatrixAt(n,Gr),js.copy(e.boundingSphere).applyMatrix4(Gr),this.boundingSphere.union(js)}copy(e,t){return super.copy(e,t),this.instanceMatrix.copy(e.instanceMatrix),this.morphTexture=e.morphTexture!==null?e.morphTexture.clone():null,this.instanceColor=e.instanceColor!==null?e.instanceColor.clone():null,this.count=e.count,this.boundingBox=e.boundingBox!==null?e.boundingBox.clone():null,this.boundingSphere=e.boundingSphere!==null?e.boundingSphere.clone():null,this}getColorAt(e,t){return this.instanceColor===null?t.setRGB(1,1,1):t.fromArray(this.instanceColor.array,e*3)}getMatrixAt(e,t){return t.fromArray(this.instanceMatrix.array,e*16)}getMorphAt(e,t){let n=t.morphTargetInfluences,a=this.morphTexture.source.data.data,r=n.length+1,s=e*r+1;for(let o=0;o<n.length;o++)n[o]=a[s+o]}raycast(e,t){let n=this.matrixWorld,a=this.count;if(Vs.geometry=this.geometry,Vs.material=this.material,Vs.material!==void 0&&(this.boundingSphere===null&&this.computeBoundingSphere(),js.copy(this.boundingSphere),js.applyMatrix4(n),e.ray.intersectsSphere(js)!==!1))for(let r=0;r<a;r++){this.getMatrixAt(r,Gr),xu.multiplyMatrices(n,Gr),Vs.matrixWorld=xu,Vs.raycast(e,uc);for(let s=0,o=uc.length;s<o;s++){let c=uc[s];c.instanceId=r,c.object=this,t.push(c)}uc.length=0}}setColorAt(e,t){return this.instanceColor===null&&(this.instanceColor=new ca(new Float32Array(this.instanceMatrix.count*3).fill(1),3)),t.toArray(this.instanceColor.array,e*3),this}setMatrixAt(e,t){return t.toArray(this.instanceMatrix.array,e*16),this}setMorphAt(e,t){let n=t.morphTargetInfluences,a=n.length+1;this.morphTexture===null&&(this.morphTexture=new is(new Float32Array(a*this.count),a,this.count,us,Wn));let r=this.morphTexture.source.data.data,s=0;for(let l=0;l<n.length;l++)s+=n[l];let o=this.geometry.morphTargetsRelative?1:1-s,c=a*e;return r[c]=o,r.set(n,c+1),this}updateMorphTargets(){}dispose(){super.dispose(),this.instanceMatrix.dispose(),this.instanceColor!==null&&this.instanceColor.dispose(),this.morphTexture!==null&&(this.morphTexture.dispose(),this.morphTexture=null),this.previousMorphTexture!==null&&(this.previousMorphTexture.dispose(),this.previousMorphTexture=null)}},Za=new gn,d1=new Be(.5,.5),pc=new N,Pa=class{constructor(e=new yi,t=new yi,n=new yi,a=new yi,r=new yi,s=new yi){this.planes=[e,t,n,a,r,s]}set(e,t,n,a,r,s){let o=this.planes;return o[0].copy(e),o[1].copy(t),o[2].copy(n),o[3].copy(a),o[4].copy(r),o[5].copy(s),this}copy(e){let t=this.planes;for(let n=0;n<6;n++)t[n].copy(e.planes[n]);return this}setFromProjectionMatrix(e,t=ai,n=!1){let a=this.planes,r=e.elements,s=r[0],o=r[1],c=r[2],l=r[3],d=r[4],f=r[5],h=r[6],p=r[7],b=r[8],g=r[9],u=r[10],m=r[11],v=r[12],M=r[13],_=r[14],S=r[15];if(a[0].setComponents(l-s,p-d,m-b,S-v).normalize(),a[1].setComponents(l+s,p+d,m+b,S+v).normalize(),a[2].setComponents(l+o,p+f,m+g,S+M).normalize(),a[3].setComponents(l-o,p-f,m-g,S-M).normalize(),n)a[4].setComponents(c,h,u,_).normalize(),a[5].setComponents(l-c,p-h,m-u,S-_).normalize();else if(a[4].setComponents(l-c,p-h,m-u,S-_).normalize(),t===ai)a[5].setComponents(l+c,p+h,m+u,S+_).normalize();else if(t===Jr)a[5].setComponents(c,h,u,_).normalize();else throw new Error("THREE.Frustum.setFromProjectionMatrix(): Invalid coordinate system: "+t);return this}intersectsObject(e){if(e.boundingSphere!==void 0)e.boundingSphere===null&&e.computeBoundingSphere(),Za.copy(e.boundingSphere).applyMatrix4(e.matrixWorld);else{let t=e.geometry;t.boundingSphere===null&&t.computeBoundingSphere(),Za.copy(t.boundingSphere).applyMatrix4(e.matrixWorld)}return this.intersectsSphere(Za)}intersectsSprite(e){Za.center.set(0,0,0);let t=d1.distanceTo(e.center);return Za.radius=.7071067811865476+t,Za.applyMatrix4(e.matrixWorld),this.intersectsSphere(Za)}intersectsSphere(e){let t=this.planes,n=e.center,a=-e.radius;for(let r=0;r<6;r++)if(t[r].distanceToPoint(n)<a)return!1;return!0}intersectsBox(e){let t=this.planes;for(let n=0;n<6;n++){let a=t[n];if(pc.x=a.normal.x>0?e.max.x:e.min.x,pc.y=a.normal.y>0?e.max.y:e.min.y,pc.z=a.normal.z>0?e.max.z:e.min.z,a.distanceToPoint(pc)<0)return!1}return!0}containsPoint(e){let t=this.planes;for(let n=0;n<6;n++)if(t[n].distanceToPoint(e)<0)return!1;return!0}clone(){return new this.constructor().copy(this)}},yu=new Ue,Dc=class i{constructor(){this.coordinateSystem=ai,this._frustums=[],this._count=0}setFromArrayCamera(e){let t=e.cameras,n=this._frustums;for(let a=0;a<t.length;a++){let r=t[a];yu.multiplyMatrices(r.projectionMatrix,r.matrixWorldInverse),n[a]===void 0&&(n[a]=new Pa),n[a].setFromProjectionMatrix(yu,r.coordinateSystem,r.reversedDepth)}return this._count=t.length,this}getFrustum(e){return this._frustums[e]}intersectsObject(e){let t=this._frustums;for(let n=0;n<this._count;n++)if(t[n].intersectsObject(e))return!0;return!1}intersectsSprite(e){let t=this._frustums;for(let n=0;n<this._count;n++)if(t[n].intersectsSprite(e))return!0;return!1}intersectsSphere(e){let t=this._frustums;for(let n=0;n<this._count;n++)if(t[n].intersectsSphere(e))return!0;return!1}intersectsBox(e){let t=this._frustums;for(let n=0;n<this._count;n++)if(t[n].intersectsBox(e))return!0;return!1}containsPoint(e){let t=this._frustums;for(let n=0;n<this._count;n++)if(t[n].containsPoint(e))return!0;return!1}copy(e){this.coordinateSystem=e.coordinateSystem;let t=this._frustums,n=e._frustums;for(let a=0;a<e._count;a++)t[a]===void 0&&(t[a]=new Pa),t[a].copy(n[a]);return this._count=e._count,this}clone(){return new i().copy(this)}};var as=class extends qn{constructor(e){super(),this.isLineBasicMaterial=!0,this.type="LineBasicMaterial",this.color=new Pe(16777215),this.map=null,this.linewidth=1,this.linecap="round",this.linejoin="round",this.fog=!0,this.setValues(e)}copy(e){return super.copy(e),this.color.copy(e.color),this.map=e.map,this.linewidth=e.linewidth,this.linecap=e.linecap,this.linejoin=e.linejoin,this.fog=e.fog,this}},Fc=new N,Nc=new N,_u=new Ue,Ws=new tr,mc=new gn,Cd=new N,Mu=new N,ir=class extends Zt{constructor(e=new St,t=new as){super(),this.isLine=!0,this.type="Line",this.geometry=e,this.material=t,this.morphTargetDictionary=void 0,this.morphTargetInfluences=void 0,this.updateMorphTargets()}copy(e,t){return super.copy(e,t),e.morphTargetInfluences!==void 0?this.morphTargetInfluences=e.morphTargetInfluences.slice():this.morphTargetInfluences=void 0,e.morphTargetDictionary!==void 0?this.morphTargetDictionary=Object.assign({},e.morphTargetDictionary):this.morphTargetDictionary=void 0,this.material=Array.isArray(e.material)?e.material.slice():e.material,this.geometry=e.geometry,this}computeLineDistances(){let e=this.geometry;if(e.index===null){let t=e.attributes.position,n=[0];for(let a=1,r=t.count;a<r;a++)Fc.fromBufferAttribute(t,a-1),Nc.fromBufferAttribute(t,a),n[a]=n[a-1],n[a]+=Fc.distanceTo(Nc);e.setAttribute("lineDistance",new en(n,1))}else Oe("Line.computeLineDistances(): Computation only possible with non-indexed BufferGeometry.");return this}intersectsFrustum(e){return e.intersectsObject(this)}raycast(e,t){let n=this.geometry,a=this.matrixWorld,r=e.params.Line.threshold,s=n.drawRange;if(n.boundingSphere===null&&n.computeBoundingSphere(),mc.copy(n.boundingSphere),mc.applyMatrix4(a),mc.radius+=r,e.ray.intersectsSphere(mc)===!1)return;_u.copy(a).invert(),Ws.copy(e.ray).applyMatrix4(_u);let o=r/a.getMaxScaleOnAxis(),c=o*o,l=this.isLineSegments?2:1,d=n.index,h=n.attributes.position;if(d!==null){let p=Math.max(0,s.start),b=Math.min(d.count,s.start+s.count);for(let g=p,u=b-1;g<u;g+=l){let m=d.getX(g),v=d.getX(g+1),M=bc(this,e,Ws,c,m,v,g);M&&t.push(M)}if(this.isLineLoop){let g=d.getX(b-1),u=d.getX(p),m=bc(this,e,Ws,c,g,u,b-1);m&&t.push(m)}}else{let p=Math.max(0,s.start),b=Math.min(h.count,s.start+s.count);for(let g=p,u=b-1;g<u;g+=l){let m=bc(this,e,Ws,c,g,g+1,g);m&&t.push(m)}if(this.isLineLoop){let g=bc(this,e,Ws,c,b-1,p,b-1);g&&t.push(g)}}}updateMorphTargets(){let t=this.geometry.morphAttributes,n=Object.keys(t);if(n.length>0){let a=t[n[0]];if(a!==void 0){this.morphTargetInfluences=[],this.morphTargetDictionary={};for(let r=0,s=a.length;r<s;r++){let o=a[r].name||String(r);this.morphTargetInfluences.push(0),this.morphTargetDictionary[o]=r}}}}};function bc(i,e,t,n,a,r,s){let o=i.geometry.attributes.position;if(Fc.fromBufferAttribute(o,a),Nc.fromBufferAttribute(o,r),t.distanceSqToSegment(Fc,Nc,Cd,Mu)>n)return;Cd.applyMatrix4(i.matrixWorld);let l=e.ray.origin.distanceTo(Cd);if(!(l<e.near||l>e.far))return{distance:l,point:Mu.clone().applyMatrix4(i.matrixWorld),index:s,face:null,faceIndex:null,barycoord:null,object:i}}var wu=new N,Su=new N,io=class extends ir{constructor(e,t){super(e,t),this.isLineSegments=!0,this.type="LineSegments"}computeLineDistances(){let e=this.geometry;if(e.index===null){let t=e.attributes.position,n=[];for(let a=0,r=t.count;a<r;a+=2)wu.fromBufferAttribute(t,a),Su.fromBufferAttribute(t,a+1),n[a]=a===0?0:n[a-1],n[a+1]=n[a]+wu.distanceTo(Su);e.setAttribute("lineDistance",new en(n,1))}else Oe("LineSegments.computeLineDistances(): Computation only possible with non-indexed BufferGeometry.");return this}},ao=class extends ir{constructor(e,t){super(e,t),this.isLineLoop=!0,this.type="LineLoop"}},rs=class extends qn{constructor(e){super(),this.isPointsMaterial=!0,this.type="PointsMaterial",this.color=new Pe(16777215),this.map=null,this.alphaMap=null,this.size=1,this.sizeAttenuation=!0,this.fog=!0,this.setValues(e)}copy(e){return super.copy(e),this.color.copy(e.color),this.map=e.map,this.alphaMap=e.alphaMap,this.size=e.size,this.sizeAttenuation=e.sizeAttenuation,this.fog=e.fog,this}},Au=new Ue,Ud=new tr,gc=new gn,xc=new N,ar=class extends Zt{constructor(e=new St,t=new rs){super(),this.isPoints=!0,this.type="Points",this.geometry=e,this.material=t,this.morphTargetDictionary=void 0,this.morphTargetInfluences=void 0,this.updateMorphTargets()}copy(e,t){return super.copy(e,t),e.morphTargetInfluences!==void 0?this.morphTargetInfluences=e.morphTargetInfluences.slice():this.morphTargetInfluences=void 0,e.morphTargetDictionary!==void 0?this.morphTargetDictionary=Object.assign({},e.morphTargetDictionary):this.morphTargetDictionary=void 0,this.material=Array.isArray(e.material)?e.material.slice():e.material,this.geometry=e.geometry,this}intersectsFrustum(e){return e.intersectsObject(this)}raycast(e,t){let n=this.geometry,a=this.matrixWorld,r=e.params.Points.threshold,s=n.drawRange;if(n.boundingSphere===null&&n.computeBoundingSphere(),gc.copy(n.boundingSphere),gc.applyMatrix4(a),gc.radius+=r,e.ray.intersectsSphere(gc)===!1)return;Au.copy(a).invert(),Ud.copy(e.ray).applyMatrix4(Au);let o=r/a.getMaxScaleOnAxis(),c=o*o,l=n.index,f=n.attributes.position;if(l!==null){let h=Math.max(0,s.start),p=Math.min(l.count,s.start+s.count);for(let b=h,g=p;b<g;b++){let u=l.getX(b);xc.fromBufferAttribute(f,u),Tu(xc,u,c,a,e,t,this)}}else{let h=Math.max(0,s.start),p=Math.min(f.count,s.start+s.count);for(let b=h,g=p;b<g;b++)xc.fromBufferAttribute(f,b),Tu(xc,b,c,a,e,t,this)}}updateMorphTargets(){let t=this.geometry.morphAttributes,n=Object.keys(t);if(n.length>0){let a=t[n[0]];if(a!==void 0){this.morphTargetInfluences=[],this.morphTargetDictionary={};for(let r=0,s=a.length;r<s;r++){let o=a[r].name||String(r);this.morphTargetInfluences.push(0),this.morphTargetDictionary[o]=r}}}}};function Tu(i,e,t,n,a,r,s){let o=Ud.distanceSqToPoint(i);if(o<t){let c=new N;Ud.closestPointToPoint(i,c),c.applyMatrix4(n);let l=a.ray.origin.distanceTo(c);if(l<a.near||l>a.far)return;r.push({distance:l,distanceToRay:Math.sqrt(o),point:c,index:e,face:null,faceIndex:null,barycoord:null,object:s})}}var ro=class extends ln{constructor(e=[],t=ga,n,a,r,s,o,c,l,d){super(e,t,n,a,r,s,o,c,l,d),this.isCubeTexture=!0,this.flipY=!1}get images(){return this.image}set images(e){this.image=e}},Ni=class extends ln{constructor(e,t,n,a,r,s,o,c,l){super(e,t,n,a,r,s,o,c,l),this.isCanvasTexture=!0,this.needsUpdate=!0}};var $n=class extends ln{constructor(e,t,n=jn,a,r,s,o=bt,c=bt,l,d=Di,f=1){if(d!==Di&&d!==Hi)throw new Error("THREE.DepthTexture: format must be either THREE.DepthFormat or THREE.DepthStencilFormat");let h={width:e,height:t,depth:f};super(h,a,r,s,o,c,d,n,l),this.isDepthTexture=!0,this.flipY=!1,this.generateMipmaps=!1,this.compareFunction=null}copy(e){return super.copy(e),this.source=new Qr(Object.assign({},e.image)),this.compareFunction=e.compareFunction,this}toJSON(e){let t=super.toJSON(e);return t.compareFunction=this.compareFunction,t}},so=class extends $n{constructor(e,t=jn,n=ga,a,r,s=bt,o=bt,c,l=Di){let d={width:e,height:e,depth:1},f=[d,d,d,d,d,d];super(e,e,t,n,a,r,s,o,c,l),this.image=f,this.isCubeDepthTexture=!0,this.isCubeTexture=!0}get images(){return this.image}set images(e){this.image=e}},oo=class extends ln{constructor(e=null){super(),this.sourceTexture=e,this.isExternalTexture=!0}copy(e){return super.copy(e),this.sourceTexture=e.sourceTexture,this}},La=class i extends St{constructor(e=1,t=1,n=1,a=1,r=1,s=1){super(),this.type="BoxGeometry",this.parameters={width:e,height:t,depth:n,widthSegments:a,heightSegments:r,depthSegments:s};let o=this;a=Math.floor(a),r=Math.floor(r),s=Math.floor(s);let c=[],l=[],d=[],f=[],h=0,p=0;b("z","y","x",-1,-1,n,t,e,s,r,0),b("z","y","x",1,-1,n,t,-e,s,r,1),b("x","z","y",1,1,e,n,t,a,s,2),b("x","z","y",1,-1,e,n,-t,a,s,3),b("x","y","z",1,-1,e,t,n,a,r,4),b("x","y","z",-1,-1,e,t,-n,a,r,5),this.setIndex(c),this.setAttribute("position",new en(l,3)),this.setAttribute("normal",new en(d,3)),this.setAttribute("uv",new en(f,2));function b(g,u,m,v,M,_,S,w,x,y,A){let T=_/x,I=S/y,k=_/2,E=S/2,L=w/2,F=x+1,z=y+1,U=0,V=0,G=new N;for(let q=0;q<z;q++){let te=q*I-E;for(let ie=0;ie<F;ie++){let Le=ie*T-k;G[g]=Le*v,G[u]=te*M,G[m]=L,l.push(G.x,G.y,G.z),G[g]=0,G[u]=0,G[m]=w>0?1:-1,d.push(G.x,G.y,G.z),f.push(ie/x),f.push(1-q/y),U+=1}}for(let q=0;q<y;q++)for(let te=0;te<x;te++){let ie=h+te+F*q,Le=h+te+F*(q+1),K=h+(te+1)+F*(q+1),ce=h+(te+1)+F*q;c.push(ie,Le,ce),c.push(Le,K,ce),V+=6}o.addGroup(p,V,A),p+=V,h+=U}}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new i(e.width,e.height,e.depth,e.widthSegments,e.heightSegments,e.depthSegments)}};var Gn=class i extends St{constructor(e=1,t=1,n=1,a=1){super(),this.type="PlaneGeometry",this.parameters={width:e,height:t,widthSegments:n,heightSegments:a};let r=e/2,s=t/2,o=Math.floor(n),c=Math.floor(a),l=o+1,d=c+1,f=e/o,h=t/c,p=[],b=[],g=[],u=[];for(let m=0;m<d;m++){let v=m*h-s;for(let M=0;M<l;M++){let _=M*f-r;b.push(_,-v,0),g.push(0,0,1),u.push(M/o),u.push(1-m/c)}}for(let m=0;m<c;m++)for(let v=0;v<o;v++){let M=v+l*m,_=v+l*(m+1),S=v+1+l*(m+1),w=v+1+l*m;p.push(M,_,w),p.push(_,S,w)}this.setIndex(p),this.setAttribute("position",new en(b,3)),this.setAttribute("normal",new en(g,3)),this.setAttribute("uv",new en(u,2))}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new i(e.width,e.height,e.widthSegments,e.heightSegments)}};var co=class i extends St{constructor(e=1,t=32,n=16,a=0,r=Math.PI*2,s=0,o=Math.PI){super(),this.type="SphereGeometry",this.parameters={radius:e,widthSegments:t,heightSegments:n,phiStart:a,phiLength:r,thetaStart:s,thetaLength:o},t=Math.max(3,Math.floor(t)),n=Math.max(2,Math.floor(n));let c=Math.min(s+o,Math.PI),l=0,d=[],f=new N,h=new N,p=[],b=[],g=[],u=[];for(let m=0;m<=n;m++){let v=[],M=m/n,_=s+M*o,S=e*Math.cos(_),w=Math.sqrt(e*e-S*S),x=0;m===0&&s===0?x=.5/t:m===n&&c===Math.PI&&(x=-.5/t);for(let y=0;y<=t;y++){let A=y/t,T=a+A*r;f.x=-w*Math.cos(T),f.y=S,f.z=w*Math.sin(T),b.push(f.x,f.y,f.z),h.copy(f).normalize(),g.push(h.x,h.y,h.z),u.push(A+x,1-M),v.push(l++)}d.push(v)}for(let m=0;m<n;m++)for(let v=0;v<t;v++){let M=d[m][v+1],_=d[m][v],S=d[m+1][v],w=d[m+1][v+1];(m!==0||s>0)&&p.push(M,_,w),(m!==n-1||c<Math.PI)&&p.push(_,S,w)}this.setIndex(p),this.setAttribute("position",new en(b,3)),this.setAttribute("normal",new en(g,3)),this.setAttribute("uv",new en(u,2))}copy(e){return super.copy(e),this.parameters=Object.assign({},e.parameters),this}static fromJSON(e){return new i(e.radius,e.widthSegments,e.heightSegments,e.phiStart,e.phiLength,e.thetaStart,e.thetaLength)}};function fr(i){let e={};for(let t in i){e[t]={};for(let n in i[t]){let a=i[t][n];if(Eu(a))a.isRenderTargetTexture?(Oe("UniformsUtils: Textures of render targets cannot be cloned via cloneUniforms() or mergeUniforms()."),e[t][n]=null):e[t][n]=a.clone();else if(Array.isArray(a))if(Eu(a[0])){let r=[];for(let s=0,o=a.length;s<o;s++)r[s]=a[s].clone();e[t][n]=r}else e[t][n]=a.slice();else e[t][n]=a}}return e}function Ln(i){let e={};for(let t=0;t<i.length;t++){let n=fr(i[t]);for(let a in n)e[a]=n[a]}return e}function Eu(i){return i&&(i.isColor||i.isMatrix3||i.isMatrix4||i.isVector2||i.isVector3||i.isVector4||i.isTexture||i.isQuaternion)}function h1(i){let e=[];for(let t=0;t<i.length;t++)e.push(i[t].clone());return e}function xh(i){let e=i.getRenderTarget();return e===null?i.outputColorSpace:e.isXRRenderTarget===!0?e.texture.colorSpace:rt.workingColorSpace}var ji={clone:fr,merge:Ln},f1=`void main() {
	gl_Position = projectionMatrix * modelViewMatrix * vec4( position, 1.0 );
}`,u1=`void main() {
	gl_FragColor = vec4( 1.0, 0.0, 0.0, 1.0 );
}`,Pt=class extends qn{constructor(e){super(),this.isShaderMaterial=!0,this.type="ShaderMaterial",this.defines={},this.uniforms={},this.uniformsGroups=[],this.vertexShader=f1,this.fragmentShader=u1,this.linewidth=1,this.wireframe=!1,this.wireframeLinewidth=1,this.fog=!1,this.lights=!1,this.clipping=!1,this.forceSinglePass=!0,this.extensions={clipCullDistance:!1,multiDraw:!1},this.defaultAttributeValues={color:[1,1,1],uv:[0,0],uv1:[0,0]},this.index0AttributeName=void 0,this.uniformsNeedUpdate=!1,this.glslVersion=null,e!==void 0&&this.setValues(e)}copy(e){return super.copy(e),this.fragmentShader=e.fragmentShader,this.vertexShader=e.vertexShader,this.uniforms=fr(e.uniforms),this.uniformsGroups=h1(e.uniformsGroups),this.defines=Object.assign({},e.defines),this.linewidth=e.linewidth,this.wireframe=e.wireframe,this.wireframeLinewidth=e.wireframeLinewidth,this.fog=e.fog,this.lights=e.lights,this.clipping=e.clipping,this.extensions=Object.assign({},e.extensions),this.glslVersion=e.glslVersion,this.defaultAttributeValues=Object.assign({},e.defaultAttributeValues),this.index0AttributeName=e.index0AttributeName,this.uniformsNeedUpdate=e.uniformsNeedUpdate,this}toJSON(e){let t=super.toJSON(e);t.glslVersion=this.glslVersion,t.uniforms={};for(let a in this.uniforms){let s=this.uniforms[a].value;s&&s.isTexture?t.uniforms[a]={type:"t",value:s.toJSON(e).uuid}:s&&s.isColor?t.uniforms[a]={type:"c",value:s.getHex()}:s&&s.isVector2?t.uniforms[a]={type:"v2",value:s.toArray()}:s&&s.isVector3?t.uniforms[a]={type:"v3",value:s.toArray()}:s&&s.isVector4?t.uniforms[a]={type:"v4",value:s.toArray()}:s&&s.isMatrix3?t.uniforms[a]={type:"m3",value:s.toArray()}:s&&s.isMatrix4?t.uniforms[a]={type:"m4",value:s.toArray()}:t.uniforms[a]={value:s}}Object.keys(this.defines).length>0&&(t.defines=this.defines),t.vertexShader=this.vertexShader,t.fragmentShader=this.fragmentShader,t.lights=this.lights,t.clipping=this.clipping;let n={};for(let a in this.extensions)this.extensions[a]===!0&&(n[a]=!0);return Object.keys(n).length>0&&(t.extensions=n),t}fromJSON(e,t){if(super.fromJSON(e,t),e.uniforms!==void 0)for(let n in e.uniforms){let a=e.uniforms[n];switch(this.uniforms[n]={},a.type){case"t":this.uniforms[n].value=t[a.value]||null;break;case"c":this.uniforms[n].value=new Pe().setHex(a.value);break;case"v2":this.uniforms[n].value=new Be().fromArray(a.value);break;case"v3":this.uniforms[n].value=new N().fromArray(a.value);break;case"v4":this.uniforms[n].value=new je().fromArray(a.value);break;case"m3":this.uniforms[n].value=new Xe().fromArray(a.value);break;case"m4":this.uniforms[n].value=new Ue().fromArray(a.value);break;default:this.uniforms[n].value=a.value}}if(e.defines!==void 0&&(this.defines=e.defines),e.vertexShader!==void 0&&(this.vertexShader=e.vertexShader),e.fragmentShader!==void 0&&(this.fragmentShader=e.fragmentShader),e.glslVersion!==void 0&&(this.glslVersion=e.glslVersion),e.extensions!==void 0)for(let n in e.extensions)this.extensions[n]=e.extensions[n];return e.lights!==void 0&&(this.lights=e.lights),e.clipping!==void 0&&(this.clipping=e.clipping),this}},Uc=class extends Pt{constructor(e){super(e),this.isRawShaderMaterial=!0,this.type="RawShaderMaterial"}},xn=class extends qn{constructor(e){super(),this.isMeshStandardMaterial=!0,this.type="MeshStandardMaterial",this.defines={STANDARD:""},this.color=new Pe(16777215),this.roughness=1,this.metalness=0,this.map=null,this.lightMap=null,this.lightMapIntensity=1,this.aoMap=null,this.aoMapIntensity=1,this.emissive=new Pe(0),this.emissiveIntensity=1,this.emissiveMap=null,this.bumpMap=null,this.bumpScale=1,this.normalMap=null,this.normalMapType=kl,this.normalScale=new Be(1,1),this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.roughnessMap=null,this.metalnessMap=null,this.alphaMap=null,this.envMap=null,this.envMapRotation=new sa,this.envMapIntensity=1,this.wireframe=!1,this.wireframeLinewidth=1,this.wireframeLinecap="round",this.wireframeLinejoin="round",this.flatShading=!1,this.fog=!0,this.setValues(e)}copy(e){return super.copy(e),this.defines={STANDARD:""},this.color.copy(e.color),this.roughness=e.roughness,this.metalness=e.metalness,this.map=e.map,this.lightMap=e.lightMap,this.lightMapIntensity=e.lightMapIntensity,this.aoMap=e.aoMap,this.aoMapIntensity=e.aoMapIntensity,this.emissive.copy(e.emissive),this.emissiveMap=e.emissiveMap,this.emissiveIntensity=e.emissiveIntensity,this.bumpMap=e.bumpMap,this.bumpScale=e.bumpScale,this.normalMap=e.normalMap,this.normalMapType=e.normalMapType,this.normalScale.copy(e.normalScale),this.displacementMap=e.displacementMap,this.displacementScale=e.displacementScale,this.displacementBias=e.displacementBias,this.roughnessMap=e.roughnessMap,this.metalnessMap=e.metalnessMap,this.alphaMap=e.alphaMap,this.envMap=e.envMap,this.envMapRotation.copy(e.envMapRotation),this.envMapIntensity=e.envMapIntensity,this.wireframe=e.wireframe,this.wireframeLinewidth=e.wireframeLinewidth,this.wireframeLinecap=e.wireframeLinecap,this.wireframeLinejoin=e.wireframeLinejoin,this.flatShading=e.flatShading,this.fog=e.fog,this}},Vn=class extends xn{constructor(e){super(),this.isMeshPhysicalMaterial=!0,this.defines={STANDARD:"",PHYSICAL:""},this.type="MeshPhysicalMaterial",this.anisotropyRotation=0,this.anisotropyMap=null,this.clearcoatMap=null,this.clearcoatRoughness=0,this.clearcoatRoughnessMap=null,this.clearcoatNormalScale=new Be(1,1),this.clearcoatNormalMap=null,this.diffuseRoughnessMap=null,this.ior=1.5,this.iridescenceMap=null,this.iridescenceIOR=1.3,this.iridescenceThicknessMinimum=100,this.iridescenceThicknessMaximum=400,this.iridescenceThicknessMap=null,this.sheenColor=new Pe(0),this.sheenColorMap=null,this.sheenRoughness=1,this.sheenRoughnessMap=null,this.transmissionMap=null,this.thickness=0,this.thicknessMap=null,this.attenuationDistance=1/0,this.attenuationColor=new Pe(1,1,1),this.specularIntensity=1,this.specularIntensityMap=null,this.specularColor=new Pe(1,1,1),this.specularColorMap=null,this._anisotropy=0,this._clearcoat=0,this._diffuseRoughness=0,this._dispersion=0,this._iridescence=0,this._retroreflectivity=0,this._sheen=0,this._transmission=0,this.setValues(e)}get anisotropy(){return this._anisotropy}set anisotropy(e){this._anisotropy>0!=e>0&&this.version++,this._anisotropy=e}get clearcoat(){return this._clearcoat}set clearcoat(e){this._clearcoat>0!=e>0&&this.version++,this._clearcoat=e}get diffuseRoughness(){return this._diffuseRoughness}set diffuseRoughness(e){this._diffuseRoughness>0!=e>0&&this.version++,this._diffuseRoughness=e}get iridescence(){return this._iridescence}set iridescence(e){this._iridescence>0!=e>0&&this.version++,this._iridescence=e}get dispersion(){return this._dispersion}set dispersion(e){this._dispersion>0!=e>0&&this.version++,this._dispersion=e}get reflectivity(){return lt(2.5*(this.ior-1)/(this.ior+1),0,1)}set reflectivity(e){this.ior=(1+.4*e)/(1-.4*e)}get retroreflectivity(){return this._retroreflectivity}set retroreflectivity(e){this._retroreflectivity>0!=e>0&&this.version++,this._retroreflectivity=e}get sheen(){return this._sheen}set sheen(e){this._sheen>0!=e>0&&this.version++,this._sheen=e}get transmission(){return this._transmission}set transmission(e){this._transmission>0!=e>0&&this.version++,this._transmission=e}get iridescenceThicknessRange(){return ri('MeshPhysicalMaterial: The "iridescenceThicknessRange" property has been replaced by "iridescenceThicknessMinimum" and "iridescenceThicknessMaximum".'),[this.iridescenceThicknessMinimum,this.iridescenceThicknessMaximum]}set iridescenceThicknessRange(e){ri('MeshPhysicalMaterial: The "iridescenceThicknessRange" property has been replaced by "iridescenceThicknessMinimum" and "iridescenceThicknessMaximum".'),this.iridescenceThicknessMinimum=e[0],this.iridescenceThicknessMaximum=e[1]}copy(e){return super.copy(e),this.defines={STANDARD:"",PHYSICAL:""},this.anisotropy=e.anisotropy,this.anisotropyRotation=e.anisotropyRotation,this.anisotropyMap=e.anisotropyMap,this.clearcoat=e.clearcoat,this.clearcoatMap=e.clearcoatMap,this.clearcoatRoughness=e.clearcoatRoughness,this.clearcoatRoughnessMap=e.clearcoatRoughnessMap,this.clearcoatNormalMap=e.clearcoatNormalMap,this.clearcoatNormalScale.copy(e.clearcoatNormalScale),this.diffuseRoughness=e.diffuseRoughness,this.diffuseRoughnessMap=e.diffuseRoughnessMap,this.dispersion=e.dispersion,this.ior=e.ior,this.iridescence=e.iridescence,this.iridescenceMap=e.iridescenceMap,this.iridescenceIOR=e.iridescenceIOR,this.iridescenceThicknessMinimum=e.iridescenceThicknessMinimum,this.iridescenceThicknessMaximum=e.iridescenceThicknessMaximum,this.iridescenceThicknessMap=e.iridescenceThicknessMap,this.retroreflectivity=e.retroreflectivity,this.sheen=e.sheen,this.sheenColor.copy(e.sheenColor),this.sheenColorMap=e.sheenColorMap,this.sheenRoughness=e.sheenRoughness,this.sheenRoughnessMap=e.sheenRoughnessMap,this.transmission=e.transmission,this.transmissionMap=e.transmissionMap,this.thickness=e.thickness,this.thicknessMap=e.thicknessMap,this.attenuationDistance=e.attenuationDistance,this.attenuationColor.copy(e.attenuationColor),this.specularIntensity=e.specularIntensity,this.specularIntensityMap=e.specularIntensityMap,this.specularColor.copy(e.specularColor),this.specularColorMap=e.specularColorMap,this}};var ss=class extends qn{constructor(e){super(),this.isMeshDepthMaterial=!0,this.type="MeshDepthMaterial",this.depthPacking=rp,this.map=null,this.alphaMap=null,this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.wireframe=!1,this.wireframeLinewidth=1,this.setValues(e)}copy(e){return super.copy(e),this.depthPacking=e.depthPacking,this.map=e.map,this.alphaMap=e.alphaMap,this.displacementMap=e.displacementMap,this.displacementScale=e.displacementScale,this.displacementBias=e.displacementBias,this.wireframe=e.wireframe,this.wireframeLinewidth=e.wireframeLinewidth,this}},Oc=class extends qn{constructor(e){super(),this.isMeshDistanceMaterial=!0,this.type="MeshDistanceMaterial",this.map=null,this.alphaMap=null,this.displacementMap=null,this.displacementScale=1,this.displacementBias=0,this.setValues(e)}copy(e){return super.copy(e),this.map=e.map,this.alphaMap=e.alphaMap,this.displacementMap=e.displacementMap,this.displacementScale=e.displacementScale,this.displacementBias=e.displacementBias,this}};function ka(i,e){return!i||i.constructor===e?i:typeof e.BYTES_PER_ELEMENT=="number"?new e(i):Array.prototype.slice.call(i)}function qs(i){return i!==void 0&&i.inTangents!==void 0&&i.outTangents!==void 0}function p1(i){function e(a,r){return i[a]-i[r]}let t=i.length,n=new Array(t);for(let a=0;a!==t;++a)n[a]=a;return n.sort(e),n}function Ru(i,e,t){let n=i.length,a=new i.constructor(n);for(let r=0,s=0;s!==n;++r){let o=t[r]*e;for(let c=0;c!==e;++c)a[s++]=i[o+c]}return a}function m1(i,e,t,n){let a=1,r=i[0];for(;r!==void 0&&r[n]===void 0;)r=i[a++];if(r===void 0)return;let s=r[n];if(s!==void 0)if(Array.isArray(s))do s=r[n],s!==void 0&&(e.push(r.time),t.push(...s)),r=i[a++];while(r!==void 0);else if(s.toArray!==void 0)do s=r[n],s!==void 0&&(e.push(r.time),s.toArray(t,t.length)),r=i[a++];while(r!==void 0);else do s=r[n],s!==void 0&&(e.push(r.time),t.push(s)),r=i[a++];while(r!==void 0)}var Ui=class{constructor(e,t,n,a){this.parameterPositions=e,this._cachedIndex=0,this.resultBuffer=a!==void 0?a:new t.constructor(n),this.sampleValues=t,this.valueSize=n,this.settings=null,this.DefaultSettings_={}}evaluate(e){let t=this.parameterPositions,n=this._cachedIndex,a=t[n],r=t[n-1];n:{e:{let s;t:{i:if(!(e<a)){for(let o=n+2;;){if(a===void 0){if(e<r)break i;return n=t.length,this._cachedIndex=n,this.copySampleValue_(n-1)}if(n===o)break;if(r=a,a=t[++n],e<a)break e}s=t.length;break t}if(!(e>=r)){let o=t[1];e<o&&(n=2,r=o);for(let c=n-2;;){if(r===void 0)return this._cachedIndex=0,this.copySampleValue_(0);if(n===c)break;if(a=r,r=t[--n-1],e>=r)break e}s=n,n=0;break t}break n}for(;n<s;){let o=n+s>>>1;e<t[o]?s=o:n=o+1}if(a=t[n],r=t[n-1],r===void 0)return this._cachedIndex=0,this.copySampleValue_(0);if(a===void 0)return n=t.length,this._cachedIndex=n,this.copySampleValue_(n-1)}this._cachedIndex=n,this.intervalChanged_(n,r,a)}return this.interpolate_(n,r,e,a)}getSettings_(){return this.settings||this.DefaultSettings_}copySampleValue_(e){let t=this.resultBuffer,n=this.sampleValues,a=this.valueSize,r=e*a;for(let s=0;s!==a;++s)t[s]=n[r+s];return t}interpolate_(){throw new Error("THREE.Interpolant: Call to abstract method.")}intervalChanged_(){}},Bc=class extends Ui{constructor(e,t,n,a){super(e,t,n,a),this._weightPrev=-0,this._offsetPrev=-0,this._weightNext=-0,this._offsetNext=-0,this.DefaultSettings_={endingStart:Dd,endingEnd:Dd}}intervalChanged_(e,t,n){let a=this.parameterPositions,r=e-2,s=e+1,o=a[r],c=a[s];if(o===void 0)switch(this.getSettings_().endingStart){case Fd:r=e,o=2*t-n;break;case Nd:r=a.length-2,o=t+a[r]-a[r+1];break;default:r=e,o=n}if(c===void 0)switch(this.getSettings_().endingEnd){case Fd:s=e,c=2*n-t;break;case Nd:s=1,c=n+a[1]-a[0];break;default:s=e-1,c=t}let l=(n-t)*.5,d=this.valueSize;this._weightPrev=l/(t-o),this._weightNext=l/(c-n),this._offsetPrev=r*d,this._offsetNext=s*d}interpolate_(e,t,n,a){let r=this.resultBuffer,s=this.sampleValues,o=this.valueSize,c=e*o,l=c-o,d=this._offsetPrev,f=this._offsetNext,h=this._weightPrev,p=this._weightNext,b=(n-t)/(a-t),g=b*b,u=g*b,m=-h*u+2*h*g-h*b,v=(1+h)*u+(-1.5-2*h)*g+(-.5+h)*b+1,M=(-1-p)*u+(1.5+p)*g+.5*b,_=p*u-p*g;for(let S=0;S!==o;++S)r[S]=m*s[d+S]+v*s[l+S]+M*s[c+S]+_*s[f+S];return r}},zc=class extends Ui{constructor(e,t,n,a){super(e,t,n,a)}interpolate_(e,t,n,a){let r=this.resultBuffer,s=this.sampleValues,o=this.valueSize,c=e*o,l=c-o,d=(n-t)/(a-t),f=1-d;for(let h=0;h!==o;++h)r[h]=s[l+h]*f+s[c+h]*d;return r}},Hc=class extends Ui{constructor(e,t,n,a){super(e,t,n,a)}interpolate_(e){return this.copySampleValue_(e-1)}},Gc=class extends Ui{interpolate_(e,t,n,a){let r=this.resultBuffer,s=this.sampleValues,o=this.valueSize,c=e*o,l=c-o,d=this.inTangents,f=this.outTangents;if(!d||!f){let b=(n-t)/(a-t),g=1-b;for(let u=0;u!==o;++u)r[u]=s[l+u]*g+s[c+u]*b;return r}let h=o*2,p=e-1;for(let b=0;b!==o;++b){let g=s[l+b],u=s[c+b],m=p*h+b*2,v=f[m],M=f[m+1],_=e*h+b*2,S=d[_],w=d[_+1],x=g1(n,t,v,S,a);r[b]=xp(x,g,M,w,u)}return r}};function xp(i,e,t,n,a){let r=1-i;return r*r*r*e+3*r*r*i*t+3*r*i*i*n+i*i*i*a}function b1(i,e,t,n,a){let r=1-i;return 3*r*r*(t-e)+6*r*i*(n-t)+3*i*i*(a-n)}function g1(i,e,t,n,a){let r=(i-e)/(a-e);for(let s=0;s<8;s++){let o=xp(r,e,t,n,a)-i;if(Math.abs(o)<1e-10)break;let c=b1(r,e,t,n,a);if(Math.abs(c)<1e-10)break;r=Math.max(0,Math.min(1,r-o/c))}return r}var Kn=class{constructor(e,t,n,a){if(e===void 0)throw new Error("THREE.KeyframeTrack: track name is undefined");if(t===void 0||t.length===0)throw new Error("THREE.KeyframeTrack: no keyframes in track named "+e);this.name=e,this.times=ka(t,this.TimeBufferType),this.values=ka(n,this.ValueBufferType),this.setInterpolation(a||this.DefaultInterpolation)}static toJSON(e){let t=e.constructor,n;if(t.toJSON!==this.toJSON)n=t.toJSON(e);else{n={name:e.name,times:ka(e.times,Array),values:ka(e.values,Array)};let a=e.getInterpolation();a!==e.DefaultInterpolation&&(n.interpolation=a),qs(e.settings)&&(n.settings={inTangents:ka(e.settings.inTangents,Array),outTangents:ka(e.settings.outTangents,Array)})}return n.type=e.ValueTypeName,n}InterpolantFactoryMethodDiscrete(e){return new Hc(this.times,this.values,this.getValueSize(),e)}InterpolantFactoryMethodLinear(e){return new zc(this.times,this.values,this.getValueSize(),e)}InterpolantFactoryMethodSmooth(e){return new Bc(this.times,this.values,this.getValueSize(),e)}InterpolantFactoryMethodBezier(e){let t=new Gc(this.times,this.values,this.getValueSize(),e);return this.settings&&(t.inTangents=this.settings.inTangents,t.outTangents=this.settings.outTangents),t}setInterpolation(e){let t;switch(e){case Qa:t=this.InterpolantFactoryMethodDiscrete;break;case $a:t=this.InterpolantFactoryMethodLinear;break;case Mc:t=this.InterpolantFactoryMethodSmooth;break;case Ld:t=this.InterpolantFactoryMethodBezier;break}if(t===void 0){let n="unsupported interpolation for "+this.ValueTypeName+" keyframe track named "+this.name;if(this.createInterpolant===void 0)if(e!==this.DefaultInterpolation)this.setInterpolation(this.DefaultInterpolation);else throw new Error(n);return Oe("KeyframeTrack:",n),this}return this.createInterpolant=t,this}getInterpolation(){switch(this.createInterpolant){case this.InterpolantFactoryMethodDiscrete:return Qa;case this.InterpolantFactoryMethodLinear:return $a;case this.InterpolantFactoryMethodSmooth:return Mc;case this.InterpolantFactoryMethodBezier:return Ld}}getValueSize(){return this.values.length/this.times.length}shift(e){if(e!==0){let t=this.times;for(let n=0,a=t.length;n!==a;++n)t[n]+=e;qs(this.settings)&&(Cu(this.settings.inTangents,e),Cu(this.settings.outTangents,e))}return this}scale(e){if(e!==1){let t=this.times;for(let n=0,a=t.length;n!==a;++n)t[n]*=e;qs(this.settings)&&(Iu(this.settings.inTangents,e),Iu(this.settings.outTangents,e))}return this}trim(e,t){let n=this.times,a=n.length,r=0,s=a-1;for(;r!==a&&n[r]<e;)++r;for(;s!==-1&&n[s]>t;)--s;if(++s,r!==0||s!==a){r>=s&&(s=Math.max(s,1),r=s-1);let o=this.getValueSize();this.times=n.slice(r,s),this.values=this.values.slice(r*o,s*o)}return this}validate(){let e=!0,t=this.getValueSize();t-Math.floor(t)!==0&&(Je("KeyframeTrack: Invalid value size in track.",this),e=!1);let n=this.times,a=this.values,r=n.length;r===0&&(Je("KeyframeTrack: Track is empty.",this),e=!1);let s=null;for(let o=0;o!==r;o++){let c=n[o];if(typeof c=="number"&&isNaN(c)){Je("KeyframeTrack: Time is not a valid number.",this,o,c),e=!1;break}if(s!==null&&s>c){Je("KeyframeTrack: Out of order keys.",this,o,c,s),e=!1;break}s=c}if(a!==void 0&&Rg(a))for(let o=0,c=a.length;o!==c;++o){let l=a[o];if(isNaN(l)){Je("KeyframeTrack: Value is not a valid number.",this,o,l),e=!1;break}}return e}optimize(){let e=this.times.slice(),t=this.values.slice(),n=this.getValueSize(),a=this.getInterpolation()===Mc,r=e.length-1,s=1;for(let o=1;o<r;++o){let c=!1,l=e[o],d=e[o+1];if(l!==d&&(o!==1||l!==e[0]))if(a)c=!0;else{let f=o*n,h=f-n,p=f+n;for(let b=0;b!==n;++b){let g=t[f+b];if(g!==t[h+b]||g!==t[p+b]){c=!0;break}}}if(c){if(o!==s){e[s]=e[o];let f=o*n,h=s*n;for(let p=0;p!==n;++p)t[h+p]=t[f+p]}++s}}if(r>0){e[s]=e[r];for(let o=r*n,c=s*n,l=0;l!==n;++l)t[c+l]=t[o+l];++s}return s!==e.length?(this.times=e.slice(0,s),this.values=t.slice(0,s*n)):(this.times=e,this.values=t),this}clone(){let e=this.times.slice(),t=this.values.slice(),n=this.constructor,a=new n(this.name,e,t);return a.createInterpolant=this.createInterpolant,qs(this.settings)&&(a.settings={inTangents:this.settings.inTangents.slice(),outTangents:this.settings.outTangents.slice()}),a}};function Cu(i,e){for(let t=0,n=i.length;t!==n;t+=2)i[t]+=e}function Iu(i,e){for(let t=0,n=i.length;t!==n;t+=2)i[t]*=e}Kn.prototype.ValueTypeName="";Kn.prototype.TimeBufferType=Float32Array;Kn.prototype.ValueBufferType=Float32Array;Kn.prototype.DefaultInterpolation=$a;var la=class extends Kn{constructor(e,t,n){super(e,t,n)}};la.prototype.ValueTypeName="bool";la.prototype.ValueBufferType=Array;la.prototype.DefaultInterpolation=Qa;la.prototype.InterpolantFactoryMethodLinear=void 0;la.prototype.InterpolantFactoryMethodSmooth=void 0;var lo=class extends Kn{constructor(e,t,n,a){super(e,t,n,a)}};lo.prototype.ValueTypeName="color";var da=class extends Kn{constructor(e,t,n,a){super(e,t,n,a)}};da.prototype.ValueTypeName="number";var Vc=class extends Ui{constructor(e,t,n,a){super(e,t,n,a)}interpolate_(e,t,n,a){let r=this.resultBuffer,s=this.sampleValues,o=this.valueSize,c=(n-t)/(a-t),l=e*o;for(let d=l+o;l!==d;l+=4)zn.slerpFlat(r,0,s,l-o,s,l,c);return r}},ha=class extends Kn{constructor(e,t,n,a){super(e,t,n,a)}InterpolantFactoryMethodLinear(e){return new Vc(this.times,this.values,this.getValueSize(),e)}};ha.prototype.ValueTypeName="quaternion";ha.prototype.InterpolantFactoryMethodSmooth=void 0;var fa=class extends Kn{constructor(e,t,n){super(e,t,n)}};fa.prototype.ValueTypeName="string";fa.prototype.ValueBufferType=Array;fa.prototype.DefaultInterpolation=Qa;fa.prototype.InterpolantFactoryMethodLinear=void 0;fa.prototype.InterpolantFactoryMethodSmooth=void 0;var Da=class extends Kn{constructor(e,t,n,a){super(e,t,n,a)}};Da.prototype.ValueTypeName="vector";var ho=class{constructor(e="",t=-1,n=[],a=ap){this.name=e,this.tracks=n,this.duration=t,this.blendMode=a,this.uuid=Vi(),this.userData={},this.duration<0&&this.resetDuration()}static parse(e){let t=[],n=e.tracks,a=1/(e.fps||1);for(let s=0,o=n.length;s!==o;++s)t.push(v1(n[s]).scale(a));let r=new this(e.name,e.duration,t,e.blendMode);return r.uuid=e.uuid,r.userData=JSON.parse(e.userData||"{}"),r}static toJSON(e){let t=[],n=e.tracks,a={name:e.name,duration:e.duration,tracks:t,uuid:e.uuid,blendMode:e.blendMode,userData:JSON.stringify(e.userData)};for(let r=0,s=n.length;r!==s;++r)t.push(Kn.toJSON(n[r]));return a}static CreateFromMorphTargetSequence(e,t,n,a){let r=t.length,s=[];for(let o=0;o<r;o++){let c=[],l=[];c.push((o+r-1)%r,o,(o+1)%r),l.push(0,1,0);let d=p1(c);c=Ru(c,1,d),l=Ru(l,1,d),!a&&c[0]===0&&(c.push(r),l.push(l[0])),s.push(new da(".morphTargetInfluences["+t[o].name+"]",c,l).scale(1/n))}return new this(e,-1,s)}static findByName(e,t){let n=e;if(!Array.isArray(e)){let a=e;n=a.geometry&&a.geometry.animations||a.animations}for(let a=0;a<n.length;a++)if(n[a].name===t)return n[a];return null}static CreateClipsFromMorphTargetSequences(e,t,n){let a={},r=/^([\w-]*?)([\d]+)$/;for(let o=0,c=e.length;o<c;o++){let l=e[o],d=l.name.match(r);if(d&&d.length>1){let f=d[1],h=a[f];h||(a[f]=h=[]),h.push(l)}}let s=[];for(let o in a)s.push(this.CreateFromMorphTargetSequence(o,a[o],t,n));return s}resetDuration(){let e=this.tracks,t=0;for(let n=0,a=e.length;n!==a;++n){let r=this.tracks[n];t=Math.max(t,r.times[r.times.length-1])}return this.duration=t,this}trim(){for(let e=0;e<this.tracks.length;e++)this.tracks[e].trim(0,this.duration);return this}validate(){let e=!0;for(let t=0;t<this.tracks.length;t++)e=e&&this.tracks[t].validate();return e}optimize(){for(let e=0;e<this.tracks.length;e++)this.tracks[e].optimize();return this}clone(){let e=[];for(let n=0;n<this.tracks.length;n++)e.push(this.tracks[n].clone());let t=new this.constructor(this.name,this.duration,e,this.blendMode);return t.userData=JSON.parse(JSON.stringify(this.userData)),t}toJSON(){return this.constructor.toJSON(this)}};function x1(i){switch(i.toLowerCase()){case"scalar":case"double":case"float":case"number":case"integer":return da;case"vector":case"vector2":case"vector3":case"vector4":return Da;case"color":return lo;case"quaternion":return ha;case"bool":case"boolean":return la;case"string":return fa}throw new Error("THREE.KeyframeTrack: Unsupported typeName: "+i)}function v1(i){if(i.type===void 0)throw new Error("THREE.KeyframeTrack: track type undefined, can not parse");let e=x1(i.type);if(i.times===void 0){let n=[],a=[];m1(i.keys,n,a,"value"),i.times=n,i.values=a}let t;return e.parse!==void 0?t=e.parse(i):t=new e(i.name,i.times,i.values,i.interpolation),qs(i.settings)&&(t.settings={inTangents:ka(i.settings.inTangents,Float32Array),outTangents:ka(i.settings.outTangents,Float32Array)}),t}var Li={enabled:!1,files:{},add:function(i,e){this.enabled!==!1&&(ku(i)||(this.files[i]=e))},get:function(i){if(this.enabled!==!1&&!ku(i))return this.files[i]},remove:function(i){delete this.files[i]},clear:function(){this.files={}}};function ku(i){try{let e=i.slice(i.indexOf(":")+1);return new URL(e).protocol==="blob:"}catch{return!1}}var jc=class{constructor(e,t,n){let a=this,r=!1,s=0,o=0,c,l=[];this.onStart=void 0,this.onLoad=e,this.onProgress=t,this.onError=n,this._abortController=null,this.itemStart=function(d){o++,r===!1&&a.onStart!==void 0&&a.onStart(d,s,o),r=!0},this.itemEnd=function(d){s++,a.onProgress!==void 0&&a.onProgress(d,s,o),s===o&&(r=!1,a.onLoad!==void 0&&a.onLoad())},this.itemError=function(d){a.onError!==void 0&&a.onError(d)},this.resolveURL=function(d){return d=d.normalize("NFC"),c?c(d):d},this.setURLModifier=function(d){return c=d,this},this.addHandler=function(d,f){return l.push(d,f),this},this.removeHandler=function(d){let f=l.indexOf(d);return f!==-1&&l.splice(f,2),this},this.getHandler=function(d){for(let f=0,h=l.length;f<h;f+=2){let p=l[f],b=l[f+1];if(p.global&&(p.lastIndex=0),p.test(d))return b}return null},this.abort=function(){return this.abortController.abort(),this._abortController=null,this}}get abortController(){return this._abortController||(this._abortController=new AbortController),this._abortController}},vp=new jc,Oi=class{constructor(e){this.manager=e!==void 0?e:vp,this.crossOrigin="anonymous",this.withCredentials=!1,this.path="",this.resourcePath="",this.requestHeader={},this.priority="auto",this.cache="default",typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("observe",{detail:this}))}load(){}loadAsync(e,t){let n=this;return new Promise(function(a,r){n.load(e,a,t,r)})}parse(){}setCrossOrigin(e){return this.crossOrigin=e,this}setWithCredentials(e){return this.withCredentials=e,this}setPath(e){return this.path=e,this}setResourcePath(e){return this.resourcePath=e,this}setRequestHeader(e){return this.requestHeader=e,this}setPriority(e){return this.priority=e,this}setCache(e){return this.cache=e,this}abort(){return this}};Oi.DEFAULT_MATERIAL_NAME="__DEFAULT";var aa={},Od=class extends Error{constructor(e,t){super(e),this.response=t}},os=class extends Oi{constructor(e){super(e),this.mimeType="",this.responseType="",this._abortController=new AbortController}load(e,t,n,a){e===void 0&&(e=""),this.path!==void 0&&(e=this.path+e),e=this.manager.resolveURL(e);let r=Li.get(`file:${e}`);if(r!==void 0){this.manager.itemStart(e),setTimeout(()=>{t&&t(r),this.manager.itemEnd(e)},0);return}if(aa[e]!==void 0){aa[e].push({onLoad:t,onProgress:n,onError:a});return}aa[e]=[],aa[e].push({onLoad:t,onProgress:n,onError:a});let s=new Request(e,{headers:new Headers(this.requestHeader),credentials:this.withCredentials?"include":"same-origin",priority:this.priority,cache:this.cache,signal:typeof AbortSignal.any=="function"?AbortSignal.any([this._abortController.signal,this.manager.abortController.signal]):this._abortController.signal}),o=this.mimeType,c=this.responseType;fetch(s).then(l=>{if(l.status===200||l.status===0){if(l.status===0&&Oe("FileLoader: HTTP Status 0 received."),typeof ReadableStream>"u"||l.body===void 0||l.body.getReader===void 0)return l;let d=aa[e],f=l.body.getReader(),h=l.headers.get("X-File-Size")||l.headers.get("Content-Length"),p=h?parseInt(h):0,b=p!==0,g=0,u=new ReadableStream({start(m){v();function v(){f.read().then(({done:M,value:_})=>{if(M)m.close();else{g+=_.byteLength;let S=new ProgressEvent("progress",{lengthComputable:b,loaded:g,total:p});for(let w=0,x=d.length;w<x;w++){let y=d[w];y.onProgress&&y.onProgress(S)}m.enqueue(_),v()}},M=>{m.error(M)})}}});return new Response(u)}else throw new Od(`fetch for "${l.url}" responded with ${l.status}: ${l.statusText}`,l)}).then(l=>{switch(c){case"arraybuffer":return l.arrayBuffer();case"blob":return l.blob();case"document":return l.text().then(d=>new DOMParser().parseFromString(d,o));case"json":return l.json();default:if(o==="")return l.text();{let f=/charset="?([^;"\s]*)"?/i.exec(o),h=f&&f[1]?f[1].toLowerCase():void 0,p=new TextDecoder(h);return l.arrayBuffer().then(b=>p.decode(b))}}}).then(l=>{Li.add(`file:${e}`,l);let d=aa[e];delete aa[e];for(let f=0,h=d.length;f<h;f++){let p=d[f];p.onLoad&&p.onLoad(l)}}).catch(l=>{let d=aa[e];if(d===void 0)throw this.manager.itemError(e),l;delete aa[e];for(let f=0,h=d.length;f<h;f++){let p=d[f];p.onError&&p.onError(l)}this.manager.itemError(e)}).finally(()=>{this.manager.itemEnd(e)}),this.manager.itemStart(e)}setResponseType(e){return this.responseType=e,this}setMimeType(e){return this.mimeType=e,this}abort(){return this._abortController.abort(),this._abortController=new AbortController,this}};var Vr=new WeakMap,Wc=class extends Oi{constructor(e){super(e)}load(e,t,n,a){this.path!==void 0&&(e=this.path+e),e=this.manager.resolveURL(e);let r=this,s=Li.get(`image:${e}`);if(s!==void 0){if(s.complete===!0)r.manager.itemStart(e),setTimeout(function(){t&&t(s),r.manager.itemEnd(e)},0);else{let f=Vr.get(s);f===void 0&&(f=[],Vr.set(s,f)),f.push({onLoad:t,onError:a})}return s}let o=Yr("img");function c(){d(),t&&t(this);let f=Vr.get(this)||[];for(let h=0;h<f.length;h++){let p=f[h];p.onLoad&&p.onLoad(this)}Vr.delete(this),r.manager.itemEnd(e)}function l(f){d(),a&&a(f),Li.remove(`image:${e}`);let h=Vr.get(this)||[];for(let p=0;p<h.length;p++){let b=h[p];b.onError&&b.onError(f)}Vr.delete(this),r.manager.itemError(e),r.manager.itemEnd(e)}function d(){o.removeEventListener("load",c,!1),o.removeEventListener("error",l,!1)}return o.addEventListener("load",c,!1),o.addEventListener("error",l,!1),e.slice(0,5)!=="data:"&&this.crossOrigin!==void 0&&(o.crossOrigin=this.crossOrigin),Li.add(`image:${e}`,o),r.manager.itemStart(e),o.fetchPriority=this.priority,o.src=e,o}};var ua=class extends Oi{constructor(e){super(e)}load(e,t,n,a){let r=new ln,s=new Wc(this.manager);return s.setPriority(this.priority),s.setCache(this.cache),s.setCrossOrigin(this.crossOrigin),s.setPath(this.path),s.load(e,function(o){r.image=o,r.needsUpdate=!0,t!==void 0&&t(r)},n,a),r}},rr=class extends Zt{static registerNode(e){this.prototype._lightNode=e}constructor(e,t=1){super(),this.isLight=!0,this.type="Light",this.color=new Pe(e),this.intensity=t}copy(e,t){return super.copy(e,t),this.color.copy(e.color),this.intensity=e.intensity,this}toJSON(e){let t=super.toJSON(e);return t.object.color=this.color.getHex(),t.object.intensity=this.intensity,t}},fo=class extends rr{constructor(e,t,n){super(e,n),this.isHemisphereLight=!0,this.type="HemisphereLight",this.position.copy(Zt.DEFAULT_UP),this.updateMatrix(),this.groundColor=new Pe(t)}copy(e,t){return super.copy(e,t),this.groundColor.copy(e.groundColor),this}toJSON(e){let t=super.toJSON(e);return t.object.groundColor=this.groundColor.getHex(),t}},Id=new Ue,Pu=new N,Lu=new N,cs=class{constructor(e){this.camera=e,this.intensity=1,this.bias=0,this.biasNode=null,this.filterNode=null,this.shadowNode=null,this.normalBias=0,this.radius=1,this.blurSamples=8,this.mapSize=new Be(512,512),this.mapType=Pn,this.map=null,this.mapPass=null,this.matrix=new Ue,this.autoUpdate=!0,this.needsUpdate=!1,this._frustum=new Pa,this._frameExtents=new Be(1,1),this._viewportCount=1,this._viewports=[new je(0,0,1,1)]}getViewportCount(){return this._viewportCount}getCamera(){return this.camera}getFrustum(){return this._frustum}updateMatrices(e){let t=this.camera;Pu.setFromMatrixPosition(e.matrixWorld),t.position.copy(Pu),Lu.setFromMatrixPosition(e.target.matrixWorld),t.lookAt(Lu),t.updateMatrixWorld(),this._updateMatrix(t,this.matrix,this._frustum)}_updateMatrix(e,t,n,a){Id.multiplyMatrices(e.projectionMatrix,e.matrixWorldInverse),n.setFromProjectionMatrix(Id,e.coordinateSystem,e.reversedDepth);let r=this._frameExtents,s=a?a.z/r.x:1,o=a?a.w/r.y:1,c=a?a.x/r.x:0,l=a?a.y/r.y:0;e.coordinateSystem===Jr||e.reversedDepth?t.set(.5*s,0,0,.5*s+c,0,.5*o,0,.5*o+l,0,0,1,0,0,0,0,1):t.set(.5*s,0,0,.5*s+c,0,.5*o,0,.5*o+l,0,0,.5,.5,0,0,0,1),t.multiply(Id)}getViewport(e){return this._viewports[e]}getFrameExtents(){return this._frameExtents}dispose(){this.map&&this.map.dispose(),this.mapPass&&this.mapPass.dispose()}copy(e){return this.camera=e.camera.clone(),this.intensity=e.intensity,this.bias=e.bias,this.radius=e.radius,this.autoUpdate=e.autoUpdate,this.needsUpdate=e.needsUpdate,this.normalBias=e.normalBias,this.blurSamples=e.blurSamples,this.mapSize.copy(e.mapSize),this.mapType=e.mapType,this.biasNode=e.biasNode,this.filterNode=e.filterNode,this}clone(){return new this.constructor().copy(this)}toJSON(){let e={};return e.intensity=this.intensity,e.bias=this.bias,e.normalBias=this.normalBias,e.radius=this.radius,e.autoUpdate=this.autoUpdate,e.blurSamples=this.blurSamples,e.mapSize=this.mapSize.toArray(),e.mapType=this.mapType,e.camera=this.camera.toJSON(!1).object,delete e.camera.matrix,e}},vc=new N,yc=new zn,Pi=new N,uo=class extends Zt{constructor(){super(),this.isCamera=!0,this.type="Camera",this.matrixWorldInverse=new Ue,this.projectionMatrix=new Ue,this.projectionMatrixInverse=new Ue,this.coordinateSystem=ai,this._reversedDepth=!1}get reversedDepth(){return this._reversedDepth}copy(e,t){return super.copy(e,t),this.matrixWorldInverse.copy(e.matrixWorldInverse),this.projectionMatrix.copy(e.projectionMatrix),this.projectionMatrixInverse.copy(e.projectionMatrixInverse),this.coordinateSystem=e.coordinateSystem,this}getWorldDirection(e){return super.getWorldDirection(e).negate()}updateMatrixWorld(e){super.updateMatrixWorld(e),this.matrixWorld.decompose(vc,yc,Pi),Pi.x===1&&Pi.y===1&&Pi.z===1?this.matrixWorldInverse.copy(this.matrixWorld).invert():this.matrixWorldInverse.compose(vc,yc,Pi.set(1,1,1)).invert()}updateWorldMatrix(e,t,n=!1){let a=super.updateWorldMatrix(e,t,n);return this.matrixWorld.decompose(vc,yc,Pi),Pi.x===1&&Pi.y===1&&Pi.z===1?this.matrixWorldInverse.copy(this.matrixWorld).invert():this.matrixWorldInverse.compose(vc,yc,Pi.set(1,1,1)).invert(),a}clone(){return new this.constructor().copy(this)}},Ia=new N,Du=new Be,Fu=new Be,cn=class extends uo{constructor(e=50,t=1,n=.1,a=2e3){super(),this.isPerspectiveCamera=!0,this.type="PerspectiveCamera",this.fov=e,this.zoom=1,this.near=n,this.far=a,this.focus=10,this.aspect=t,this.view=null,this.filmGauge=35,this.filmOffset=0,this.updateProjectionMatrix()}copy(e,t){return super.copy(e,t),this.fov=e.fov,this.zoom=e.zoom,this.near=e.near,this.far=e.far,this.focus=e.focus,this.aspect=e.aspect,this.view=e.view===null?null:Object.assign({},e.view),this.filmGauge=e.filmGauge,this.filmOffset=e.filmOffset,this}setFocalLength(e){let t=.5*this.getFilmHeight()/e;this.fov=er*2*Math.atan(t),this.updateProjectionMatrix()}getFocalLength(){let e=Math.tan(Xs*.5*this.fov);return .5*this.getFilmHeight()/e}getEffectiveFOV(){return er*2*Math.atan(Math.tan(Xs*.5*this.fov)/this.zoom)}getFilmWidth(){return this.filmGauge*Math.min(this.aspect,1)}getFilmHeight(){return this.filmGauge/Math.max(this.aspect,1)}getViewBounds(e,t,n){Ia.set(-1,-1,.5).applyMatrix4(this.projectionMatrixInverse),t.set(Ia.x,Ia.y).multiplyScalar(-e/Ia.z),Ia.set(1,1,.5).applyMatrix4(this.projectionMatrixInverse),n.set(Ia.x,Ia.y).multiplyScalar(-e/Ia.z)}getViewSize(e,t){return this.getViewBounds(e,Du,Fu),t.subVectors(Fu,Du)}setViewOffset(e,t,n,a,r,s){this.aspect=e/t,this.view===null&&(this.view={enabled:!0,fullWidth:1,fullHeight:1,offsetX:0,offsetY:0,width:1,height:1}),this.view.enabled=!0,this.view.fullWidth=e,this.view.fullHeight=t,this.view.offsetX=n,this.view.offsetY=a,this.view.width=r,this.view.height=s,this.updateProjectionMatrix()}clearViewOffset(){this.view!==null&&(this.view.enabled=!1),this.updateProjectionMatrix()}updateProjectionMatrix(){let e=this.near,t=e*Math.tan(Xs*.5*this.fov)/this.zoom,n=2*t,a=this.aspect*n,r=-.5*a,s=this.view;if(this.view!==null&&this.view.enabled){let c=s.fullWidth,l=s.fullHeight;r+=s.offsetX*a/c,t-=s.offsetY*n/l,a*=s.width/c,n*=s.height/l}let o=this.filmOffset;o!==0&&(r+=e*o/this.getFilmWidth()),this.projectionMatrix.makePerspective(r,r+a,t,t-n,e,this.far,this.coordinateSystem,this.reversedDepth),this.projectionMatrixInverse.copy(this.projectionMatrix).invert()}toJSON(e){let t=super.toJSON(e);return t.object.fov=this.fov,t.object.zoom=this.zoom,t.object.near=this.near,t.object.far=this.far,t.object.focus=this.focus,t.object.aspect=this.aspect,this.view!==null&&(t.object.view=Object.assign({},this.view)),t.object.filmGauge=this.filmGauge,t.object.filmOffset=this.filmOffset,t}},Bd=class extends cs{constructor(){super(new cn(50,1,.5,500)),this.isSpotLightShadow=!0,this.focus=1,this.aspect=1}updateMatrices(e){let t=this.camera,n=er*2*e.angle*this.focus,a=this.mapSize.width/this.mapSize.height*this.aspect,r=e.distance||t.far;(n!==t.fov||a!==t.aspect||r!==t.far)&&(t.fov=n,t.aspect=a,t.far=r,t.updateProjectionMatrix()),super.updateMatrices(e)}copy(e){return super.copy(e),this.focus=e.focus,this.aspect=e.aspect,this}toJSON(){let e=super.toJSON();return e.focus=this.focus,e.aspect=this.aspect,e}},pa=class extends rr{constructor(e,t,n=0,a=Math.PI/3,r=0,s=2){super(e,t),this.isSpotLight=!0,this.type="SpotLight",this.position.copy(Zt.DEFAULT_UP),this.updateMatrix(),this.target=new Zt,this.distance=n,this.angle=a,this.penumbra=r,this.decay=s,this.map=null,this.shadow=new Bd}get power(){return this.intensity*Math.PI}set power(e){this.intensity=e/Math.PI}dispose(){super.dispose(),this.shadow.dispose()}copy(e,t){return super.copy(e,t),this.distance=e.distance,this.angle=e.angle,this.penumbra=e.penumbra,this.decay=e.decay,this.target=e.target.clone(),this.map=e.map,this.shadow=e.shadow.clone(),this}toJSON(e){let t=super.toJSON(e);return t.object.distance=this.distance,t.object.angle=this.angle,t.object.decay=this.decay,t.object.penumbra=this.penumbra,t.object.target=this.target.uuid,this.map&&this.map.isTexture&&(t.object.map=this.map.toJSON(e).uuid),t.object.shadow=this.shadow.toJSON(),t}},zd=class extends cs{constructor(){super(new cn(90,1,.5,500)),this.isPointLightShadow=!0}},sr=class extends rr{constructor(e,t,n=0,a=2){super(e,t),this.isPointLight=!0,this.type="PointLight",this.distance=n,this.decay=a,this.shadow=new zd}get power(){return this.intensity*4*Math.PI}set power(e){this.intensity=e/(4*Math.PI)}dispose(){super.dispose(),this.shadow.dispose()}copy(e,t){return super.copy(e,t),this.distance=e.distance,this.decay=e.decay,this.shadow=e.shadow.clone(),this}toJSON(e){let t=super.toJSON(e);return t.object.distance=this.distance,t.object.decay=this.decay,t.object.shadow=this.shadow.toJSON(),t}},_i=class extends uo{constructor(e=-1,t=1,n=1,a=-1,r=.1,s=2e3){super(),this.isOrthographicCamera=!0,this.type="OrthographicCamera",this.zoom=1,this.view=null,this.left=e,this.right=t,this.top=n,this.bottom=a,this.near=r,this.far=s,this.updateProjectionMatrix()}copy(e,t){return super.copy(e,t),this.left=e.left,this.right=e.right,this.top=e.top,this.bottom=e.bottom,this.near=e.near,this.far=e.far,this.zoom=e.zoom,this.view=e.view===null?null:Object.assign({},e.view),this}setViewOffset(e,t,n,a,r,s){this.view===null&&(this.view={enabled:!0,fullWidth:1,fullHeight:1,offsetX:0,offsetY:0,width:1,height:1}),this.view.enabled=!0,this.view.fullWidth=e,this.view.fullHeight=t,this.view.offsetX=n,this.view.offsetY=a,this.view.width=r,this.view.height=s,this.updateProjectionMatrix()}clearViewOffset(){this.view!==null&&(this.view.enabled=!1),this.updateProjectionMatrix()}updateProjectionMatrix(){let e=(this.right-this.left)/(2*this.zoom),t=(this.top-this.bottom)/(2*this.zoom),n=(this.right+this.left)/2,a=(this.top+this.bottom)/2,r=n-e,s=n+e,o=a+t,c=a-t;if(this.view!==null&&this.view.enabled){let l=(this.right-this.left)/this.view.fullWidth/this.zoom,d=(this.top-this.bottom)/this.view.fullHeight/this.zoom;r+=l*this.view.offsetX,s=r+l*this.view.width,o-=d*this.view.offsetY,c=o-d*this.view.height}this.projectionMatrix.makeOrthographic(r,s,o,c,this.near,this.far,this.coordinateSystem,this.reversedDepth),this.projectionMatrixInverse.copy(this.projectionMatrix).invert()}toJSON(e){let t=super.toJSON(e);return t.object.zoom=this.zoom,t.object.left=this.left,t.object.right=this.right,t.object.top=this.top,t.object.bottom=this.bottom,t.object.near=this.near,t.object.far=this.far,this.view!==null&&(t.object.view=Object.assign({},this.view)),t}},Hd=class extends cs{constructor(){super(new _i(-5,5,5,-5,.5,500)),this.isDirectionalLightShadow=!0}},Fa=class extends rr{constructor(e,t){super(e,t),this.isDirectionalLight=!0,this.type="DirectionalLight",this.position.copy(Zt.DEFAULT_UP),this.updateMatrix(),this.target=new Zt,this.shadow=new Hd}dispose(){super.dispose(),this.shadow.dispose()}copy(e,t){return super.copy(e,t),this.target=e.target.clone(),this.shadow=e.shadow.clone(),this}toJSON(e){let t=super.toJSON(e);return t.object.shadow=this.shadow.toJSON(),t.object.target=this.target.uuid,t}};var ma=class{static extractUrlBase(e){let t=e.lastIndexOf("/");return t===-1?"./":e.slice(0,t+1)}static resolveURL(e,t){return typeof e!="string"||e===""?"":(/^https?:\/\//i.test(t)&&/^\//.test(e)&&(t=t.replace(/(^https?:\/\/[^\/]+).*/i,"$1")),/^(https?:)?\/\//i.test(e)||/^data:.*,.*$/i.test(e)||/^blob:.*$/i.test(e)?e:t+e)}},or=class extends St{constructor(){super(),this.isInstancedBufferGeometry=!0,this.type="InstancedBufferGeometry",this.instanceCount=1/0}copy(e){return super.copy(e),this.instanceCount=e.instanceCount,this}toJSON(){let e=super.toJSON();return e.instanceCount=this.instanceCount,e.isInstancedBufferGeometry=!0,e}},cr=class extends Hn{constructor(e,t,n=1){super(e,t),this.isInstancedInterleavedBuffer=!0,this.meshPerAttribute=n}copy(e){return super.copy(e),this.meshPerAttribute=e.meshPerAttribute,this}clone(e){let t=super.clone(e);return t.meshPerAttribute=this.meshPerAttribute,t}toJSON(e){let t=super.toJSON(e);return t.isInstancedInterleavedBuffer=!0,t.meshPerAttribute=this.meshPerAttribute,t}};var kd=new WeakMap,po=class extends Oi{constructor(e){super(e),this.isImageBitmapLoader=!0,typeof createImageBitmap>"u"&&Oe("ImageBitmapLoader: createImageBitmap() not supported."),typeof fetch>"u"&&Oe("ImageBitmapLoader: fetch() not supported."),this.options={premultiplyAlpha:"none"},this._abortController=new AbortController}setOptions(e){return this.options=e,this}load(e,t,n,a){e===void 0&&(e=""),this.path!==void 0&&(e=this.path+e),e=this.manager.resolveURL(e);let r=this,s=Li.get(`image-bitmap:${e}`);if(s!==void 0){if(r.manager.itemStart(e),s.then){s.then(l=>{kd.has(s)===!0?(a&&a(kd.get(s)),r.manager.itemError(e),r.manager.itemEnd(e)):(t&&t(l),r.manager.itemEnd(e))});return}setTimeout(function(){t&&t(s),r.manager.itemEnd(e)},0);return}let o={};o.credentials=this.withCredentials||this.crossOrigin!=="anonymous"?"include":"same-origin",o.headers=this.requestHeader,o.priority=this.priority,o.cache=this.cache,o.signal=typeof AbortSignal.any=="function"?AbortSignal.any([this._abortController.signal,this.manager.abortController.signal]):this._abortController.signal;let c=fetch(e,o).then(function(l){return l.blob()}).then(function(l){return createImageBitmap(l,Object.assign({},r.options,{colorSpaceConversion:"none"}))}).then(function(l){return Li.add(`image-bitmap:${e}`,l),t&&t(l),r.manager.itemEnd(e),l}).catch(function(l){a&&a(l),kd.set(c,l),Li.remove(`image-bitmap:${e}`),r.manager.itemError(e),r.manager.itemEnd(e)});Li.add(`image-bitmap:${e}`,c),r.manager.itemStart(e)}abort(){return this._abortController.abort(),this._abortController=new AbortController,this}};var jr=-90,Wr=1,Na=class extends Zt{constructor(e,t,n){super(),this.type="CubeCamera",this.renderTarget=n,this.coordinateSystem=null,this.activeMipmapLevel=0;let a=new cn(jr,Wr,e,t);a.layers=this.layers,this.add(a);let r=new cn(jr,Wr,e,t);r.layers=this.layers,this.add(r);let s=new cn(jr,Wr,e,t);s.layers=this.layers,this.add(s);let o=new cn(jr,Wr,e,t);o.layers=this.layers,this.add(o);let c=new cn(jr,Wr,e,t);c.layers=this.layers,this.add(c);let l=new cn(jr,Wr,e,t);l.layers=this.layers,this.add(l)}updateCoordinateSystem(){let e=this.coordinateSystem,t=this.children.concat(),[n,a,r,s,o,c]=t;for(let l of t)this.remove(l);if(e===ai)n.up.set(0,1,0),n.lookAt(1,0,0),a.up.set(0,1,0),a.lookAt(-1,0,0),r.up.set(0,0,-1),r.lookAt(0,1,0),s.up.set(0,0,1),s.lookAt(0,-1,0),o.up.set(0,1,0),o.lookAt(0,0,1),c.up.set(0,1,0),c.lookAt(0,0,-1);else if(e===Jr)n.up.set(0,-1,0),n.lookAt(-1,0,0),a.up.set(0,-1,0),a.lookAt(1,0,0),r.up.set(0,0,1),r.lookAt(0,1,0),s.up.set(0,0,-1),s.lookAt(0,-1,0),o.up.set(0,-1,0),o.lookAt(0,0,1),c.up.set(0,-1,0),c.lookAt(0,0,-1);else throw new Error("THREE.CubeCamera.updateCoordinateSystem(): Invalid coordinate system: "+e);for(let l of t)this.add(l),l.updateMatrixWorld()}update(e,t){this.parent===null&&this.updateMatrixWorld();let{renderTarget:n,activeMipmapLevel:a}=this;this.coordinateSystem!==e.coordinateSystem&&(this.coordinateSystem=e.coordinateSystem,this.updateCoordinateSystem());let[r,s,o,c,l,d]=this.children,f=e.getRenderTarget(),h=e.getActiveCubeFace(),p=e.getActiveMipmapLevel(),b=e.xr.enabled;e.xr.enabled=!1;let g=n.texture.mipmapsAutoUpdate;n.texture.mipmapsAutoUpdate=!1;let u=!1;e.isWebGLRenderer===!0?u=e.state.buffers.depth.getReversed():u=e.reversedDepthBuffer,e.setRenderTarget(n,0,a),u&&e.autoClear===!1&&e.clearDepth(),e.render(t,r),e.setRenderTarget(n,1,a),u&&e.autoClear===!1&&e.clearDepth(),e.render(t,s),e.setRenderTarget(n,2,a),u&&e.autoClear===!1&&e.clearDepth(),e.render(t,o),e.setRenderTarget(n,3,a),u&&e.autoClear===!1&&e.clearDepth(),e.render(t,c),e.setRenderTarget(n,4,a),u&&e.autoClear===!1&&e.clearDepth(),e.render(t,l),n.texture.mipmapsAutoUpdate=g,e.setRenderTarget(n,5,a),u&&e.autoClear===!1&&e.clearDepth(),e.render(t,d),e.setRenderTarget(f,h,p),e.xr.enabled=b,n.texture.needsPMREMUpdate=!0}},qc=class extends cn{constructor(e=[]){super(),this.isArrayCamera=!0,this.isMultiViewCamera=!1,this.cameras=e,this.perCameraFrustumCulled=!1}};var vh="\\[\\]\\.:\\/",y1=new RegExp("["+vh+"]","g"),yh="[^"+vh+"]",_1="[^"+vh.replace("\\.","")+"]",M1=/((?:WC+[\/:])*)/.source.replace("WC",yh),w1=/(WCOD+)?/.source.replace("WCOD",_1),S1=/(?:\.(WC+)(?:\[(.+)\])?)?/.source.replace("WC",yh),A1=/\.(WC+)(?:\[(.+)\])?/.source.replace("WC",yh),T1=new RegExp("^"+M1+w1+S1+A1+"$"),E1=["material","materials","bones","map"],_c=["__proto__","constructor","prototype"],Gd=class{constructor(e,t,n){let a=n||Nt.parseTrackName(t);this._targetGroup=e,this._bindings=e.subscribe_(t,a)}getValue(e,t){this.bind();let n=this._targetGroup.nCachedObjects_,a=this._bindings[n];a!==void 0&&a.getValue(e,t)}setValue(e,t){let n=this._bindings;for(let a=this._targetGroup.nCachedObjects_,r=n.length;a!==r;++a)n[a].setValue(e,t)}bind(){let e=this._bindings;for(let t=this._targetGroup.nCachedObjects_,n=e.length;t!==n;++t)e[t].bind()}unbind(){let e=this._bindings;for(let t=this._targetGroup.nCachedObjects_,n=e.length;t!==n;++t)e[t].unbind()}},Nt=class i{constructor(e,t,n){this.path=t,this.parsedPath=n||i.parseTrackName(t),this.node=i.findNode(e,this.parsedPath.nodeName),this.rootNode=e,this.getValue=this._getValue_unbound,this.setValue=this._setValue_unbound}static create(e,t,n){return e&&e.isAnimationObjectGroup?new i.Composite(e,t,n):new i(e,t,n)}static sanitizeNodeName(e){return e.replace(/\s/g,"_").replace(y1,"")}static parseTrackName(e){let t=T1.exec(e);if(t===null)throw new Error("THREE.PropertyBinding: Cannot parse trackName: "+e);let n={nodeName:t[2],objectName:t[3],objectIndex:t[4],propertyName:t[5],propertyIndex:t[6]},a=n.nodeName&&n.nodeName.lastIndexOf(".");if(a!==void 0&&a!==-1){let r=n.nodeName.substring(a+1);E1.indexOf(r)!==-1&&(n.nodeName=n.nodeName.substring(0,a),n.objectName=r)}if(n.propertyName===null||n.propertyName.length===0)throw new Error("THREE.PropertyBinding: can not parse propertyName from trackName: "+e);return n}static findNode(e,t){if(t===void 0||t===""||t==="."||t===-1||t===e.name||t===e.uuid)return e;if(e.skeleton){let n=e.skeleton.getBoneByName(t);if(n!==void 0)return n}if(e.children){let n=function(r){for(let s=0;s<r.length;s++){let o=r[s];if(o.name===t||o.uuid===t)return o;let c=n(o.children);if(c)return c}return null},a=n(e.children);if(a)return a}return null}_getValue_unavailable(){}_setValue_unavailable(){}_getValue_direct(e,t){e[t]=this.targetObject[this.propertyName]}_getValue_array(e,t){let n=this.resolvedProperty;for(let a=0,r=n.length;a!==r;++a)e[t++]=n[a]}_getValue_arrayElement(e,t){e[t]=this.resolvedProperty[this.propertyIndex]}_getValue_toArray(e,t){this.resolvedProperty.toArray(e,t)}_setValue_direct(e,t){this.targetObject[this.propertyName]=e[t]}_setValue_direct_setNeedsUpdate(e,t){this.targetObject[this.propertyName]=e[t],this.targetObject.needsUpdate=!0}_setValue_direct_setMatrixWorldNeedsUpdate(e,t){this.targetObject[this.propertyName]=e[t],this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_array(e,t){let n=this.resolvedProperty;for(let a=0,r=n.length;a!==r;++a)n[a]=e[t++]}_setValue_array_setNeedsUpdate(e,t){let n=this.resolvedProperty;for(let a=0,r=n.length;a!==r;++a)n[a]=e[t++];this.targetObject.needsUpdate=!0}_setValue_array_setMatrixWorldNeedsUpdate(e,t){let n=this.resolvedProperty;for(let a=0,r=n.length;a!==r;++a)n[a]=e[t++];this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_arrayElement(e,t){this.resolvedProperty[this.propertyIndex]=e[t]}_setValue_arrayElement_setNeedsUpdate(e,t){this.resolvedProperty[this.propertyIndex]=e[t],this.targetObject.needsUpdate=!0}_setValue_arrayElement_setMatrixWorldNeedsUpdate(e,t){this.resolvedProperty[this.propertyIndex]=e[t],this.targetObject.matrixWorldNeedsUpdate=!0}_setValue_fromArray(e,t){this.resolvedProperty.fromArray(e,t)}_setValue_fromArray_setNeedsUpdate(e,t){this.resolvedProperty.fromArray(e,t),this.targetObject.needsUpdate=!0}_setValue_fromArray_setMatrixWorldNeedsUpdate(e,t){this.resolvedProperty.fromArray(e,t),this.targetObject.matrixWorldNeedsUpdate=!0}_getValue_unbound(e,t){this.bind(),this.getValue(e,t)}_setValue_unbound(e,t){this.bind(),this.setValue(e,t)}bind(){let e=this.node,t=this.parsedPath,n=t.objectName,a=t.propertyName,r=t.propertyIndex;if(e||(e=i.findNode(this.rootNode,t.nodeName),this.node=e),this.getValue=this._getValue_unavailable,this.setValue=this._setValue_unavailable,!e){Oe("PropertyBinding: No target node found for track: "+this.path+".");return}if(_c.includes(n)||_c.includes(t.objectIndex)||_c.includes(a)||_c.includes(r)){Je("PropertyBinding: Can not bind to unsafe property for track: "+this.path+".");return}if(n){let l=t.objectIndex;switch(n){case"materials":if(!e.material){Je("PropertyBinding: Can not bind to material as node does not have a material.",this);return}if(!e.material.materials){Je("PropertyBinding: Can not bind to material.materials as node.material does not have a materials array.",this);return}e=e.material.materials;break;case"bones":if(!e.skeleton){Je("PropertyBinding: Can not bind to bones as node does not have a skeleton.",this);return}e=e.skeleton.bones;for(let d=0;d<e.length;d++)if(e[d].name===l){l=d;break}break;case"map":if("map"in e){e=e.map;break}if(!e.material){Je("PropertyBinding: Can not bind to material as node does not have a material.",this);return}if(!e.material.map){Je("PropertyBinding: Can not bind to material.map as node.material does not have a map.",this);return}e=e.material.map;break;default:if(e[n]===void 0){Je("PropertyBinding: Can not bind to objectName of node undefined.",this);return}e=e[n]}if(l!==void 0){if(e[l]===void 0){Je("PropertyBinding: Trying to bind to objectIndex of objectName, but is undefined.",this,e);return}e=e[l]}}let s=e[a];if(s===void 0){let l=t.nodeName;Je("PropertyBinding: Trying to update property for track: "+l+"."+a+" but it wasn't found.",e);return}let o=this.Versioning.None;this.targetObject=e,e.isMaterial===!0?o=this.Versioning.NeedsUpdate:e.isObject3D===!0&&(o=this.Versioning.MatrixWorldNeedsUpdate);let c=this.BindingType.Direct;if(r!==void 0){if(a==="morphTargetInfluences"){if(!e.geometry){Je("PropertyBinding: Can not bind to morphTargetInfluences because node does not have a geometry.",this);return}if(!e.geometry.morphAttributes){Je("PropertyBinding: Can not bind to morphTargetInfluences because node does not have a geometry.morphAttributes.",this);return}e.morphTargetDictionary[r]!==void 0&&(r=e.morphTargetDictionary[r])}if(s[r]===void 0){Je("PropertyBinding: Trying to update property index for track: "+this.path+" but it wasn't found.",e);return}c=this.BindingType.ArrayElement,this.resolvedProperty=s,this.propertyIndex=r}else s.fromArray!==void 0&&s.toArray!==void 0?(c=this.BindingType.HasFromToArray,this.resolvedProperty=s):Array.isArray(s)?(c=this.BindingType.EntireArray,this.resolvedProperty=s):this.propertyName=a;this.getValue=this.GetterByBindingType[c],this.setValue=this.SetterByBindingTypeAndVersioning[c][o]}unbind(){this.node=null,this.getValue=this._getValue_unbound,this.setValue=this._setValue_unbound}};Nt.Composite=Gd;Nt.prototype.BindingType={Direct:0,EntireArray:1,ArrayElement:2,HasFromToArray:3};Nt.prototype.Versioning={None:0,NeedsUpdate:1,MatrixWorldNeedsUpdate:2};Nt.prototype.GetterByBindingType=[Nt.prototype._getValue_direct,Nt.prototype._getValue_array,Nt.prototype._getValue_arrayElement,Nt.prototype._getValue_toArray];Nt.prototype.SetterByBindingTypeAndVersioning=[[Nt.prototype._setValue_direct,Nt.prototype._setValue_direct_setNeedsUpdate,Nt.prototype._setValue_direct_setMatrixWorldNeedsUpdate],[Nt.prototype._setValue_array,Nt.prototype._setValue_array_setNeedsUpdate,Nt.prototype._setValue_array_setMatrixWorldNeedsUpdate],[Nt.prototype._setValue_arrayElement,Nt.prototype._setValue_arrayElement_setNeedsUpdate,Nt.prototype._setValue_arrayElement_setMatrixWorldNeedsUpdate],[Nt.prototype._setValue_fromArray,Nt.prototype._setValue_fromArray_setNeedsUpdate,Nt.prototype._setValue_fromArray_setMatrixWorldNeedsUpdate]];var y8=new Float32Array(1);var Vd=class{static{this.prototype.isMatrix2=!0}constructor(e,t,n,a){this.elements=[1,0,0,1],e!==void 0&&this.set(e,t,n,a)}identity(){return this.set(1,0,0,1),this}fromArray(e,t=0){for(let n=0;n<4;n++)this.elements[n]=e[n+t];return this}set(e,t,n,a){let r=this.elements;return r[0]=e,r[2]=t,r[1]=n,r[3]=a,this}};function _h(i,e,t,n){let a=R1(n);switch(t){case oh:return i*e;case us:return i*e/a.components*a.byteLength;case Qc:return i*e/a.components*a.byteLength;case Gi:return i*e*2/a.components*a.byteLength;case $c:return i*e*2/a.components*a.byteLength;case ch:return i*e*3/a.components*a.byteLength;case oi:return i*e*4/a.components*a.byteLength;case el:return i*e*4/a.components*a.byteLength;case yo:case _o:return Math.floor((i+3)/4)*Math.floor((e+3)/4)*8;case Mo:case wo:return Math.floor((i+3)/4)*Math.floor((e+3)/4)*16;case nl:case al:return Math.max(i,16)*Math.max(e,8)/4;case tl:case il:return Math.max(i,8)*Math.max(e,8)/2;case rl:case sl:case cl:case ll:return Math.floor((i+3)/4)*Math.floor((e+3)/4)*8;case ol:case So:case dl:return Math.floor((i+3)/4)*Math.floor((e+3)/4)*16;case hl:return Math.floor((i+3)/4)*Math.floor((e+3)/4)*16;case fl:return Math.floor((i+4)/5)*Math.floor((e+3)/4)*16;case ul:return Math.floor((i+4)/5)*Math.floor((e+4)/5)*16;case pl:return Math.floor((i+5)/6)*Math.floor((e+4)/5)*16;case ml:return Math.floor((i+5)/6)*Math.floor((e+5)/6)*16;case bl:return Math.floor((i+7)/8)*Math.floor((e+4)/5)*16;case gl:return Math.floor((i+7)/8)*Math.floor((e+5)/6)*16;case xl:return Math.floor((i+7)/8)*Math.floor((e+7)/8)*16;case vl:return Math.floor((i+9)/10)*Math.floor((e+4)/5)*16;case yl:return Math.floor((i+9)/10)*Math.floor((e+5)/6)*16;case _l:return Math.floor((i+9)/10)*Math.floor((e+7)/8)*16;case Ml:return Math.floor((i+9)/10)*Math.floor((e+9)/10)*16;case wl:return Math.floor((i+11)/12)*Math.floor((e+9)/10)*16;case Sl:return Math.floor((i+11)/12)*Math.floor((e+11)/12)*16;case Al:case Tl:case El:return Math.ceil(i/4)*Math.ceil(e/4)*16;case Rl:case Cl:return Math.ceil(i/4)*Math.ceil(e/4)*8;case Ao:case Il:return Math.ceil(i/4)*Math.ceil(e/4)*16}throw new Error(`Unable to determine texture byte length for ${t} format.`)}function R1(i){switch(i){case Pn:case ih:return{byteLength:1,components:1};case fs:case ah:case wn:return{byteLength:2,components:1};case Yc:case Zc:return{byteLength:2,components:4};case jn:case Jc:case Wn:return{byteLength:4,components:1};case rh:case sh:return{byteLength:4,components:3}}throw new Error(`THREE.TextureUtils: Unknown texture type ${i}.`)}typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("register",{detail:{revision:"188"}}));typeof window<"u"&&(window.__THREE__?Oe("WARNING: Multiple instances of Three.js being imported."):window.__THREE__="188");function Hp(){let i=null,e=!1,t=null,n=null;function a(r,s){n=i.requestAnimationFrame(a),t(r,s)}return{start:function(){e!==!0&&t!==null&&i!==null&&(n=i.requestAnimationFrame(a),e=!0)},stop:function(){i!==null&&i.cancelAnimationFrame(n),e=!1},setAnimationLoop:function(r){t=r},setContext:function(r){i=r}}}function I1(i){let e=new WeakMap;function t(c,l){let d=c.array,f=c.usage,h=d.byteLength,p=i.createBuffer();i.bindBuffer(l,p),i.bufferData(l,d,f),c.onUploadCallback();let b;if(d instanceof Float32Array)b=i.FLOAT;else if(typeof Float16Array<"u"&&d instanceof Float16Array)b=i.HALF_FLOAT;else if(d instanceof Uint16Array)b=i.UNSIGNED_SHORT;else if(d instanceof Int16Array)b=i.SHORT;else if(d instanceof Uint32Array)b=i.UNSIGNED_INT;else if(d instanceof Int32Array)b=i.INT;else if(d instanceof Int8Array)b=i.BYTE;else if(d instanceof Uint8Array)b=i.UNSIGNED_BYTE;else if(d instanceof Uint8ClampedArray)b=i.UNSIGNED_BYTE;else throw new Error("THREE.WebGLAttributes: Unsupported buffer data format: "+d);return{buffer:p,type:b,bytesPerElement:d.BYTES_PER_ELEMENT,version:c.version,size:h}}function n(c,l,d){let f=l.array,h=l.updateRanges;if(i.bindBuffer(d,c),h.length===0)i.bufferSubData(d,0,f);else{h.sort(a);let p=0;for(let b=1;b<h.length;b++){let g=h[p],u=h[b];u.start<=g.start+g.count+1?g.count=Math.max(g.count,u.start+u.count-g.start):(++p,h[p]=u)}h.length=p+1;for(let b=0,g=h.length;b<g;b++){let u=h[b];i.bufferSubData(d,u.start*f.BYTES_PER_ELEMENT,f,u.start,u.count)}l.clearUpdateRanges()}l.onUploadCallback()}function a(c,l){return c.start-l.start}function r(c){return c.isInterleavedBufferAttribute&&(c=c.data),e.get(c)}function s(c){c.isInterleavedBufferAttribute&&(c=c.data);let l=e.get(c);l&&(i.deleteBuffer(l.buffer),e.delete(c))}function o(c,l){if(c.isInterleavedBufferAttribute&&(c=c.data),c.isGLBufferAttribute){let f=e.get(c);(!f||f.version<c.version)&&e.set(c,{buffer:c.buffer,type:c.type,bytesPerElement:c.elementSize,version:c.version});return}let d=e.get(c);if(d===void 0)e.set(c,t(c,l));else if(d.version<c.version){if(d.size!==c.array.byteLength)throw new Error("THREE.WebGLAttributes: The size of the buffer attribute's array buffer does not match the original size. Resizing buffer attributes is not supported.");n(d.buffer,c,l),d.version=c.version}}return{get:r,remove:s,update:o}}var k1=`#ifdef USE_ALPHAHASH
	if ( diffuseColor.a < getAlphaHashThreshold( vPosition ) ) discard;
#endif`,P1=`#ifdef USE_ALPHAHASH
	const float ALPHA_HASH_SCALE = 0.05;
	float hash2D( vec2 value ) {
		return fract( 1.0e4 * sin( 17.0 * value.x + 0.1 * value.y ) * ( 0.1 + abs( sin( 13.0 * value.y + value.x ) ) ) );
	}
	float hash3D( vec3 value ) {
		return hash2D( vec2( hash2D( value.xy ), value.z ) );
	}
	float getAlphaHashThreshold( vec3 position ) {
		float maxDeriv = max(
			length( dFdx( position.xyz ) ),
			length( dFdy( position.xyz ) )
		);
		float pixScale = 1.0 / ( ALPHA_HASH_SCALE * maxDeriv );
		vec2 pixScales = vec2(
			exp2( floor( log2( pixScale ) ) ),
			exp2( ceil( log2( pixScale ) ) )
		);
		vec2 alpha = vec2(
			hash3D( floor( pixScales.x * position.xyz ) ),
			hash3D( floor( pixScales.y * position.xyz ) )
		);
		float lerpFactor = fract( log2( pixScale ) );
		float x = ( 1.0 - lerpFactor ) * alpha.x + lerpFactor * alpha.y;
		float a = min( lerpFactor, 1.0 - lerpFactor );
		vec3 cases = vec3(
			x * x / ( 2.0 * a * ( 1.0 - a ) ),
			( x - 0.5 * a ) / ( 1.0 - a ),
			1.0 - ( ( 1.0 - x ) * ( 1.0 - x ) / ( 2.0 * a * ( 1.0 - a ) ) )
		);
		float threshold = ( x < ( 1.0 - a ) )
			? ( ( x < a ) ? cases.x : cases.y )
			: cases.z;
		return clamp( threshold , 1.0e-6, 1.0 );
	}
#endif`,L1=`#ifdef USE_ALPHAMAP
	diffuseColor.a *= texture2D( alphaMap, vAlphaMapUv ).g;
#endif`,D1=`#ifdef USE_ALPHAMAP
	uniform sampler2D alphaMap;
#endif`,F1=`#ifdef USE_ALPHATEST
	#ifdef ALPHA_TO_COVERAGE
	diffuseColor.a = smoothstep( alphaTest, alphaTest + fwidth( diffuseColor.a ), diffuseColor.a );
	if ( diffuseColor.a == 0.0 ) discard;
	#else
	if ( diffuseColor.a < alphaTest ) discard;
	#endif
#endif`,N1=`#ifdef USE_ALPHATEST
	uniform float alphaTest;
#endif`,U1=`#ifdef USE_AOMAP
	float ambientOcclusion = ( texture2D( aoMap, vAoMapUv ).r - 1.0 ) * aoMapIntensity + 1.0;
	#if defined( STANDARD )
		reflectedLight.indirectDiffuse *= computeMultiBounceOcclusion( ambientOcclusion, material.diffuseContribution );
	#else
		reflectedLight.indirectDiffuse *= ambientOcclusion;
	#endif
	#if defined( USE_CLEARCOAT ) 
		clearcoatSpecularIndirect *= computeSpecularOcclusion( saturate( dot( geometryClearcoatNormal, geometryViewDir ) ), ambientOcclusion, material.clearcoatRoughness );
	#endif
	#if defined( USE_SHEEN ) 
		sheenSpecularIndirect *= ambientOcclusion;
	#endif
	#if defined( STANDARD )
		float dotNV = saturate( dot( geometryNormal, geometryViewDir ) );
		float specularOcclusion = computeSpecularOcclusion( dotNV, ambientOcclusion, material.roughness );
		reflectedLight.indirectSpecular *= computeMultiBounceOcclusion( specularOcclusion, material.specularColorBlended );
	#endif
#endif`,O1=`#ifdef USE_AOMAP
	uniform sampler2D aoMap;
	uniform float aoMapIntensity;
#endif`,B1=`#ifdef USE_BATCHING
	#if ! defined( GL_ANGLE_multi_draw )
	#define gl_DrawID _gl_DrawID
	uniform int _gl_DrawID;
	#endif
	uniform highp sampler2D batchingTexture;
	uniform highp usampler2D batchingIdTexture;
	mat4 getBatchingMatrix( const in float i ) {
		int size = textureSize( batchingTexture, 0 ).x;
		int j = int( i ) * 4;
		int x = j % size;
		int y = j / size;
		vec4 v1 = texelFetch( batchingTexture, ivec2( x, y ), 0 );
		vec4 v2 = texelFetch( batchingTexture, ivec2( x + 1, y ), 0 );
		vec4 v3 = texelFetch( batchingTexture, ivec2( x + 2, y ), 0 );
		vec4 v4 = texelFetch( batchingTexture, ivec2( x + 3, y ), 0 );
		return mat4( v1, v2, v3, v4 );
	}
	float getIndirectIndex( const in int i ) {
		int size = textureSize( batchingIdTexture, 0 ).x;
		int x = i % size;
		int y = i / size;
		return float( texelFetch( batchingIdTexture, ivec2( x, y ), 0 ).r );
	}
#endif
#ifdef USE_BATCHING_COLOR
	uniform sampler2D batchingColorTexture;
	vec4 getBatchingColor( const in float i ) {
		int size = textureSize( batchingColorTexture, 0 ).x;
		int j = int( i );
		int x = j % size;
		int y = j / size;
		return texelFetch( batchingColorTexture, ivec2( x, y ), 0 );
	}
#endif`,z1=`#ifdef USE_BATCHING
	mat4 batchingMatrix = getBatchingMatrix( getIndirectIndex( gl_DrawID ) );
#endif`,H1=`vec3 transformed = vec3( position );
#ifdef USE_ALPHAHASH
	vPosition = vec3( position );
#endif`,G1=`vec3 objectNormal = vec3( normal );
#ifdef USE_TANGENT
	vec3 objectTangent = vec3( tangent.xyz );
#endif`,V1=`float G_BlinnPhong_Implicit( ) {
	return 0.25;
}
float D_BlinnPhong( const in float shininess, const in float dotNH ) {
	return RECIPROCAL_PI * ( shininess * 0.5 + 1.0 ) * pow( dotNH, shininess );
}
vec3 BRDF_BlinnPhong( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in vec3 specularColor, const in float shininess ) {
	vec3 halfDir = normalize( lightDir + viewDir );
	float dotNH = saturate( dot( normal, halfDir ) );
	float dotVH = saturate( dot( viewDir, halfDir ) );
	vec3 F = F_Schlick( specularColor, 1.0, dotVH );
	float G = G_BlinnPhong_Implicit( );
	float D = D_BlinnPhong( shininess, dotNH );
	return F * ( G * D );
} // validated`,j1=`#ifdef USE_IRIDESCENCE
	const mat3 XYZ_TO_REC709 = mat3(
		 3.2404542, -0.9692660,  0.0556434,
		-1.5371385,  1.8760108, -0.2040259,
		-0.4985314,  0.0415560,  1.0572252
	);
	vec3 Fresnel0ToIor( vec3 fresnel0 ) {
		vec3 sqrtF0 = sqrt( fresnel0 );
		return ( vec3( 1.0 ) + sqrtF0 ) / ( vec3( 1.0 ) - sqrtF0 );
	}
	vec3 IorToFresnel0( vec3 transmittedIor, float incidentIor ) {
		return pow2( ( transmittedIor - vec3( incidentIor ) ) / ( transmittedIor + vec3( incidentIor ) ) );
	}
	float IorToFresnel0( float transmittedIor, float incidentIor ) {
		return pow2( ( transmittedIor - incidentIor ) / ( transmittedIor + incidentIor ));
	}
	vec3 evalSensitivity( float OPD, vec3 shift ) {
		float phase = 2.0 * PI * OPD * 1.0e-9;
		vec3 val = vec3( 5.4856e-13, 4.4201e-13, 5.2481e-13 );
		vec3 pos = vec3( 1.6810e+06, 1.7953e+06, 2.2084e+06 );
		vec3 var = vec3( 4.3278e+09, 9.3046e+09, 6.6121e+09 );
		vec3 xyz = val * sqrt( 2.0 * PI * var ) * cos( pos * phase + shift ) * exp( - pow2( phase ) * var );
		xyz.x += 9.7470e-14 * sqrt( 2.0 * PI * 4.5282e+09 ) * cos( 2.2399e+06 * phase + shift[ 0 ] ) * exp( - 4.5282e+09 * pow2( phase ) );
		xyz /= 1.0685e-7;
		vec3 rgb = XYZ_TO_REC709 * xyz;
		return rgb;
	}
	vec3 evalIridescence( float outsideIOR, float eta2, float cosTheta1, float thinFilmThickness, vec3 baseF0 ) {
		vec3 I;
		float iridescenceIOR = mix( outsideIOR, eta2, smoothstep( 0.0, 0.03, thinFilmThickness ) );
		float sinTheta2Sq = pow2( outsideIOR / iridescenceIOR ) * ( 1.0 - pow2( cosTheta1 ) );
		float cosTheta2Sq = 1.0 - sinTheta2Sq;
		if ( cosTheta2Sq < 0.0 ) {
			return vec3( 1.0 );
		}
		float cosTheta2 = sqrt( cosTheta2Sq );
		float R0 = IorToFresnel0( iridescenceIOR, outsideIOR );
		float R12 = F_Schlick( R0, 1.0, cosTheta1 );
		float T121 = 1.0 - R12;
		float phi12 = 0.0;
		if ( iridescenceIOR < outsideIOR ) phi12 = PI;
		float phi21 = PI - phi12;
		vec3 baseIOR = Fresnel0ToIor( clamp( baseF0, 0.0, 0.9999 ) );		vec3 R1 = IorToFresnel0( baseIOR, iridescenceIOR );
		vec3 R23 = F_Schlick( R1, 1.0, cosTheta2 );
		vec3 phi23 = vec3( 0.0 );
		if ( baseIOR[ 0 ] < iridescenceIOR ) phi23[ 0 ] = PI;
		if ( baseIOR[ 1 ] < iridescenceIOR ) phi23[ 1 ] = PI;
		if ( baseIOR[ 2 ] < iridescenceIOR ) phi23[ 2 ] = PI;
		float OPD = 2.0 * iridescenceIOR * thinFilmThickness * cosTheta2;
		vec3 phi = vec3( phi21 ) + phi23;
		vec3 R123 = clamp( R12 * R23, 1e-5, 0.9999 );
		vec3 r123 = sqrt( R123 );
		vec3 Rs = pow2( T121 ) * R23 / ( vec3( 1.0 ) - R123 );
		vec3 C0 = R12 + Rs;
		I = C0;
		vec3 Cm = Rs - T121;
		for ( int m = 1; m <= 2; ++ m ) {
			Cm *= r123;
			vec3 Sm = 2.0 * evalSensitivity( float( m ) * OPD, float( m ) * phi );
			I += Cm * Sm;
		}
		return max( I, vec3( 0.0 ) );
	}
#endif`,W1=`#ifdef USE_BUMPMAP
	uniform sampler2D bumpMap;
	uniform float bumpScale;
	vec2 dHdxy_fwd() {
		vec2 dSTdx = dFdx( vBumpMapUv );
		vec2 dSTdy = dFdy( vBumpMapUv );
		float Hll = bumpScale * texture2D( bumpMap, vBumpMapUv ).x;
		float dBx = bumpScale * texture2D( bumpMap, vBumpMapUv + dSTdx ).x - Hll;
		float dBy = bumpScale * texture2D( bumpMap, vBumpMapUv + dSTdy ).x - Hll;
		return vec2( dBx, dBy );
	}
	vec3 perturbNormalArb( vec3 surf_pos, vec3 surf_norm, vec2 dHdxy, float faceDirection ) {
		vec3 vSigmaX = normalize( dFdx( surf_pos.xyz ) );
		vec3 vSigmaY = normalize( dFdy( surf_pos.xyz ) );
		vec3 vN = surf_norm;
		vec3 R1 = cross( vSigmaY, vN );
		vec3 R2 = cross( vN, vSigmaX );
		float fDet = dot( vSigmaX, R1 ) * faceDirection;
		vec3 vGrad = sign( fDet ) * ( dHdxy.x * R1 + dHdxy.y * R2 );
		return normalize( abs( fDet ) * surf_norm - vGrad );
	}
#endif`,q1=`#if NUM_CLIPPING_PLANES > 0
	vec4 plane;
	#ifdef ALPHA_TO_COVERAGE
		float distanceToPlane, distanceGradient;
		float clipOpacity = 1.0;
		#pragma unroll_loop_start
		for ( int i = 0; i < UNION_CLIPPING_PLANES; i ++ ) {
			plane = clippingPlanes[ i ];
			distanceToPlane = - dot( vClipPosition, plane.xyz ) + plane.w;
			distanceGradient = fwidth( distanceToPlane ) / 2.0;
			clipOpacity *= smoothstep( - distanceGradient, distanceGradient, distanceToPlane );
			if ( clipOpacity == 0.0 ) discard;
		}
		#pragma unroll_loop_end
		#if UNION_CLIPPING_PLANES < NUM_CLIPPING_PLANES
			float unionClipOpacity = 1.0;
			#pragma unroll_loop_start
			for ( int i = UNION_CLIPPING_PLANES; i < NUM_CLIPPING_PLANES; i ++ ) {
				plane = clippingPlanes[ i ];
				distanceToPlane = - dot( vClipPosition, plane.xyz ) + plane.w;
				distanceGradient = fwidth( distanceToPlane ) / 2.0;
				unionClipOpacity *= 1.0 - smoothstep( - distanceGradient, distanceGradient, distanceToPlane );
			}
			#pragma unroll_loop_end
			clipOpacity *= 1.0 - unionClipOpacity;
		#endif
		diffuseColor.a *= clipOpacity;
		if ( diffuseColor.a == 0.0 ) discard;
	#else
		#pragma unroll_loop_start
		for ( int i = 0; i < UNION_CLIPPING_PLANES; i ++ ) {
			plane = clippingPlanes[ i ];
			if ( dot( vClipPosition, plane.xyz ) > plane.w ) discard;
		}
		#pragma unroll_loop_end
		#if UNION_CLIPPING_PLANES < NUM_CLIPPING_PLANES
			bool clipped = true;
			#pragma unroll_loop_start
			for ( int i = UNION_CLIPPING_PLANES; i < NUM_CLIPPING_PLANES; i ++ ) {
				plane = clippingPlanes[ i ];
				clipped = ( dot( vClipPosition, plane.xyz ) > plane.w ) && clipped;
			}
			#pragma unroll_loop_end
			if ( clipped ) discard;
		#endif
	#endif
#endif`,X1=`#if NUM_CLIPPING_PLANES > 0
	varying vec3 vClipPosition;
	uniform vec4 clippingPlanes[ NUM_CLIPPING_PLANES ];
#endif`,K1=`#if NUM_CLIPPING_PLANES > 0
	varying vec3 vClipPosition;
#endif`,J1=`#if NUM_CLIPPING_PLANES > 0
	vClipPosition = - mvPosition.xyz;
#endif`,Y1=`#if defined( USE_COLOR ) || defined( USE_COLOR_ALPHA )
	diffuseColor *= vColor;
#endif`,Z1=`#if defined( USE_COLOR ) || defined( USE_COLOR_ALPHA )
	varying vec4 vColor;
#endif`,Q1=`#if defined( USE_COLOR ) || defined( USE_COLOR_ALPHA ) || defined( USE_INSTANCING_COLOR ) || defined( USE_BATCHING_COLOR )
	varying vec4 vColor;
#endif`,$1=`#if defined( USE_COLOR ) || defined( USE_COLOR_ALPHA ) || defined( USE_INSTANCING_COLOR ) || defined( USE_BATCHING_COLOR )
	vColor = vec4( 1.0 );
#endif
#ifdef USE_COLOR_ALPHA
	vColor *= color;
#elif defined( USE_COLOR )
	vColor.rgb *= color;
#endif
#ifdef USE_INSTANCING_COLOR
	vColor.rgb *= instanceColor.rgb;
#endif
#ifdef USE_BATCHING_COLOR
	vColor *= getBatchingColor( getIndirectIndex( gl_DrawID ) );
#endif`,ex=`#define PI 3.141592653589793
#define PI2 6.283185307179586
#define PI_HALF 1.5707963267948966
#define RECIPROCAL_PI 0.3183098861837907
#define RECIPROCAL_PI2 0.15915494309189535
#define EPSILON 1e-6
#ifndef saturate
#define saturate( a ) clamp( a, 0.0, 1.0 )
#endif
#define whiteComplement( a ) ( 1.0 - saturate( a ) )
float pow2( const in float x ) { return x*x; }
vec3 pow2( const in vec3 x ) { return x*x; }
float pow3( const in float x ) { return x*x*x; }
float pow4( const in float x ) { float x2 = x*x; return x2*x2; }
float max3( const in vec3 v ) { return max( max( v.x, v.y ), v.z ); }
float average( const in vec3 v ) { return dot( v, vec3( 0.3333333 ) ); }
highp float rand( const in vec2 uv ) {
	const highp float a = 12.9898, b = 78.233, c = 43758.5453;
	highp float dt = dot( uv.xy, vec2( a,b ) ), sn = mod( dt, PI );
	return fract( sin( sn ) * c );
}
#ifdef HIGH_PRECISION
	float precisionSafeLength( vec3 v ) { return length( v ); }
#else
	float precisionSafeLength( vec3 v ) {
		float maxComponent = max3( abs( v ) );
		return length( v / maxComponent ) * maxComponent;
	}
#endif
struct IncidentLight {
	vec3 color;
	vec3 direction;
	bool visible;
};
struct ReflectedLight {
	vec3 directDiffuse;
	vec3 directSpecular;
	vec3 indirectDiffuse;
	vec3 indirectSpecular;
};
#ifdef USE_ALPHAHASH
	varying vec3 vPosition;
#endif
vec3 transformDirection( in vec3 dir, in mat4 matrix ) {
	return normalize( ( matrix * vec4( dir, 0.0 ) ).xyz );
}
#define inverseTransformDirection transformDirectionByInverseViewMatrix
vec3 transformNormalByInverseViewMatrix( in vec3 normal, in mat4 viewMatrix ) {
	return normalize( ( vec4( normal, 0.0 ) * viewMatrix ).xyz );
}
vec3 transformDirectionByInverseViewMatrix( in vec3 dir, in mat4 viewMatrix ) {
	return normalize( ( vec4( dir, 0.0 ) * viewMatrix ).xyz );
}
bool isPerspectiveMatrix( mat4 m ) {
	return m[ 2 ][ 3 ] == - 1.0;
}
vec2 equirectUv( in vec3 dir ) {
	float u = atan( dir.z, dir.x ) * RECIPROCAL_PI2 + 0.5;
	float v = asin( clamp( dir.y, - 1.0, 1.0 ) ) * RECIPROCAL_PI + 0.5;
	return vec2( u, v );
}
vec3 BRDF_Lambert( const in vec3 diffuseColor ) {
	return RECIPROCAL_PI * diffuseColor;
}
vec3 F_Schlick( const in vec3 f0, const in float f90, const in float dotVH ) {
	float fresnel = exp2( ( - 5.55473 * dotVH - 6.98316 ) * dotVH );
	return f0 * ( 1.0 - fresnel ) + ( f90 * fresnel );
}
float F_Schlick( const in float f0, const in float f90, const in float dotVH ) {
	float fresnel = exp2( ( - 5.55473 * dotVH - 6.98316 ) * dotVH );
	return f0 * ( 1.0 - fresnel ) + ( f90 * fresnel );
} // validated`,tx=`vec3 transformedNormal = objectNormal;
#ifdef USE_TANGENT
	vec3 transformedTangent = objectTangent;
#endif
#ifdef USE_BATCHING
	mat3 bm = mat3( batchingMatrix );
	transformedNormal /= vec3( dot( bm[ 0 ], bm[ 0 ] ), dot( bm[ 1 ], bm[ 1 ] ), dot( bm[ 2 ], bm[ 2 ] ) );
	transformedNormal = bm * transformedNormal;
	#ifdef USE_TANGENT
		transformedTangent = bm * transformedTangent;
	#endif
#endif
#ifdef USE_INSTANCING
	mat3 im = mat3( instanceMatrix );
	transformedNormal /= vec3( dot( im[ 0 ], im[ 0 ] ), dot( im[ 1 ], im[ 1 ] ), dot( im[ 2 ], im[ 2 ] ) );
	transformedNormal = im * transformedNormal;
	#ifdef USE_TANGENT
		transformedTangent = im * transformedTangent;
	#endif
#endif
transformedNormal = normalMatrix * transformedNormal;
#ifdef FLIP_SIDED
	transformedNormal = - transformedNormal;
#endif
#ifdef USE_TANGENT
	transformedTangent = ( modelViewMatrix * vec4( transformedTangent, 0.0 ) ).xyz;
#endif`,nx=`#ifdef USE_DISPLACEMENTMAP
	uniform sampler2D displacementMap;
	uniform float displacementScale;
	uniform float displacementBias;
#endif`,ix=`#ifdef USE_DISPLACEMENTMAP
	transformed += normalize( objectNormal ) * ( texture2D( displacementMap, vDisplacementMapUv ).x * displacementScale + displacementBias );
#endif`,ax=`#ifdef USE_EMISSIVEMAP
	vec4 emissiveColor = texture2D( emissiveMap, vEmissiveMapUv );
	#ifdef DECODE_VIDEO_TEXTURE_EMISSIVE
		emissiveColor = sRGBTransferEOTF( emissiveColor );
	#endif
	totalEmissiveRadiance *= emissiveColor.rgb;
#endif`,rx=`#ifdef USE_EMISSIVEMAP
	uniform sampler2D emissiveMap;
#endif`,sx="gl_FragColor = linearToOutputTexel( gl_FragColor );",ox=`vec4 LinearTransferOETF( in vec4 value ) {
	return value;
}
vec4 sRGBTransferEOTF( in vec4 value ) {
	return vec4( mix( pow( value.rgb * 0.9478672986 + vec3( 0.0521327014 ), vec3( 2.4 ) ), value.rgb * 0.0773993808, vec3( lessThanEqual( value.rgb, vec3( 0.04045 ) ) ) ), value.a );
}
vec4 sRGBTransferOETF( in vec4 value ) {
	return vec4( mix( pow( value.rgb, vec3( 0.41666 ) ) * 1.055 - vec3( 0.055 ), value.rgb * 12.92, vec3( lessThanEqual( value.rgb, vec3( 0.0031308 ) ) ) ), value.a );
}`,cx=`#ifdef USE_ENVMAP
	#ifdef ENV_WORLDPOS
		vec3 cameraToFrag;
		if ( isOrthographic ) {
			cameraToFrag = normalize( vec3( - viewMatrix[ 0 ][ 2 ], - viewMatrix[ 1 ][ 2 ], - viewMatrix[ 2 ][ 2 ] ) );
		} else {
			cameraToFrag = normalize( vWorldPosition - cameraPosition );
		}
		vec3 worldNormal = transformNormalByInverseViewMatrix( normal, viewMatrix );
		#ifdef ENVMAP_MODE_REFLECTION
			vec3 reflectVec = reflect( cameraToFrag, worldNormal );
		#else
			vec3 reflectVec = refract( cameraToFrag, worldNormal, refractionRatio );
		#endif
	#else
		vec3 reflectVec = vReflect;
	#endif
	#ifdef ENVMAP_TYPE_CUBE
		vec4 envColor = textureCube( envMap, envMapRotation * reflectVec );
		#ifdef ENVMAP_BLENDING_MULTIPLY
			outgoingLight = mix( outgoingLight, outgoingLight * envColor.xyz, specularStrength * reflectivity );
		#elif defined( ENVMAP_BLENDING_MIX )
			outgoingLight = mix( outgoingLight, envColor.xyz, specularStrength * reflectivity );
		#elif defined( ENVMAP_BLENDING_ADD )
			outgoingLight += envColor.xyz * specularStrength * reflectivity;
		#endif
	#endif
#endif`,lx=`#ifdef USE_ENVMAP
	uniform float envMapIntensity;
	uniform mat3 envMapRotation;
	uniform samplerCube envMap;
	#ifdef ENVMAP_TYPE_PMREM
		float roughnessToMip( const in float roughness ) {
			float r = clamp( roughness, 0.0, 1.0 );
			return ENVMAP_MAX_LOD * r * ( 2.0 - r );
		}
	#endif
#endif`,dx=`#ifdef USE_ENVMAP
	uniform float reflectivity;
	#if defined( USE_BUMPMAP ) || defined( USE_NORMALMAP ) || defined( PHONG ) || defined( LAMBERT )
		#define ENV_WORLDPOS
	#endif
	#ifdef ENV_WORLDPOS
		varying vec3 vWorldPosition;
		uniform float refractionRatio;
	#else
		varying vec3 vReflect;
	#endif
#endif`,hx=`#ifdef USE_ENVMAP
	#if defined( USE_BUMPMAP ) || defined( USE_NORMALMAP ) || defined( PHONG ) || defined( LAMBERT )
		#define ENV_WORLDPOS
	#endif
	#ifdef ENV_WORLDPOS
		
		varying vec3 vWorldPosition;
	#else
		varying vec3 vReflect;
		uniform float refractionRatio;
	#endif
#endif`,fx=`#ifdef USE_ENVMAP
	#ifdef ENV_WORLDPOS
		vWorldPosition = worldPosition.xyz;
	#else
		vec3 cameraToVertex;
		if ( isOrthographic ) {
			cameraToVertex = normalize( vec3( - viewMatrix[ 0 ][ 2 ], - viewMatrix[ 1 ][ 2 ], - viewMatrix[ 2 ][ 2 ] ) );
		} else {
			cameraToVertex = normalize( worldPosition.xyz - cameraPosition );
		}
		vec3 worldNormal = transformNormalByInverseViewMatrix( transformedNormal, viewMatrix );
		#ifdef ENVMAP_MODE_REFLECTION
			vReflect = reflect( cameraToVertex, worldNormal );
		#else
			vReflect = refract( cameraToVertex, worldNormal, refractionRatio );
		#endif
	#endif
#endif`,ux=`#ifdef USE_FOG
	vFogDepth = - mvPosition.z;
#endif`,px=`#ifdef USE_FOG
	varying float vFogDepth;
#endif`,mx=`#ifdef USE_FOG
	#ifdef FOG_EXP2
		float fogFactor = 1.0 - exp( - fogDensity * fogDensity * vFogDepth * vFogDepth );
	#else
		float fogFactor = smoothstep( fogNear, fogFar, vFogDepth );
	#endif
	gl_FragColor.rgb = mix( gl_FragColor.rgb, fogColor, fogFactor );
#endif`,bx=`#ifdef USE_FOG
	uniform vec3 fogColor;
	varying float vFogDepth;
	#ifdef FOG_EXP2
		uniform float fogDensity;
	#else
		uniform float fogNear;
		uniform float fogFar;
	#endif
#endif`,gx=`#ifdef USE_GRADIENTMAP
	uniform sampler2D gradientMap;
#endif
vec3 getGradientIrradiance( vec3 normal, vec3 lightDirection ) {
	float dotNL = dot( normal, lightDirection );
	vec2 coord = vec2( dotNL * 0.5 + 0.5, 0.0 );
	#ifdef USE_GRADIENTMAP
		return vec3( textureLod( gradientMap, coord, 0.0 ).r );
	#else
		vec2 fw = fwidth( coord ) * 0.5;
		return mix( vec3( 0.7 ), vec3( 1.0 ), smoothstep( 0.7 - fw.x, 0.7 + fw.x, coord.x ) );
	#endif
}`,xx=`#ifdef USE_LIGHTMAP
	uniform sampler2D lightMap;
	uniform float lightMapIntensity;
#endif`,vx=`LambertMaterial material;
material.diffuseColor = diffuseColor.rgb;
material.specularStrength = specularStrength;`,yx=`varying vec3 vViewPosition;
struct LambertMaterial {
	vec3 diffuseColor;
	float specularStrength;
};
void RE_Direct_Lambert( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in LambertMaterial material, inout ReflectedLight reflectedLight ) {
	float dotNL = saturate( dot( geometryNormal, directLight.direction ) );
	vec3 irradiance = dotNL * directLight.color;
	reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
void RE_IndirectDiffuse_Lambert( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in LambertMaterial material, inout ReflectedLight reflectedLight ) {
	reflectedLight.indirectDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
#define RE_Direct				RE_Direct_Lambert
#define RE_IndirectDiffuse		RE_IndirectDiffuse_Lambert`,_x=`uniform bool receiveShadow;
uniform vec3 ambientLightColor;
vec3 getAmbientLightIrradiance( const in vec3 ambientLightColor ) {
	vec3 irradiance = ambientLightColor;
	return irradiance;
}
float getDistanceAttenuation( const in float lightDistance, const in float cutoffDistance, const in float decayExponent ) {
	float distanceFalloff = 1.0 / max( pow( lightDistance, decayExponent ), 0.01 );
	if ( cutoffDistance > 0.0 ) {
		distanceFalloff *= pow2( saturate( 1.0 - pow4( lightDistance / cutoffDistance ) ) );
	}
	return distanceFalloff;
}
float getSpotAttenuation( const in float coneCosine, const in float penumbraCosine, const in float angleCosine ) {
	return smoothstep( coneCosine, penumbraCosine, angleCosine );
}
#if NUM_SUN_LIGHTS > 0
	struct SunLight {
		vec3 direction;
		vec3 color;
	};
	uniform SunLight sunLights[ NUM_SUN_LIGHTS ];
	void getSunLightInfo( const in SunLight sunLight, out IncidentLight light ) {
		light.color = sunLight.color;
		light.direction = sunLight.direction;
		light.visible = true;
	}
#endif
#if NUM_DIR_LIGHTS > 0
	struct DirectionalLight {
		vec3 direction;
		vec3 color;
	};
	uniform DirectionalLight directionalLights[ NUM_DIR_LIGHTS ];
	void getDirectionalLightInfo( const in DirectionalLight directionalLight, out IncidentLight light ) {
		light.color = directionalLight.color;
		light.direction = directionalLight.direction;
		light.visible = true;
	}
#endif
#if NUM_POINT_LIGHTS > 0
	struct PointLight {
		vec3 position;
		vec3 color;
		float distance;
		float decay;
	};
	uniform PointLight pointLights[ NUM_POINT_LIGHTS ];
	void getPointLightInfo( const in PointLight pointLight, const in vec3 geometryPosition, out IncidentLight light ) {
		vec3 lVector = pointLight.position - geometryPosition;
		light.direction = normalize( lVector );
		float lightDistance = length( lVector );
		light.color = pointLight.color;
		light.color *= getDistanceAttenuation( lightDistance, pointLight.distance, pointLight.decay );
		light.visible = ( light.color != vec3( 0.0 ) );
	}
#endif
#if NUM_SPOT_LIGHTS > 0
	struct SpotLight {
		vec3 position;
		vec3 direction;
		vec3 color;
		float distance;
		float decay;
		float coneCos;
		float penumbraCos;
	};
	uniform SpotLight spotLights[ NUM_SPOT_LIGHTS ];
	void getSpotLightInfo( const in SpotLight spotLight, const in vec3 geometryPosition, out IncidentLight light ) {
		vec3 lVector = spotLight.position - geometryPosition;
		light.direction = normalize( lVector );
		float angleCos = dot( light.direction, spotLight.direction );
		float spotAttenuation = getSpotAttenuation( spotLight.coneCos, spotLight.penumbraCos, angleCos );
		if ( spotAttenuation > 0.0 ) {
			float lightDistance = length( lVector );
			light.color = spotLight.color * spotAttenuation;
			light.color *= getDistanceAttenuation( lightDistance, spotLight.distance, spotLight.decay );
			light.visible = ( light.color != vec3( 0.0 ) );
		} else {
			light.color = vec3( 0.0 );
			light.visible = false;
		}
	}
#endif
#if NUM_RECT_AREA_LIGHTS > 0
	struct RectAreaLight {
		vec3 color;
		vec3 position;
		vec3 halfWidth;
		vec3 halfHeight;
	};
	uniform sampler2D ltc_1;	uniform sampler2D ltc_2;
	uniform RectAreaLight rectAreaLights[ NUM_RECT_AREA_LIGHTS ];
#endif
#if NUM_HEMI_LIGHTS > 0
	struct HemisphereLight {
		vec3 direction;
		vec3 skyColor;
		vec3 groundColor;
	};
	uniform HemisphereLight hemisphereLights[ NUM_HEMI_LIGHTS ];
	vec3 getHemisphereLightIrradiance( const in HemisphereLight hemiLight, const in vec3 normal ) {
		float dotNL = dot( normal, hemiLight.direction );
		float hemiDiffuseWeight = 0.5 * dotNL + 0.5;
		vec3 irradiance = mix( hemiLight.groundColor, hemiLight.skyColor, hemiDiffuseWeight );
		return irradiance;
	}
	vec3 getHemisphereLightRadiance( const in HemisphereLight hemiLight, const in vec3 radianceVec, const in float roughness ) {
		float alpha = pow2( roughness );
		float t = 2.0 * alpha / ( 1.0 + alpha );
		float dotRL = dot( radianceVec, hemiLight.direction );
		float pixelHalfWidth = 0.5 * length( vec2( dFdx( dotRL ), dFdy( dotRL ) ) );
		float lobeWidth2 = pow2( t ) * ( 1.0 - pow2( dotRL ) );
		float upper = sqrt( pow2( dotRL + pixelHalfWidth ) + lobeWidth2 );
		float lower = sqrt( pow2( dotRL - pixelHalfWidth ) + lobeWidth2 );
		float hemiSpecularWeight = saturate( dotRL / max( upper + lower, 2e-4 ) + 0.5 );
		return mix( hemiLight.groundColor, hemiLight.skyColor, hemiSpecularWeight ) * RECIPROCAL_PI;
	}
#endif
vec3 getIndirectLightRadiance( const in vec3 lookupVec, const in vec3 lookupNormal, const in float roughness ) {
	vec3 radiance = getAmbientLightIrradiance( ambientLightColor ) * RECIPROCAL_PI;
	#if ( NUM_HEMI_LIGHTS > 0 )
		vec3 radianceVec = normalize( mix( lookupVec, lookupNormal, pow4( roughness ) ) );
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_HEMI_LIGHTS; i ++ ) {
			radiance += getHemisphereLightRadiance( hemisphereLights[ i ], radianceVec, roughness );
		}
		#pragma unroll_loop_end
	#endif
	return radiance;
}
#include <lightprobes_pars_fragment>`,Mx=`#ifdef USE_ANISOTROPY
	vec3 getAnisotropyBentNormal( const in vec3 viewDir, const in vec3 normal, const in float roughness, const in vec3 bitangent, const in float anisotropy ) {
		vec3 bentNormal = cross( bitangent, viewDir );
		bentNormal = normalize( cross( bentNormal, bitangent ) );
		return normalize( mix( bentNormal, normal, pow2( pow2( 1.0 - anisotropy * ( 1.0 - roughness ) ) ) ) );
	}
#endif
#ifdef USE_ENVMAP
	vec3 getIBLIrradiance( const in vec3 normal ) {
		#ifdef ENVMAP_TYPE_PMREM
			vec3 worldNormal = transformNormalByInverseViewMatrix( normal, viewMatrix );
			vec4 envMapColor = textureLod( envMap, envMapRotation * worldNormal, ENVMAP_MAX_LOD );
			return PI * envMapColor.rgb * envMapIntensity;
		#else
			return vec3( 0.0 );
		#endif
	}
	vec3 getIBLRadiance( const in vec3 viewDir, const in vec3 normal, const in float roughness ) {
		#ifdef ENVMAP_TYPE_PMREM
			vec3 reflectVec = reflect( - viewDir, normal );
			reflectVec = normalize( mix( reflectVec, normal, pow4( roughness ) ) );
			reflectVec = transformDirectionByInverseViewMatrix( reflectVec, viewMatrix );
			vec4 envMapColor = textureLod( envMap, envMapRotation * reflectVec, roughnessToMip( roughness ) );
			return envMapColor.rgb * envMapIntensity;
		#else
			return vec3( 0.0 );
		#endif
	}
	#ifdef USE_RETROREFLECTION
		vec3 getIBLRetroRadiance( const in vec3 viewDir, const in vec3 normal, const in float roughness ) {
			#ifdef ENVMAP_TYPE_PMREM
				vec3 retroVec = normalize( mix( viewDir, normal, pow4( roughness ) ) );
				retroVec = transformDirectionByInverseViewMatrix( retroVec, viewMatrix );
				vec4 envMapColor = textureLod( envMap, envMapRotation * retroVec, roughnessToMip( roughness ) );
				return envMapColor.rgb * envMapIntensity;
			#else
				return vec3( 0.0 );
			#endif
		}
	#endif
	#ifdef USE_ANISOTROPY
		vec3 getIBLAnisotropyRadiance( const in vec3 viewDir, const in vec3 normal, const in float roughness, const in vec3 bitangent, const in float anisotropy ) {
			#ifdef ENVMAP_TYPE_PMREM
				return getIBLRadiance( viewDir, getAnisotropyBentNormal( viewDir, normal, roughness, bitangent, anisotropy ), roughness );
			#else
				return vec3( 0.0 );
			#endif
		}
		#ifdef USE_RETROREFLECTION
			vec3 getIBLAnisotropyRetroRadiance( const in vec3 viewDir, const in vec3 normal, const in float roughness, const in vec3 bitangent, const in float anisotropy ) {
				#ifdef ENVMAP_TYPE_PMREM
					return getIBLRetroRadiance( viewDir, getAnisotropyBentNormal( viewDir, normal, roughness, bitangent, anisotropy ), roughness );
				#else
					return vec3( 0.0 );
				#endif
			}
		#endif
	#endif
#endif`,wx=`ToonMaterial material;
material.diffuseColor = diffuseColor.rgb;`,Sx=`varying vec3 vViewPosition;
struct ToonMaterial {
	vec3 diffuseColor;
};
void RE_Direct_Toon( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in ToonMaterial material, inout ReflectedLight reflectedLight ) {
	vec3 irradiance = getGradientIrradiance( geometryNormal, directLight.direction ) * directLight.color;
	reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
void RE_IndirectDiffuse_Toon( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in ToonMaterial material, inout ReflectedLight reflectedLight ) {
	reflectedLight.indirectDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
#define RE_Direct				RE_Direct_Toon
#define RE_IndirectDiffuse		RE_IndirectDiffuse_Toon`,Ax=`BlinnPhongMaterial material;
material.diffuseColor = diffuseColor.rgb;
material.specularColor = specular;
material.specularShininess = shininess;
material.specularStrength = specularStrength;`,Tx=`varying vec3 vViewPosition;
struct BlinnPhongMaterial {
	vec3 diffuseColor;
	vec3 specularColor;
	float specularShininess;
	float specularStrength;
};
void RE_Direct_BlinnPhong( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in BlinnPhongMaterial material, inout ReflectedLight reflectedLight ) {
	float dotNL = saturate( dot( geometryNormal, directLight.direction ) );
	vec3 irradiance = dotNL * directLight.color;
	reflectedLight.directDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
	reflectedLight.directSpecular += irradiance * BRDF_BlinnPhong( directLight.direction, geometryViewDir, geometryNormal, material.specularColor, material.specularShininess ) * material.specularStrength;
}
void RE_IndirectDiffuse_BlinnPhong( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in BlinnPhongMaterial material, inout ReflectedLight reflectedLight ) {
	reflectedLight.indirectDiffuse += irradiance * BRDF_Lambert( material.diffuseColor );
}
#define RE_Direct				RE_Direct_BlinnPhong
#define RE_IndirectDiffuse		RE_IndirectDiffuse_BlinnPhong`,Ex=`PhysicalMaterial material;
material.diffuseColor = diffuseColor.rgb;
material.diffuseContribution = diffuseColor.rgb * ( 1.0 - metalnessFactor );
material.metalness = metalnessFactor;
vec3 dxy = max( abs( dFdx( nonPerturbedNormal ) ), abs( dFdy( nonPerturbedNormal ) ) );
float geometryRoughness = max( max( dxy.x, dxy.y ), dxy.z );
material.roughness = max( roughnessFactor, 0.045 );
material.roughness += geometryRoughness;
material.roughness = min( material.roughness, 1.0 );
#ifdef USE_DIFFUSE_ROUGHNESS
	float diffuseRoughnessFactor = diffuseRoughness;
	#ifdef USE_DIFFUSE_ROUGHNESSMAP
		diffuseRoughnessFactor *= texture2D( diffuseRoughnessMap, vDiffuseRoughnessMapUv ).r;
	#endif
	material.diffuseRoughness = saturate( diffuseRoughnessFactor );
#endif
#ifdef IOR
	material.ior = ior;
	#ifdef USE_SPECULAR
		float specularIntensityFactor = specularIntensity;
		vec3 specularColorFactor = specularColor;
		#ifdef USE_SPECULAR_COLORMAP
			specularColorFactor *= texture2D( specularColorMap, vSpecularColorMapUv ).rgb;
		#endif
		#ifdef USE_SPECULAR_INTENSITYMAP
			specularIntensityFactor *= texture2D( specularIntensityMap, vSpecularIntensityMapUv ).a;
		#endif
		material.specularF90 = mix( specularIntensityFactor, 1.0, metalnessFactor );
	#else
		float specularIntensityFactor = 1.0;
		vec3 specularColorFactor = vec3( 1.0 );
		material.specularF90 = 1.0;
	#endif
	material.specularColor = min( pow2( ( material.ior - 1.0 ) / ( material.ior + 1.0 ) ) * specularColorFactor, vec3( 1.0 ) ) * specularIntensityFactor;
	material.specularColorBlended = mix( material.specularColor, diffuseColor.rgb, metalnessFactor );
#else
	material.specularColor = vec3( 0.04 );
	material.specularColorBlended = mix( material.specularColor, diffuseColor.rgb, metalnessFactor );
	material.specularF90 = 1.0;
#endif
#ifdef USE_CLEARCOAT
	material.clearcoat = clearcoat;
	material.clearcoatRoughness = clearcoatRoughness;
	material.clearcoatF0 = vec3( 0.04 );
	material.clearcoatF90 = 1.0;
	#ifdef USE_CLEARCOATMAP
		material.clearcoat *= texture2D( clearcoatMap, vClearcoatMapUv ).x;
	#endif
	#ifdef USE_CLEARCOAT_ROUGHNESSMAP
		material.clearcoatRoughness *= texture2D( clearcoatRoughnessMap, vClearcoatRoughnessMapUv ).y;
	#endif
	material.clearcoat = saturate( material.clearcoat );	material.clearcoatRoughness = max( material.clearcoatRoughness, 0.045 );
	material.clearcoatRoughness += geometryRoughness;
	material.clearcoatRoughness = min( material.clearcoatRoughness, 1.0 );
#endif
#ifdef USE_DISPERSION
	material.dispersion = dispersion;
#endif
#ifdef USE_RETROREFLECTION
	material.retroreflectivity = retroreflectivity;
#endif
#ifdef USE_IRIDESCENCE
	material.iridescence = iridescence;
	material.iridescenceIOR = iridescenceIOR;
	#ifdef USE_IRIDESCENCEMAP
		material.iridescence *= texture2D( iridescenceMap, vIridescenceMapUv ).r;
	#endif
	#ifdef USE_IRIDESCENCE_THICKNESSMAP
		material.iridescenceThickness = (iridescenceThicknessMaximum - iridescenceThicknessMinimum) * texture2D( iridescenceThicknessMap, vIridescenceThicknessMapUv ).g + iridescenceThicknessMinimum;
	#else
		material.iridescenceThickness = iridescenceThicknessMaximum;
	#endif
#endif
#ifdef USE_SHEEN
	material.sheenColor = sheenColor;
	#ifdef USE_SHEEN_COLORMAP
		material.sheenColor *= texture2D( sheenColorMap, vSheenColorMapUv ).rgb;
	#endif
	material.sheenRoughness = clamp( sheenRoughness, 0.0001, 1.0 );
	#ifdef USE_SHEEN_ROUGHNESSMAP
		material.sheenRoughness *= texture2D( sheenRoughnessMap, vSheenRoughnessMapUv ).a;
	#endif
#endif
#ifdef USE_ANISOTROPY
	#ifdef USE_ANISOTROPYMAP
		mat2 anisotropyMat = mat2( anisotropyVector.x, anisotropyVector.y, - anisotropyVector.y, anisotropyVector.x );
		vec3 anisotropyPolar = texture2D( anisotropyMap, vAnisotropyMapUv ).rgb;
		vec2 anisotropyV = anisotropyMat * normalize( 2.0 * anisotropyPolar.rg - vec2( 1.0 ) ) * anisotropyPolar.b;
	#else
		vec2 anisotropyV = anisotropyVector;
	#endif
	material.anisotropy = length( anisotropyV );
	if( material.anisotropy == 0.0 ) {
		anisotropyV = vec2( 1.0, 0.0 );
	} else {
		anisotropyV /= material.anisotropy;
		material.anisotropy = saturate( material.anisotropy );
	}
	material.alphaT = mix( pow2( material.roughness ), 1.0, pow2( material.anisotropy ) );
	material.anisotropyT = tbn[ 0 ] * anisotropyV.x + tbn[ 1 ] * anisotropyV.y;
	material.anisotropyB = tbn[ 1 ] * anisotropyV.x - tbn[ 0 ] * anisotropyV.y;
#endif`,Rx=`uniform sampler2D dfgLUT;
struct PhysicalMaterial {
	vec3 diffuseColor;
	vec3 diffuseContribution;
	vec3 specularColor;
	vec3 specularColorBlended;
	float roughness;
	float metalness;
	float specularF90;
	float dispersion;
	vec2 dfg;
	vec3 multiScatteringCompensation;
	#ifdef USE_DIFFUSE_ROUGHNESS
		float diffuseRoughness;
	#endif
	#ifdef USE_RETROREFLECTION
		float retroreflectivity;
	#endif
	#ifdef USE_CLEARCOAT
		float clearcoat;
		float clearcoatRoughness;
		vec3 clearcoatF0;
		float clearcoatF90;
	#endif
	#ifdef USE_IRIDESCENCE
		float iridescence;
		float iridescenceIOR;
		float iridescenceThickness;
		vec3 iridescenceFresnel;
		vec3 iridescenceF0Dielectric;
		vec3 iridescenceF0Metallic;
	#endif
	#ifdef USE_SHEEN
		vec3 sheenColor;
		float sheenRoughness;
	#endif
	#ifdef IOR
		float ior;
	#endif
	#ifdef USE_TRANSMISSION
		float transmission;
		float transmissionAlpha;
		float thickness;
		float attenuationDistance;
		vec3 attenuationColor;
	#endif
	#ifdef USE_ANISOTROPY
		float anisotropy;
		float alphaT;
		vec3 anisotropyT;
		vec3 anisotropyB;
	#endif
};
vec3 clearcoatSpecularDirect = vec3( 0.0 );
vec3 clearcoatSpecularIndirect = vec3( 0.0 );
vec3 sheenSpecularDirect = vec3( 0.0 );
vec3 sheenSpecularIndirect = vec3(0.0 );
vec3 Schlick_to_F0( const in vec3 f, const in float f90, const in float dotVH ) {
    float x = clamp( 1.0 - dotVH, 0.0, 1.0 );
    float x2 = x * x;
    float x5 = clamp( x * x2 * x2, 0.0, 0.9999 );
    return ( f - vec3( f90 ) * x5 ) / ( 1.0 - x5 );
}
#ifdef USE_DIFFUSE_ROUGHNESS
	const float EON_EPSILON = 1e-7;
	float FON_DirectionalAlbedo( const in float mu, const in float roughness, const in float A ) {
		float muComp = 1.0 - mu;
		float gOverPi = muComp * ( 0.0571085289 + muComp * ( 0.491881867 + muComp * ( - 0.332181442 + muComp * 0.0714429953 ) ) );
		return A * ( 1.0 + roughness * gOverPi );
	}
	vec3 BRDF_EON( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in vec3 diffuseColor, const in float roughness ) {
		vec3 rho = saturate( diffuseColor );
		if ( roughness <= EON_EPSILON ) return BRDF_Lambert( rho );
		float dotNL = saturate( dot( normal, lightDir ) );
		float dotNV = saturate( dot( normal, viewDir ) );
		float s = dot( lightDir, viewDir ) - dotNL * dotNV;
		float sOverT = ( s > 0.0 ) ? s / max( max( dotNL, dotNV ), EON_EPSILON ) : s;
		float A = 1.0 / ( 1.0 + ( 0.5 - 2.0 / ( 3.0 * PI ) ) * roughness );
		vec3 singleScatter = rho * RECIPROCAL_PI * A * ( 1.0 + roughness * sOverT );
		float averageAlbedo = A * ( 1.0 + ( 2.0 / 3.0 - 28.0 / ( 15.0 * PI ) ) * roughness );
		float albedoV = FON_DirectionalAlbedo( dotNV, roughness, A );
		float albedoL = FON_DirectionalAlbedo( dotNL, roughness, A );
		vec3 rhoMultiScatter = rho * rho * averageAlbedo / max( vec3( EON_EPSILON ), vec3( 1.0 ) - rho * ( 1.0 - averageAlbedo ) );
		vec3 multiScatter = rhoMultiScatter * RECIPROCAL_PI
			* max( EON_EPSILON, 1.0 - albedoV )
			* max( EON_EPSILON, 1.0 - albedoL )
			/ max( EON_EPSILON, 1.0 - averageAlbedo );
		return singleScatter + multiScatter;
	}
	vec3 EON_DirectionalAlbedo( const in vec3 diffuseColor, const in float roughness, const in float dotNV ) {
		vec3 rho = saturate( diffuseColor );
		if ( roughness <= EON_EPSILON ) return rho;
		float A = 1.0 / ( 1.0 + ( 0.5 - 2.0 / ( 3.0 * PI ) ) * roughness );
		float directionalAlbedo = FON_DirectionalAlbedo( dotNV, roughness, A );
		float averageAlbedo = A * ( 1.0 + ( 2.0 / 3.0 - 28.0 / ( 15.0 * PI ) ) * roughness );
		vec3 rhoMultiScatter = rho * rho * averageAlbedo / max( vec3( EON_EPSILON ), vec3( 1.0 ) - rho * ( 1.0 - averageAlbedo ) );
		return rho * directionalAlbedo + rhoMultiScatter * ( 1.0 - directionalAlbedo );
	}
#endif
float V_GGX_SmithCorrelated( const in float alpha, const in float dotNL, const in float dotNV ) {
	float a2 = pow2( alpha );
	float gv = dotNL * sqrt( a2 + ( 1.0 - a2 ) * pow2( dotNV ) );
	float gl = dotNV * sqrt( a2 + ( 1.0 - a2 ) * pow2( dotNL ) );
	return 0.5 / max( gv + gl, EPSILON );
}
float D_GGX( const in float alpha, const in float dotNH ) {
	float a2 = pow2( alpha );
	float denom = pow2( dotNH ) * ( a2 - 1.0 ) + 1.0;
	return RECIPROCAL_PI * a2 / pow2( denom );
}
#ifdef USE_ANISOTROPY
	float V_GGX_SmithCorrelated_Anisotropic( const in float alphaT, const in float alphaB, const in float dotTV, const in float dotBV, const in float dotTL, const in float dotBL, const in float dotNV, const in float dotNL ) {
		float gv = dotNL * length( vec3( alphaT * dotTV, alphaB * dotBV, dotNV ) );
		float gl = dotNV * length( vec3( alphaT * dotTL, alphaB * dotBL, dotNL ) );
		return 0.5 / max( gv + gl, EPSILON );
	}
	float D_GGX_Anisotropic( const in float alphaT, const in float alphaB, const in float dotNH, const in float dotTH, const in float dotBH ) {
		float a2 = alphaT * alphaB;
		highp vec3 v = vec3( alphaB * dotTH, alphaT * dotBH, a2 * dotNH );
		highp float v2 = dot( v, v );
		float w2 = a2 / v2;
		return RECIPROCAL_PI * a2 * pow2 ( w2 );
	}
#endif
#ifdef USE_CLEARCOAT
	vec3 BRDF_GGX_Clearcoat( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in PhysicalMaterial material) {
		vec3 f0 = material.clearcoatF0;
		float f90 = material.clearcoatF90;
		float roughness = max( material.clearcoatRoughness, 0.045 );
		float alpha = pow2( roughness );
		vec3 halfDir = normalize( lightDir + viewDir );
		float dotNL = saturate( dot( normal, lightDir ) );
		float dotNV = saturate( dot( normal, viewDir ) );
		float dotNH = saturate( dot( normal, halfDir ) );
		float dotVH = saturate( dot( viewDir, halfDir ) );
		vec3 F = F_Schlick( f0, f90, dotVH );
		float V = V_GGX_SmithCorrelated( alpha, dotNL, dotNV );
		float D = D_GGX( alpha, dotNH );
		return F * ( V * D );
	}
#endif
vec3 BRDF_GGX( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, const in PhysicalMaterial material ) {
	vec3 f0 = material.specularColorBlended;
	float f90 = material.specularF90;
	float roughness = max( material.roughness, 0.045 );
	float alpha = pow2( roughness );
	vec3 halfDir = normalize( lightDir + viewDir );
	float dotNL = saturate( dot( normal, lightDir ) );
	float dotNV = saturate( dot( normal, viewDir ) );
	float dotNH = saturate( dot( normal, halfDir ) );
	float dotVH = saturate( dot( viewDir, halfDir ) );
	vec3 F = F_Schlick( f0, f90, dotVH );
	#ifdef USE_IRIDESCENCE
		F = mix( F, material.iridescenceFresnel, material.iridescence );
	#endif
	#ifdef USE_ANISOTROPY
		float dotTL = dot( material.anisotropyT, lightDir );
		float dotTV = dot( material.anisotropyT, viewDir );
		float dotTH = dot( material.anisotropyT, halfDir );
		float dotBL = dot( material.anisotropyB, lightDir );
		float dotBV = dot( material.anisotropyB, viewDir );
		float dotBH = dot( material.anisotropyB, halfDir );
		float alphaT = max( material.alphaT, alpha );
		float V = V_GGX_SmithCorrelated_Anisotropic( alphaT, alpha, dotTV, dotBV, dotTL, dotBL, dotNV, dotNL );
		float D = D_GGX_Anisotropic( alphaT, alpha, dotNH, dotTH, dotBH );
	#else
		float V = V_GGX_SmithCorrelated( alpha, dotNL, dotNV );
		float D = D_GGX( alpha, dotNH );
	#endif
	return F * ( V * D );
}
vec2 LTC_Uv( const in vec3 N, const in vec3 V, const in float roughness ) {
	const float LUT_SIZE = 64.0;
	const float LUT_SCALE = ( LUT_SIZE - 1.0 ) / LUT_SIZE;
	const float LUT_BIAS = 0.5 / LUT_SIZE;
	float dotNV = saturate( dot( N, V ) );
	vec2 uv = vec2( roughness, sqrt( 1.0 - dotNV ) );
	uv = uv * LUT_SCALE + LUT_BIAS;
	return uv;
}
float LTC_ClippedSphereFormFactor( const in vec3 f ) {
	float l = length( f );
	return max( ( l * l + f.z ) / ( l + 1.0 ), 0.0 );
}
vec3 LTC_EdgeVectorFormFactor( const in vec3 v1, const in vec3 v2 ) {
	float x = dot( v1, v2 );
	float y = abs( x );
	float a = 0.8543985 + ( 0.4965155 + 0.0145206 * y ) * y;
	float b = 3.4175940 + ( 4.1616724 + y ) * y;
	float v = a / b;
	float theta_sintheta = ( x > 0.0 ) ? v : 0.5 * inversesqrt( max( 1.0 - x * x, 1e-7 ) ) - v;
	return cross( v1, v2 ) * theta_sintheta;
}
vec3 LTC_Evaluate( const in vec3 N, const in vec3 V, const in vec3 P, const in mat3 mInv, const in vec3 rectCoords[ 4 ] ) {
	vec3 v1 = rectCoords[ 1 ] - rectCoords[ 0 ];
	vec3 v2 = rectCoords[ 3 ] - rectCoords[ 0 ];
	vec3 lightNormal = cross( v1, v2 );
	if( dot( lightNormal, P - rectCoords[ 0 ] ) < 0.0 ) return vec3( 0.0 );
	vec3 T1, T2;
	T1 = normalize( V - N * dot( V, N ) );
	T2 = - cross( N, T1 );
	mat3 mat = mInv * transpose( mat3( T1, T2, N ) );
	vec3 coords[ 4 ];
	coords[ 0 ] = mat * ( rectCoords[ 0 ] - P );
	coords[ 1 ] = mat * ( rectCoords[ 1 ] - P );
	coords[ 2 ] = mat * ( rectCoords[ 2 ] - P );
	coords[ 3 ] = mat * ( rectCoords[ 3 ] - P );
	coords[ 0 ] = normalize( coords[ 0 ] );
	coords[ 1 ] = normalize( coords[ 1 ] );
	coords[ 2 ] = normalize( coords[ 2 ] );
	coords[ 3 ] = normalize( coords[ 3 ] );
	vec3 vectorFormFactor = vec3( 0.0 );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 0 ], coords[ 1 ] );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 1 ], coords[ 2 ] );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 2 ], coords[ 3 ] );
	vectorFormFactor += LTC_EdgeVectorFormFactor( coords[ 3 ], coords[ 0 ] );
	float result = LTC_ClippedSphereFormFactor( vectorFormFactor );
	return vec3( result );
}
#if defined( USE_SHEEN )
float D_Charlie( float roughness, float dotNH ) {
	float alpha = pow2( roughness );
	float invAlpha = 1.0 / alpha;
	float cos2h = dotNH * dotNH;
	float sin2h = max( 1.0 - cos2h, 0.0078125 );
	return ( 2.0 + invAlpha ) * pow( sin2h, invAlpha * 0.5 ) / ( 2.0 * PI );
}
float V_Neubelt( float dotNV, float dotNL ) {
	return saturate( 1.0 / ( 4.0 * ( dotNL + dotNV - dotNL * dotNV ) ) );
}
vec3 BRDF_Sheen( const in vec3 lightDir, const in vec3 viewDir, const in vec3 normal, vec3 sheenColor, const in float sheenRoughness ) {
	vec3 halfDir = normalize( lightDir + viewDir );
	float dotNL = saturate( dot( normal, lightDir ) );
	float dotNV = saturate( dot( normal, viewDir ) );
	float dotNH = saturate( dot( normal, halfDir ) );
	float D = D_Charlie( sheenRoughness, dotNH );
	float V = V_Neubelt( dotNV, dotNL );
	return sheenColor * ( D * V );
}
#endif
float IBLSheenBRDF( const in vec3 normal, const in vec3 viewDir, const in float roughness ) {
	float dotNV = saturate( dot( normal, viewDir ) );
	float r2 = roughness * roughness;
	float rInv = 1.0 / ( roughness + 0.1 );
	float a = -1.9362 + 1.0678 * roughness + 0.4573 * r2 - 0.8469 * rInv;
	float b = -0.6014 + 0.5538 * roughness - 0.4670 * r2 - 0.1255 * rInv;
	float DG = exp( a * dotNV + b );
	return saturate( DG );
}
vec3 EnvironmentBRDF( const in vec3 normal, const in vec3 viewDir, const in vec3 specularColor, const in float specularF90, const in float roughness ) {
	float dotNV = saturate( dot( normal, viewDir ) );
	vec2 fab = textureLod( dfgLUT, vec2( roughness, dotNV ), 0.0 ).rg;
	return specularColor * fab.x + specularF90 * fab.y;
}
#ifdef USE_IRIDESCENCE
void computeMultiscatteringIridescence( const in vec2 fab, const in vec3 specularColor, const in float specularF90, const in float iridescence, const in vec3 iridescenceF0, inout vec3 singleScatter, inout vec3 multiScatter ) {
#else
void computeMultiscattering( const in vec2 fab, const in vec3 specularColor, const in float specularF90, inout vec3 singleScatter, inout vec3 multiScatter ) {
#endif
	#ifdef USE_IRIDESCENCE
		vec3 Fr = mix( specularColor, iridescenceF0, iridescence );
	#else
		vec3 Fr = specularColor;
	#endif
	vec3 FssEss = Fr * fab.x + specularF90 * fab.y;
	float Ess = fab.x + fab.y;
	float Ems = 1.0 - Ess;
	vec3 Favg = Fr + ( 1.0 - Fr ) * 0.047619;	vec3 Fms = FssEss * Favg / ( 1.0 - Ems * Favg );
	singleScatter += FssEss;
	multiScatter += Fms * Ems;
}
#if NUM_RECT_AREA_LIGHTS > 0
	void RE_Direct_RectArea_Physical( const in RectAreaLight rectAreaLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight ) {
		vec3 normal = geometryNormal;
		vec3 viewDir = geometryViewDir;
		vec3 position = geometryPosition;
		vec3 lightPos = rectAreaLight.position;
		vec3 halfWidth = rectAreaLight.halfWidth;
		vec3 halfHeight = rectAreaLight.halfHeight;
		vec3 lightColor = rectAreaLight.color;
		float roughness = material.roughness;
		vec3 rectCoords[ 4 ];
		rectCoords[ 0 ] = lightPos + halfWidth - halfHeight;		rectCoords[ 1 ] = lightPos - halfWidth - halfHeight;
		rectCoords[ 2 ] = lightPos - halfWidth + halfHeight;
		rectCoords[ 3 ] = lightPos + halfWidth + halfHeight;
		vec2 uv = LTC_Uv( normal, viewDir, roughness );
		vec4 t1 = textureLod( ltc_1, uv, 0.0 );
		vec4 t2 = textureLod( ltc_2, uv, 0.0 );
		mat3 mInv = mat3(
			vec3( t1.x, 0, t1.y ),
			vec3(    0, 1,    0 ),
			vec3( t1.z, 0, t1.w )
		);
		vec3 fresnel = ( material.specularColorBlended * t2.x + ( material.specularF90 - material.specularColorBlended ) * t2.y );
		reflectedLight.directSpecular += lightColor * fresnel * LTC_Evaluate( normal, viewDir, position, mInv, rectCoords );
		reflectedLight.directDiffuse += lightColor * material.diffuseContribution * LTC_Evaluate( normal, viewDir, position, mat3( 1.0 ), rectCoords );
		#ifdef USE_CLEARCOAT
			vec3 Ncc = geometryClearcoatNormal;
			vec2 uvClearcoat = LTC_Uv( Ncc, viewDir, material.clearcoatRoughness );
			vec4 t1Clearcoat = textureLod( ltc_1, uvClearcoat, 0.0 );
			vec4 t2Clearcoat = textureLod( ltc_2, uvClearcoat, 0.0 );
			mat3 mInvClearcoat = mat3(
				vec3( t1Clearcoat.x, 0, t1Clearcoat.y ),
				vec3(             0, 1,             0 ),
				vec3( t1Clearcoat.z, 0, t1Clearcoat.w )
			);
			vec3 fresnelClearcoat = material.clearcoatF0 * t2Clearcoat.x + ( material.clearcoatF90 - material.clearcoatF0 ) * t2Clearcoat.y;
			clearcoatSpecularDirect += lightColor * fresnelClearcoat * LTC_Evaluate( Ncc, viewDir, position, mInvClearcoat, rectCoords );
		#endif
	}
#endif
void RE_Direct_Physical( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight ) {
	float dotNL = saturate( dot( geometryNormal, directLight.direction ) );
	vec3 irradiance = dotNL * directLight.color;
	#ifdef USE_CLEARCOAT
		float dotNLcc = saturate( dot( geometryClearcoatNormal, directLight.direction ) );
		vec3 ccIrradiance = dotNLcc * directLight.color;
		clearcoatSpecularDirect += ccIrradiance * BRDF_GGX_Clearcoat( directLight.direction, geometryViewDir, geometryClearcoatNormal, material );
	#endif
	#ifdef USE_SHEEN
 
 		sheenSpecularDirect += irradiance * BRDF_Sheen( directLight.direction, geometryViewDir, geometryNormal, material.sheenColor, material.sheenRoughness );
 
 		float sheenAlbedoV = IBLSheenBRDF( geometryNormal, geometryViewDir, material.sheenRoughness );
 		float sheenAlbedoL = IBLSheenBRDF( geometryNormal, directLight.direction, material.sheenRoughness );
 
 		float sheenEnergyComp = 1.0 - max3( material.sheenColor ) * max( sheenAlbedoV, sheenAlbedoL );
 
 		irradiance *= sheenEnergyComp;
 
 	#endif
	vec3 specularBRDF = BRDF_GGX( directLight.direction, geometryViewDir, geometryNormal, material );
	#ifdef USE_RETROREFLECTION
		vec3 retroViewDir = reflect( - geometryViewDir, geometryNormal );
		vec3 retroSpecularBRDF = BRDF_GGX( directLight.direction, retroViewDir, geometryNormal, material );
		specularBRDF = mix( specularBRDF, retroSpecularBRDF, saturate( material.retroreflectivity ) );
	#endif
	reflectedLight.directSpecular += irradiance * specularBRDF * material.multiScatteringCompensation;
	vec3 halfDir = normalize( directLight.direction + geometryViewDir );
	float dotVH = saturate( dot( geometryViewDir, halfDir ) );
	vec3 F = F_Schlick( material.specularColor, material.specularF90, dotVH );
	#ifdef USE_RETROREFLECTION
		vec3 retroHalfDir = normalize( directLight.direction + retroViewDir );
		float dotRetroVH = saturate( dot( retroViewDir, retroHalfDir ) );
		vec3 retroF = F_Schlick( material.specularColor, material.specularF90, dotRetroVH );
		F = mix( F, retroF, saturate( material.retroreflectivity ) );
	#endif
	#ifdef USE_DIFFUSE_ROUGHNESS
		vec3 diffuseBRDF = BRDF_EON( directLight.direction, geometryViewDir, geometryNormal, material.diffuseColor, material.diffuseRoughness ) * ( 1.0 - material.metalness );
	#else
		vec3 diffuseBRDF = BRDF_Lambert( material.diffuseContribution );
	#endif
	reflectedLight.directDiffuse += irradiance * diffuseBRDF * ( 1.0 - F );
}
void RE_IndirectDiffuse_Physical( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight ) {
	vec3 singleScattering = vec3( 0.0 );
	vec3 multiScattering = vec3( 0.0 );
	#ifdef USE_IRIDESCENCE
		computeMultiscatteringIridescence( material.dfg, material.specularColor, material.specularF90, material.iridescence, material.iridescenceF0Dielectric, singleScattering, multiScattering );
	#else
		computeMultiscattering( material.dfg, material.specularColor, material.specularF90, singleScattering, multiScattering );
	#endif
	#ifdef USE_DIFFUSE_ROUGHNESS
		float dotNV = saturate( dot( geometryNormal, geometryViewDir ) );
		vec3 diffuseAlbedo = EON_DirectionalAlbedo( material.diffuseColor, material.diffuseRoughness, dotNV ) * ( 1.0 - material.metalness );
		vec3 diffuse = irradiance * RECIPROCAL_PI * diffuseAlbedo * ( 1.0 - singleScattering - multiScattering );
	#else
		vec3 diffuse = irradiance * BRDF_Lambert( material.diffuseContribution ) * ( 1.0 - singleScattering - multiScattering );
	#endif
	#ifdef USE_SHEEN
		float sheenAlbedo = IBLSheenBRDF( geometryNormal, geometryViewDir, material.sheenRoughness );
		sheenSpecularIndirect += irradiance * material.sheenColor * sheenAlbedo * RECIPROCAL_PI;
		float sheenEnergyComp = 1.0 - max3( material.sheenColor ) * sheenAlbedo;
		diffuse *= sheenEnergyComp;
	#endif
	reflectedLight.indirectDiffuse += diffuse;
}
void RE_IndirectSpecular_Physical( const in vec3 radiance, const in vec3 clearcoatRadiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in PhysicalMaterial material, inout ReflectedLight reflectedLight) {
	#ifdef USE_CLEARCOAT
		clearcoatSpecularIndirect += clearcoatRadiance * EnvironmentBRDF( geometryClearcoatNormal, geometryViewDir, material.clearcoatF0, material.clearcoatF90, material.clearcoatRoughness );
	#endif
	vec3 singleScatteringDielectric = vec3( 0.0 );
	vec3 multiScatteringDielectric = vec3( 0.0 );
	vec3 singleScatteringMetallic = vec3( 0.0 );
	vec3 multiScatteringMetallic = vec3( 0.0 );
	#ifdef USE_IRIDESCENCE
		computeMultiscatteringIridescence( material.dfg, material.specularColor, material.specularF90, material.iridescence, material.iridescenceF0Dielectric, singleScatteringDielectric, multiScatteringDielectric );
		computeMultiscatteringIridescence( material.dfg, material.diffuseColor, material.specularF90, material.iridescence, material.iridescenceF0Metallic, singleScatteringMetallic, multiScatteringMetallic );
	#else
		computeMultiscattering( material.dfg, material.specularColor, material.specularF90, singleScatteringDielectric, multiScatteringDielectric );
		computeMultiscattering( material.dfg, material.diffuseColor, material.specularF90, singleScatteringMetallic, multiScatteringMetallic );
	#endif
	vec3 singleScattering = mix( singleScatteringDielectric, singleScatteringMetallic, material.metalness );
	vec3 multiScattering = mix( multiScatteringDielectric, multiScatteringMetallic, material.metalness );
	vec3 indirectSpecular = radiance * ( singleScattering + multiScattering );
	#ifdef USE_SHEEN
		float sheenAlbedo = IBLSheenBRDF( geometryNormal, geometryViewDir, material.sheenRoughness );
		float sheenEnergyComp = 1.0 - max3( material.sheenColor ) * sheenAlbedo;
		indirectSpecular *= sheenEnergyComp;
	#endif
	reflectedLight.indirectSpecular += indirectSpecular;
}
#define RE_Direct				RE_Direct_Physical
#define RE_Direct_RectArea		RE_Direct_RectArea_Physical
#define RE_IndirectDiffuse		RE_IndirectDiffuse_Physical
#define RE_IndirectSpecular		RE_IndirectSpecular_Physical
float computeSpecularOcclusion( const in float dotNV, const in float ambientOcclusion, const in float roughness ) {
	return saturate( pow( dotNV + ambientOcclusion, exp2( - 16.0 * roughness - 1.0 ) ) - 1.0 + ambientOcclusion );
}
vec3 computeMultiBounceOcclusion( const in float visibility, const in vec3 albedo ) {
	vec3 a = 2.0404 * albedo - 0.3324;
	vec3 b = - 4.7951 * albedo + 0.6417;
	vec3 c = 2.7552 * albedo + 0.6903;
	return max( vec3( visibility ), ( ( visibility * a + b ) * visibility + c ) * visibility );
}`,Cx=`
vec3 geometryPosition = - vViewPosition;
vec3 geometryNormal = normal;
vec3 geometryViewDir = ( isOrthographic ) ? vec3( 0, 0, 1 ) : normalize( vViewPosition );
vec3 geometryClearcoatNormal = vec3( 0.0 );
#ifdef USE_CLEARCOAT
	geometryClearcoatNormal = clearcoatNormal;
#endif
#ifdef USE_IRIDESCENCE
	float dotNVi = saturate( dot( normal, geometryViewDir ) );
	if ( material.iridescenceThickness == 0.0 ) {
		material.iridescence = 0.0;
	} else {
		material.iridescence = saturate( material.iridescence );
	}
	if ( material.iridescence > 0.0 ) {
		vec3 iridescenceFresnelDielectric = evalIridescence( 1.0, material.iridescenceIOR, dotNVi, material.iridescenceThickness, material.specularColor );
		vec3 iridescenceFresnelMetallic = evalIridescence( 1.0, material.iridescenceIOR, dotNVi, material.iridescenceThickness, material.diffuseColor );
		material.iridescenceFresnel = mix( iridescenceFresnelDielectric, iridescenceFresnelMetallic, material.metalness );
		material.iridescenceF0Dielectric = Schlick_to_F0( iridescenceFresnelDielectric, 1.0, dotNVi );
		material.iridescenceF0Metallic = Schlick_to_F0( iridescenceFresnelMetallic, 1.0, dotNVi );
	}
#endif
#ifdef STANDARD
	float dotNVms = saturate( dot( geometryNormal, geometryViewDir ) );
	material.dfg = textureLod( dfgLUT, vec2( material.roughness, dotNVms ), 0.0 ).rg;
	#if ( NUM_SUN_LIGHTS > 0 || NUM_DIR_LIGHTS > 0 || NUM_POINT_LIGHTS > 0 || NUM_SPOT_LIGHTS > 0 )
		float EssMs = material.dfg.x + material.dfg.y;
		material.multiScatteringCompensation = 1.0 + material.specularColorBlended * ( 1.0 / EssMs - 1.0 );
	#endif
#endif
IncidentLight directLight;
#if ( NUM_POINT_LIGHTS > 0 ) && defined( RE_Direct )
	PointLight pointLight;
	#if defined( USE_SHADOWMAP ) && NUM_POINT_LIGHT_SHADOWS > 0
	PointLightShadow pointLightShadow;
	#endif
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_POINT_LIGHTS; i ++ ) {
		pointLight = pointLights[ i ];
		getPointLightInfo( pointLight, geometryPosition, directLight );
		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_POINT_LIGHT_SHADOWS ) && ( defined( SHADOWMAP_TYPE_PCF ) || defined( SHADOWMAP_TYPE_BASIC ) )
		pointLightShadow = pointLightShadows[ i ];
		directLight.color *= ( directLight.visible && receiveShadow ) ? getPointShadow( pointShadowMap[ i ], pointLightShadow.shadowMapSize, pointLightShadow.shadowIntensity, pointLightShadow.shadowBias, pointLightShadow.shadowRadius, vPointShadowCoord[ i ], pointLightShadow.shadowCameraNear, pointLightShadow.shadowCameraFar ) : 1.0;
		#endif
		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if ( NUM_SPOT_LIGHTS > 0 ) && defined( RE_Direct )
	SpotLight spotLight;
	vec4 spotColor;
	vec3 spotLightCoord;
	bool inSpotLightMap;
	#if defined( USE_SHADOWMAP ) && NUM_SPOT_LIGHT_SHADOWS > 0
	SpotLightShadow spotLightShadow;
	#endif
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SPOT_LIGHTS; i ++ ) {
		spotLight = spotLights[ i ];
		getSpotLightInfo( spotLight, geometryPosition, directLight );
		#if ( UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS_WITH_MAPS )
		#define SPOT_LIGHT_MAP_INDEX UNROLLED_LOOP_INDEX
		#elif ( UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS )
		#define SPOT_LIGHT_MAP_INDEX NUM_SPOT_LIGHT_MAPS
		#else
		#define SPOT_LIGHT_MAP_INDEX ( UNROLLED_LOOP_INDEX - NUM_SPOT_LIGHT_SHADOWS + NUM_SPOT_LIGHT_SHADOWS_WITH_MAPS )
		#endif
		#if ( SPOT_LIGHT_MAP_INDEX < NUM_SPOT_LIGHT_MAPS )
			spotLightCoord = vSpotLightCoord[ i ].xyz / vSpotLightCoord[ i ].w;
			inSpotLightMap = all( lessThan( abs( spotLightCoord * 2. - 1. ), vec3( 1.0 ) ) );
			spotColor = texture2D( spotLightMap[ SPOT_LIGHT_MAP_INDEX ], spotLightCoord.xy );
			directLight.color = inSpotLightMap ? directLight.color * spotColor.rgb : directLight.color;
		#endif
		#undef SPOT_LIGHT_MAP_INDEX
		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS )
		spotLightShadow = spotLightShadows[ i ];
		directLight.color *= ( directLight.visible && receiveShadow ) ? getShadow( spotShadowMap[ i ], spotLightShadow.shadowMapSize, spotLightShadow.shadowIntensity, spotLightShadow.shadowBias, spotLightShadow.shadowRadius, vSpotLightCoord[ i ] ) : 1.0;
		#endif
		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if ( NUM_SUN_LIGHTS > 0 ) && defined( RE_Direct )
	SunLight sunLight;
	#if defined( USE_SHADOWMAP ) && NUM_SUN_LIGHT_SHADOWS > 0
	SunLightShadow sunLightShadow;
	#endif
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SUN_LIGHTS; i ++ ) {
		sunLight = sunLights[ i ];
		getSunLightInfo( sunLight, directLight );
		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_SUN_LIGHT_SHADOWS )
		sunLightShadow = sunLightShadows[ i ];
		directLight.color *= ( directLight.visible && receiveShadow ) ? getSunShadow( sunShadowMap[ i ], sunLightShadow, UNROLLED_LOOP_INDEX ) : 1.0;
		#endif
		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if ( NUM_DIR_LIGHTS > 0 ) && defined( RE_Direct )
	DirectionalLight directionalLight;
	#if defined( USE_SHADOWMAP ) && NUM_DIR_LIGHT_SHADOWS > 0
	DirectionalLightShadow directionalLightShadow;
	#endif
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_DIR_LIGHTS; i ++ ) {
		directionalLight = directionalLights[ i ];
		getDirectionalLightInfo( directionalLight, directLight );
		#if defined( USE_SHADOWMAP ) && ( UNROLLED_LOOP_INDEX < NUM_DIR_LIGHT_SHADOWS )
		directionalLightShadow = directionalLightShadows[ i ];
		directLight.color *= ( directLight.visible && receiveShadow ) ? getShadow( directionalShadowMap[ i ], directionalLightShadow.shadowMapSize, directionalLightShadow.shadowIntensity, directionalLightShadow.shadowBias, directionalLightShadow.shadowRadius, vDirectionalShadowCoord[ i ] ) : 1.0;
		#endif
		RE_Direct( directLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if ( NUM_RECT_AREA_LIGHTS > 0 ) && defined( RE_Direct_RectArea )
	RectAreaLight rectAreaLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_RECT_AREA_LIGHTS; i ++ ) {
		rectAreaLight = rectAreaLights[ i ];
		RE_Direct_RectArea( rectAreaLight, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
	}
	#pragma unroll_loop_end
#endif
#if defined( RE_IndirectDiffuse )
	vec3 irradiance = getAmbientLightIrradiance( ambientLightColor );
	#if ( NUM_HEMI_LIGHTS > 0 )
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_HEMI_LIGHTS; i ++ ) {
			irradiance += getHemisphereLightIrradiance( hemisphereLights[ i ], geometryNormal );
		}
		#pragma unroll_loop_end
	#endif
	#if NUM_LIGHT_PROBE_GRIDS > 0
		vec3 probeWorldPos = ( ( vec4( geometryPosition, 1.0 ) - viewMatrix[ 3 ] ) * viewMatrix ).xyz;
		vec3 probeWorldNormal = transformNormalByInverseViewMatrix( geometryNormal, viewMatrix );
		int probeGrid = - 1;
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_LIGHT_PROBE_GRIDS; i ++ ) {
			if ( isInsideLightProbeGrid( probeWorldPos, probeWorldNormal, probesMin[ i ], probesMax[ i ], probesResolution[ i ] ) ) probeGrid = UNROLLED_LOOP_INDEX;
		}
		#pragma unroll_loop_end
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_LIGHT_PROBE_GRIDS; i ++ ) {
			if ( probeGrid == UNROLLED_LOOP_INDEX ) irradiance += getLightProbeGridIrradiance( probesSH[ i ], probesMin[ i ], probesMax[ i ], probesResolution[ i ], probeWorldPos, probeWorldNormal ) * probesIntensity[ i ];
		}
		#pragma unroll_loop_end
	#endif
#endif
#if defined( RE_IndirectSpecular )
	#ifdef USE_ANISOTROPY
		vec3 radianceNormal = getAnisotropyBentNormal( geometryViewDir, geometryNormal, material.roughness, material.anisotropyB, material.anisotropy );
	#else
		vec3 radianceNormal = geometryNormal;
	#endif
	vec3 radiance = getIndirectLightRadiance( reflect( - geometryViewDir, radianceNormal ), radianceNormal, material.roughness );
	#ifdef USE_RETROREFLECTION
		radiance = mix( radiance, getIndirectLightRadiance( geometryViewDir, radianceNormal, material.roughness ), saturate( material.retroreflectivity ) );
	#endif
	vec3 clearcoatRadiance = vec3( 0.0 );
	#ifdef USE_CLEARCOAT
		clearcoatRadiance += getIndirectLightRadiance( reflect( - geometryViewDir, geometryClearcoatNormal ), geometryClearcoatNormal, material.clearcoatRoughness );
	#endif
#endif`,Ix=`#if defined( RE_IndirectDiffuse )
	#ifdef USE_LIGHTMAP
		vec4 lightMapTexel = texture2D( lightMap, vLightMapUv );
		vec3 lightMapIrradiance = lightMapTexel.rgb * lightMapIntensity;
		irradiance += lightMapIrradiance;
	#endif
	#if defined( USE_ENVMAP ) && defined( ENVMAP_TYPE_PMREM )
		#if defined( STANDARD ) || defined( LAMBERT ) || defined( PHONG )
			irradiance += getIBLIrradiance( geometryNormal );
		#endif
	#endif
#endif
#if defined( USE_ENVMAP ) && defined( RE_IndirectSpecular )
	#ifdef USE_ANISOTROPY
		vec3 iblRadiance = getIBLAnisotropyRadiance( geometryViewDir, geometryNormal, material.roughness, material.anisotropyB, material.anisotropy );
	#else
		vec3 iblRadiance = getIBLRadiance( geometryViewDir, geometryNormal, material.roughness );
	#endif
	#ifdef USE_RETROREFLECTION
		#ifdef USE_ANISOTROPY
			vec3 retroIBLRadiance = getIBLAnisotropyRetroRadiance( geometryViewDir, geometryNormal, material.roughness, material.anisotropyB, material.anisotropy );
		#else
			vec3 retroIBLRadiance = getIBLRetroRadiance( geometryViewDir, geometryNormal, material.roughness );
		#endif
		iblRadiance = mix( iblRadiance, retroIBLRadiance, saturate( material.retroreflectivity ) );
	#endif
	radiance += iblRadiance;
	#ifdef USE_CLEARCOAT
		clearcoatRadiance += getIBLRadiance( geometryViewDir, geometryClearcoatNormal, material.clearcoatRoughness );
	#endif
#endif`,kx=`#if defined( RE_IndirectDiffuse )
	RE_IndirectDiffuse( irradiance, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
#endif
#if defined( RE_IndirectSpecular )
	RE_IndirectSpecular( radiance, clearcoatRadiance, geometryPosition, geometryNormal, geometryViewDir, geometryClearcoatNormal, material, reflectedLight );
#endif`,Px=`#if NUM_LIGHT_PROBE_GRIDS > 0
uniform highp sampler3D probesSH[ NUM_LIGHT_PROBE_GRIDS ];
uniform vec3 probesMin[ NUM_LIGHT_PROBE_GRIDS ];
uniform vec3 probesMax[ NUM_LIGHT_PROBE_GRIDS ];
uniform vec3 probesResolution[ NUM_LIGHT_PROBE_GRIDS ];
uniform float probesIntensity[ NUM_LIGHT_PROBE_GRIDS ];
bool isInsideLightProbeGrid( vec3 worldPos, vec3 worldNormal, vec3 probesMin, vec3 probesMax, vec3 probesResolution ) {
	vec3 spacing = ( probesMax - probesMin ) / probesResolution;
	vec3 samplePos = worldPos + worldNormal * spacing * 0.5 * step( 1.5, probesResolution );
	vec3 margin = spacing * 0.01;
	return all( greaterThanEqual( samplePos, probesMin - margin ) ) && all( lessThanEqual( samplePos, probesMax + margin ) );
}
vec3 getLightProbeGridIrradiance( highp sampler3D probesSH, vec3 probesMin, vec3 probesMax, vec3 probesResolution, vec3 worldPos, vec3 worldNormal ) {
	vec3 res = probesResolution;
	vec3 gridRange = probesMax - probesMin;
	vec3 probeSpacing = gridRange / res;
	vec3 samplePos = worldPos + worldNormal * probeSpacing * 0.5;
	vec3 uvw = clamp( ( samplePos - probesMin ) / gridRange, 0.5 / res, 1.0 - 0.5 / res );
	float nz          = res.z;
	float paddedSlices = nz + 2.0;
	float atlasDepth  = 7.0 * paddedSlices;
	float uvZBase     = uvw.z * nz + 1.0;
	vec4 s0 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase                       ) / atlasDepth ), 0.0 );
	vec4 s1 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase +       paddedSlices   ) / atlasDepth ), 0.0 );
	vec4 s2 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase + 2.0 * paddedSlices   ) / atlasDepth ), 0.0 );
	vec4 s3 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase + 3.0 * paddedSlices   ) / atlasDepth ), 0.0 );
	vec4 s4 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase + 4.0 * paddedSlices   ) / atlasDepth ), 0.0 );
	vec4 s5 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase + 5.0 * paddedSlices   ) / atlasDepth ), 0.0 );
	vec4 s6 = textureLod( probesSH, vec3( uvw.xy, ( uvZBase + 6.0 * paddedSlices   ) / atlasDepth ), 0.0 );
	vec3 c0 = s0.xyz;
	vec3 c1 = vec3( s0.w, s1.xy );
	vec3 c2 = vec3( s1.zw, s2.x );
	vec3 c3 = s2.yzw;
	vec3 c4 = s3.xyz;
	vec3 c5 = vec3( s3.w, s4.xy );
	vec3 c6 = vec3( s4.zw, s5.x );
	vec3 c7 = s5.yzw;
	vec3 c8 = s6.xyz;
	float x = worldNormal.x, y = worldNormal.y, z = worldNormal.z;
	vec3 result = c0 * 0.886227;
	result += c1 * 2.0 * 0.511664 * y;
	result += c2 * 2.0 * 0.511664 * z;
	result += c3 * 2.0 * 0.511664 * x;
	result += c4 * 2.0 * 0.429043 * x * y;
	result += c5 * 2.0 * 0.429043 * y * z;
	result += c6 * ( 0.743125 * z * z - 0.247708 );
	result += c7 * 2.0 * 0.429043 * x * z;
	result += c8 * 0.429043 * ( x * x - y * y );
	return max( result, vec3( 0.0 ) );
}
#endif`,Lx=`#if defined( USE_LOGARITHMIC_DEPTH_BUFFER )
	gl_FragDepth = vIsPerspective == 0.0 ? gl_FragCoord.z : log2( vFragDepth ) * logDepthBufFC * 0.5;
#endif`,Dx=`#if defined( USE_LOGARITHMIC_DEPTH_BUFFER )
	uniform float logDepthBufFC;
	varying float vFragDepth;
	varying float vIsPerspective;
#endif`,Fx=`#ifdef USE_LOGARITHMIC_DEPTH_BUFFER
	varying float vFragDepth;
	varying float vIsPerspective;
#endif`,Nx=`#ifdef USE_LOGARITHMIC_DEPTH_BUFFER
	vFragDepth = 1.0 + gl_Position.w;
	vIsPerspective = float( isPerspectiveMatrix( projectionMatrix ) );
#endif`,Ux=`#ifdef USE_MAP
	vec4 sampledDiffuseColor = texture2D( map, vMapUv );
	#ifdef DECODE_VIDEO_TEXTURE
		sampledDiffuseColor = sRGBTransferEOTF( sampledDiffuseColor );
	#endif
	diffuseColor *= sampledDiffuseColor;
#endif`,Ox=`#ifdef USE_MAP
	uniform sampler2D map;
#endif`,Bx=`#if defined( USE_MAP ) || defined( USE_ALPHAMAP )
	#if defined( USE_POINTS_UV )
		vec2 uv = vUv;
	#else
		vec2 uv = ( uvTransform * vec3( gl_PointCoord.x, 1.0 - gl_PointCoord.y, 1 ) ).xy;
	#endif
#endif
#ifdef USE_MAP
	diffuseColor *= texture2D( map, uv );
#endif
#ifdef USE_ALPHAMAP
	diffuseColor.a *= texture2D( alphaMap, uv ).g;
#endif`,zx=`#if defined( USE_POINTS_UV )
	varying vec2 vUv;
#else
	#if defined( USE_MAP ) || defined( USE_ALPHAMAP )
		uniform mat3 uvTransform;
	#endif
#endif
#ifdef USE_MAP
	uniform sampler2D map;
#endif
#ifdef USE_ALPHAMAP
	uniform sampler2D alphaMap;
#endif`,Hx=`float metalnessFactor = metalness;
#ifdef USE_METALNESSMAP
	vec4 texelMetalness = texture2D( metalnessMap, vMetalnessMapUv );
	metalnessFactor *= texelMetalness.b;
#endif`,Gx=`#ifdef USE_METALNESSMAP
	uniform sampler2D metalnessMap;
#endif`,Vx=`#ifdef USE_INSTANCING_MORPH
	float morphTargetInfluences[ MORPHTARGETS_COUNT ];
	float morphTargetBaseInfluence = texelFetch( morphTexture, ivec2( 0, gl_InstanceID ), 0 ).r;
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		morphTargetInfluences[i] =  texelFetch( morphTexture, ivec2( i + 1, gl_InstanceID ), 0 ).r;
	}
#endif`,jx=`#if defined( USE_MORPHCOLORS )
	#if defined( USE_COLOR_ALPHA )
		vColor *= morphTargetBaseInfluence;
	#elif defined( USE_COLOR )
		vColor.rgb *= morphTargetBaseInfluence;
	#endif
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		#if defined( USE_COLOR_ALPHA )
			if ( morphTargetInfluences[ i ] != 0.0 ) vColor += getMorph( gl_VertexID, i, 2 ) * morphTargetInfluences[ i ];
		#elif defined( USE_COLOR )
			if ( morphTargetInfluences[ i ] != 0.0 ) vColor.rgb += getMorph( gl_VertexID, i, 2 ).rgb * morphTargetInfluences[ i ];
		#endif
	}
#endif`,Wx=`#ifdef USE_MORPHNORMALS
	objectNormal *= morphTargetBaseInfluence;
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		if ( morphTargetInfluences[ i ] != 0.0 ) objectNormal += getMorph( gl_VertexID, i, 1 ).xyz * morphTargetInfluences[ i ];
	}
#endif`,qx=`#ifdef USE_MORPHTARGETS
	#ifndef USE_INSTANCING_MORPH
		uniform float morphTargetBaseInfluence;
		uniform float morphTargetInfluences[ MORPHTARGETS_COUNT ];
	#endif
	uniform sampler2DArray morphTargetsTexture;
	uniform ivec2 morphTargetsTextureSize;
	vec4 getMorph( const in int vertexIndex, const in int morphTargetIndex, const in int offset ) {
		int texelIndex = vertexIndex * MORPHTARGETS_TEXTURE_STRIDE + offset;
		int y = texelIndex / morphTargetsTextureSize.x;
		int x = texelIndex - y * morphTargetsTextureSize.x;
		ivec3 morphUV = ivec3( x, y, morphTargetIndex );
		return texelFetch( morphTargetsTexture, morphUV, 0 );
	}
#endif`,Xx=`#ifdef USE_MORPHTARGETS
	transformed *= morphTargetBaseInfluence;
	for ( int i = 0; i < MORPHTARGETS_COUNT; i ++ ) {
		if ( morphTargetInfluences[ i ] != 0.0 ) transformed += getMorph( gl_VertexID, i, 0 ).xyz * morphTargetInfluences[ i ];
	}
#endif`,Kx=`float faceDirection = gl_FrontFacing ? 1.0 : - 1.0;
#ifdef FLAT_SHADED
	vec3 fdx = dFdx( vViewPosition );
	vec3 fdy = dFdy( vViewPosition );
	vec3 normal = normalize( cross( fdx, fdy ) );
#else
	vec3 normal = normalize( vNormal );
	#ifdef DOUBLE_SIDED
		normal *= faceDirection;
	#endif
#endif
#if defined( USE_NORMALMAP_TANGENTSPACE ) || defined( USE_CLEARCOAT_NORMALMAP ) || defined( USE_ANISOTROPY )
	#ifdef USE_TANGENT
		mat3 tbn = mat3( normalize( vTangent ), normalize( vBitangent ), normal );
	#else
		mat3 tbn = getTangentFrame( - vViewPosition, normal,
		#if defined( USE_NORMALMAP )
			vNormalMapUv
		#elif defined( USE_CLEARCOAT_NORMALMAP )
			vClearcoatNormalMapUv
		#else
			vUv
		#endif
		);
	#endif
	#ifdef DOUBLE_SIDED
		tbn[0] *= faceDirection;
		tbn[1] *= faceDirection;
	#endif
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	#ifdef USE_TANGENT
		mat3 tbn2 = mat3( normalize( vTangent ), normalize( vBitangent ), normal );
	#else
		mat3 tbn2 = getTangentFrame( - vViewPosition, normal, vClearcoatNormalMapUv );
	#endif
	#ifdef DOUBLE_SIDED
		tbn2[0] *= faceDirection;
		tbn2[1] *= faceDirection;
	#endif
#endif
vec3 nonPerturbedNormal = normal;`,Jx=`#ifdef USE_NORMALMAP_OBJECTSPACE
	normal = texture2D( normalMap, vNormalMapUv ).xyz * 2.0 - 1.0;
	#ifdef FLIP_SIDED
		normal = - normal;
	#endif
	#ifdef DOUBLE_SIDED
		normal = normal * faceDirection;
	#endif
	normal = normalize( normalMatrix * normal );
#elif defined( USE_NORMALMAP_TANGENTSPACE )
	vec3 mapN = texture2D( normalMap, vNormalMapUv ).xyz * 2.0 - 1.0;
	#if defined( USE_PACKED_NORMALMAP )
		mapN = vec3( mapN.xy, sqrt( saturate( 1.0 - dot( mapN.xy, mapN.xy ) ) ) );
	#endif
	mapN.xy *= normalScale;
	normal = normalize( tbn * mapN );
#elif defined( USE_BUMPMAP )
	normal = perturbNormalArb( - vViewPosition, normal, dHdxy_fwd(), faceDirection );
#endif`,Yx=`#ifndef FLAT_SHADED
	varying vec3 vNormal;
	#ifdef USE_TANGENT
		varying vec3 vTangent;
		varying vec3 vBitangent;
	#endif
#endif`,Zx=`#ifndef FLAT_SHADED
	varying vec3 vNormal;
	#ifdef USE_TANGENT
		varying vec3 vTangent;
		varying vec3 vBitangent;
	#endif
#endif`,Qx=`#ifndef FLAT_SHADED
	vNormal = normalize( transformedNormal );
	#ifdef USE_TANGENT
		vTangent = normalize( transformedTangent );
		vBitangent = normalize( cross( vNormal, vTangent ) * tangent.w );
		#ifdef FLIP_SIDED
			vBitangent = - vBitangent;
		#endif
	#endif
#endif`,$x=`#ifdef USE_NORMALMAP
	uniform sampler2D normalMap;
	uniform vec2 normalScale;
#endif
#ifdef USE_NORMALMAP_OBJECTSPACE
	uniform mat3 normalMatrix;
#endif
#if ! defined ( USE_TANGENT ) && ( defined ( USE_NORMALMAP_TANGENTSPACE ) || defined ( USE_CLEARCOAT_NORMALMAP ) || defined( USE_ANISOTROPY ) )
	mat3 getTangentFrame( vec3 eye_pos, vec3 surf_norm, vec2 uv ) {
		vec3 q0 = dFdx( eye_pos.xyz );
		vec3 q1 = dFdy( eye_pos.xyz );
		vec2 st0 = dFdx( uv.st );
		vec2 st1 = dFdy( uv.st );
		vec3 N = surf_norm;
		vec3 q1perp = cross( q1, N );
		vec3 q0perp = cross( N, q0 );
		vec3 T = q1perp * st0.x + q0perp * st1.x;
		vec3 B = q1perp * st0.y + q0perp * st1.y;
		float det = max( dot( T, T ), dot( B, B ) );
		float scale = ( det == 0.0 ) ? 0.0 : inversesqrt( det );
		return mat3( T * scale, B * scale, N );
	}
#endif`,ev=`#ifdef USE_CLEARCOAT
	vec3 clearcoatNormal = nonPerturbedNormal;
#endif`,tv=`#ifdef USE_CLEARCOAT_NORMALMAP
	vec3 clearcoatMapN = texture2D( clearcoatNormalMap, vClearcoatNormalMapUv ).xyz * 2.0 - 1.0;
	clearcoatMapN.xy *= clearcoatNormalScale;
	clearcoatNormal = normalize( tbn2 * clearcoatMapN );
#endif`,nv=`#ifdef USE_CLEARCOATMAP
	uniform sampler2D clearcoatMap;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	uniform sampler2D clearcoatNormalMap;
	uniform vec2 clearcoatNormalScale;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	uniform sampler2D clearcoatRoughnessMap;
#endif`,iv=`#ifdef USE_IRIDESCENCEMAP
	uniform sampler2D iridescenceMap;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	uniform sampler2D iridescenceThicknessMap;
#endif`,av=`#ifdef OPAQUE
diffuseColor.a = 1.0;
#endif
#ifdef USE_TRANSMISSION
diffuseColor.a *= material.transmissionAlpha;
#endif
gl_FragColor = vec4( outgoingLight, diffuseColor.a );`,rv=`vec3 packNormalToRGB( const in vec3 normal ) {
	return normalize( normal ) * 0.5 + 0.5;
}
vec3 unpackRGBToNormal( const in vec3 rgb ) {
	return 2.0 * rgb.xyz - 1.0;
}
const float PackUpscale = 256. / 255.;const float UnpackDownscale = 255. / 256.;const float ShiftRight8 = 1. / 256.;
const float Inv255 = 1. / 255.;
const vec4 PackFactors = vec4( 1.0, 256.0, 256.0 * 256.0, 256.0 * 256.0 * 256.0 );
const vec2 UnpackFactors2 = vec2( UnpackDownscale, 1.0 / PackFactors.g );
const vec3 UnpackFactors3 = vec3( UnpackDownscale / PackFactors.rg, 1.0 / PackFactors.b );
const vec4 UnpackFactors4 = vec4( UnpackDownscale / PackFactors.rgb, 1.0 / PackFactors.a );
vec4 packDepthToRGBA( const in float v ) {
	if( v <= 0.0 )
		return vec4( 0., 0., 0., 0. );
	if( v >= 1.0 )
		return vec4( 1., 1., 1., 1. );
	float vuf;
	float af = modf( v * PackFactors.a, vuf );
	float bf = modf( vuf * ShiftRight8, vuf );
	float gf = modf( vuf * ShiftRight8, vuf );
	return vec4( vuf * Inv255, gf * PackUpscale, bf * PackUpscale, af );
}
vec3 packDepthToRGB( const in float v ) {
	if( v <= 0.0 )
		return vec3( 0., 0., 0. );
	if( v >= 1.0 )
		return vec3( 1., 1., 1. );
	float vuf;
	float bf = modf( v * PackFactors.b, vuf );
	float gf = modf( vuf * ShiftRight8, vuf );
	return vec3( vuf * Inv255, gf * PackUpscale, bf );
}
vec2 packDepthToRG( const in float v ) {
	if( v <= 0.0 )
		return vec2( 0., 0. );
	if( v >= 1.0 )
		return vec2( 1., 1. );
	float vuf;
	float gf = modf( v * 256., vuf );
	return vec2( vuf * Inv255, gf );
}
float unpackRGBAToDepth( const in vec4 v ) {
	return dot( v, UnpackFactors4 );
}
float unpackRGBToDepth( const in vec3 v ) {
	return dot( v, UnpackFactors3 );
}
float unpackRGToDepth( const in vec2 v ) {
	return v.r * UnpackFactors2.r + v.g * UnpackFactors2.g;
}
vec4 pack2HalfToRGBA( const in vec2 v ) {
	vec4 r = vec4( v.x, fract( v.x * 255.0 ), v.y, fract( v.y * 255.0 ) );
	return vec4( r.x - r.y / 255.0, r.y, r.z - r.w / 255.0, r.w );
}
vec2 unpackRGBATo2Half( const in vec4 v ) {
	return vec2( v.x + ( v.y / 255.0 ), v.z + ( v.w / 255.0 ) );
}
float viewZToOrthographicDepth( const in float viewZ, const in float near, const in float far ) {
	return ( viewZ + near ) / ( near - far );
}
float orthographicDepthToViewZ( const in float depth, const in float near, const in float far ) {
	#ifdef USE_REVERSED_DEPTH_BUFFER
	
		return depth * ( far - near ) - far;
	#else
		return depth * ( near - far ) - near;
	#endif
}
float viewZToPerspectiveDepth( const in float viewZ, const in float near, const in float far ) {
	return ( ( near + viewZ ) * far ) / ( ( far - near ) * viewZ );
}
float perspectiveDepthToViewZ( const in float depth, const in float near, const in float far ) {
	
	#ifdef USE_REVERSED_DEPTH_BUFFER
		return ( near * far ) / ( ( near - far ) * depth - near );
	#else
		return ( near * far ) / ( ( far - near ) * depth - far );
	#endif
}`,sv=`#ifdef PREMULTIPLIED_ALPHA
	gl_FragColor.rgb *= gl_FragColor.a;
#endif`,ov=`vec4 mvPosition = vec4( transformed, 1.0 );
#ifdef USE_BATCHING
	mvPosition = batchingMatrix * mvPosition;
#endif
#ifdef USE_INSTANCING
	mvPosition = instanceMatrix * mvPosition;
#endif
mvPosition = modelViewMatrix * mvPosition;
gl_Position = projectionMatrix * mvPosition;`,cv=`#ifdef DITHERING
	gl_FragColor.rgb = dithering( gl_FragColor.rgb );
#endif`,lv=`#ifdef DITHERING
	vec3 dithering( vec3 color ) {
		float grid_position = rand( gl_FragCoord.xy );
		vec3 dither_shift_RGB = vec3( 0.25 / 255.0, -0.25 / 255.0, 0.25 / 255.0 );
		dither_shift_RGB = mix( 2.0 * dither_shift_RGB, -2.0 * dither_shift_RGB, grid_position );
		return color + dither_shift_RGB;
	}
#endif`,dv=`float roughnessFactor = roughness;
#ifdef USE_ROUGHNESSMAP
	vec4 texelRoughness = texture2D( roughnessMap, vRoughnessMapUv );
	roughnessFactor *= texelRoughness.g;
#endif`,hv=`#ifdef USE_ROUGHNESSMAP
	uniform sampler2D roughnessMap;
#endif`,fv=`#if NUM_SPOT_LIGHT_COORDS > 0
	varying vec4 vSpotLightCoord[ NUM_SPOT_LIGHT_COORDS ];
#endif
#if NUM_SPOT_LIGHT_MAPS > 0
	uniform sampler2D spotLightMap[ NUM_SPOT_LIGHT_MAPS ];
#endif
#ifdef USE_SHADOWMAP
	#if NUM_SUN_LIGHT_SHADOWS > 0
		#define SUN_LIGHT_CASCADES 2
		#if defined( SHADOWMAP_TYPE_PCF )
			uniform sampler2DShadow sunShadowMap[ NUM_SUN_LIGHT_SHADOWS ];
		#else
			uniform sampler2D sunShadowMap[ NUM_SUN_LIGHT_SHADOWS ];
		#endif
		uniform mat4 sunShadowMatrix[ NUM_SUN_LIGHT_SHADOWS * SUN_LIGHT_CASCADES ];
		uniform vec4 sunShadowCascade[ NUM_SUN_LIGHT_SHADOWS * SUN_LIGHT_CASCADES ];
		varying vec4 vSunShadowWorldPosition;
		varying vec3 vSunShadowWorldNormal;
		struct SunLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform SunLightShadow sunLightShadows[ NUM_SUN_LIGHT_SHADOWS ];
	#endif
	#if NUM_DIR_LIGHT_SHADOWS > 0
		#if defined( SHADOWMAP_TYPE_PCF )
			uniform sampler2DShadow directionalShadowMap[ NUM_DIR_LIGHT_SHADOWS ];
		#else
			uniform sampler2D directionalShadowMap[ NUM_DIR_LIGHT_SHADOWS ];
		#endif
		varying vec4 vDirectionalShadowCoord[ NUM_DIR_LIGHT_SHADOWS ];
		struct DirectionalLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform DirectionalLightShadow directionalLightShadows[ NUM_DIR_LIGHT_SHADOWS ];
	#endif
	#if NUM_SPOT_LIGHT_SHADOWS > 0
		#if defined( SHADOWMAP_TYPE_PCF )
			uniform sampler2DShadow spotShadowMap[ NUM_SPOT_LIGHT_SHADOWS ];
		#else
			uniform sampler2D spotShadowMap[ NUM_SPOT_LIGHT_SHADOWS ];
		#endif
		struct SpotLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform SpotLightShadow spotLightShadows[ NUM_SPOT_LIGHT_SHADOWS ];
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
		#if defined( SHADOWMAP_TYPE_PCF )
			uniform samplerCubeShadow pointShadowMap[ NUM_POINT_LIGHT_SHADOWS ];
		#elif defined( SHADOWMAP_TYPE_BASIC )
			uniform samplerCube pointShadowMap[ NUM_POINT_LIGHT_SHADOWS ];
		#endif
		varying vec4 vPointShadowCoord[ NUM_POINT_LIGHT_SHADOWS ];
		struct PointLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
			float shadowCameraNear;
			float shadowCameraFar;
		};
		uniform PointLightShadow pointLightShadows[ NUM_POINT_LIGHT_SHADOWS ];
	#endif
	#if defined( SHADOWMAP_TYPE_PCF )
		float interleavedGradientNoise( vec2 position ) {
			return fract( 52.9829189 * fract( dot( position, vec2( 0.06711056, 0.00583715 ) ) ) );
		}
		vec2 vogelDiskSample( int sampleIndex, int samplesCount, float phi ) {
			const float goldenAngle = 2.399963229728653;
			float r = sqrt( ( float( sampleIndex ) + 0.5 ) / float( samplesCount ) );
			float theta = float( sampleIndex ) * goldenAngle + phi;
			return vec2( cos( theta ), sin( theta ) ) * r;
		}
	#endif
	#if defined( SHADOWMAP_TYPE_PCF )
		float getShadow( sampler2DShadow shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord ) {
			float shadow = 1.0;
			shadowCoord.xyz /= shadowCoord.w;
			#ifdef USE_REVERSED_DEPTH_BUFFER
				shadowCoord.z -= shadowBias;
			#else
				shadowCoord.z += shadowBias;
			#endif
			bool inFrustum = shadowCoord.x >= 0.0 && shadowCoord.x <= 1.0 && shadowCoord.y >= 0.0 && shadowCoord.y <= 1.0;
			bool frustumTest = inFrustum && shadowCoord.z <= 1.0;
			if ( frustumTest ) {
				vec2 texelSize = vec2( 1.0 ) / shadowMapSize;
				vec2 radius = shadowRadius * texelSize;
				float phi = interleavedGradientNoise( gl_FragCoord.xy ) * PI2;
				shadow = (
					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 0, 5, phi ) * radius, shadowCoord.z ) ) +
					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 1, 5, phi ) * radius, shadowCoord.z ) ) +
					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 2, 5, phi ) * radius, shadowCoord.z ) ) +
					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 3, 5, phi ) * radius, shadowCoord.z ) ) +
					texture( shadowMap, vec3( shadowCoord.xy + vogelDiskSample( 4, 5, phi ) * radius, shadowCoord.z ) )
				) * 0.2;
			}
			return mix( 1.0, shadow, shadowIntensity );
		}
	#elif defined( SHADOWMAP_TYPE_VSM )
		float getShadow( sampler2D shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord ) {
			float shadow = 1.0;
			shadowCoord.xyz /= shadowCoord.w;
			#ifdef USE_REVERSED_DEPTH_BUFFER
				shadowCoord.z -= shadowBias;
			#else
				shadowCoord.z += shadowBias;
			#endif
			bool inFrustum = shadowCoord.x >= 0.0 && shadowCoord.x <= 1.0 && shadowCoord.y >= 0.0 && shadowCoord.y <= 1.0;
			bool frustumTest = inFrustum && shadowCoord.z <= 1.0;
			if ( frustumTest ) {
				vec2 distribution = textureLod( shadowMap, shadowCoord.xy, 0.0 ).rg;
				float mean = distribution.x;
				float variance = distribution.y * distribution.y;
				#ifdef USE_REVERSED_DEPTH_BUFFER
					float hard_shadow = step( mean, shadowCoord.z );
				#else
					float hard_shadow = step( shadowCoord.z, mean );
				#endif
				
				if ( hard_shadow == 1.0 ) {
					shadow = 1.0;
				} else {
					variance = max( variance, 0.0000001 );
					float d = shadowCoord.z - mean;
					float p_max = variance / ( variance + d * d );
					p_max = clamp( ( p_max - 0.3 ) / 0.65, 0.0, 1.0 );
					shadow = max( hard_shadow, p_max );
				}
			}
			return mix( 1.0, shadow, shadowIntensity );
		}
	#else
		float getShadow( sampler2D shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord ) {
			float shadow = 1.0;
			shadowCoord.xyz /= shadowCoord.w;
			#ifdef USE_REVERSED_DEPTH_BUFFER
				shadowCoord.z -= shadowBias;
			#else
				shadowCoord.z += shadowBias;
			#endif
			bool inFrustum = shadowCoord.x >= 0.0 && shadowCoord.x <= 1.0 && shadowCoord.y >= 0.0 && shadowCoord.y <= 1.0;
			bool frustumTest = inFrustum && shadowCoord.z <= 1.0;
			if ( frustumTest ) {
				float depth = textureLod( shadowMap, shadowCoord.xy, 0.0 ).r;
				#ifdef USE_REVERSED_DEPTH_BUFFER
					shadow = step( depth, shadowCoord.z );
				#else
					shadow = step( shadowCoord.z, depth );
				#endif
			}
			return mix( 1.0, shadow, shadowIntensity );
		}
	#endif
	#if NUM_SUN_LIGHT_SHADOWS > 0
		float getSunShadow(
			#if defined( SHADOWMAP_TYPE_PCF )
				sampler2DShadow shadowMap,
			#else
				sampler2D shadowMap,
			#endif
			SunLightShadow sunLightShadow,
			int shadowIndex
		) {
			vec4 shadowWorldPosition = vec4( vSunShadowWorldPosition.xyz + vSunShadowWorldNormal * sunLightShadow.shadowNormalBias, 1.0 );
			float viewDepth = vSunShadowWorldPosition.w;
			int cascadeOffset = shadowIndex * SUN_LIGHT_CASCADES;
			float shadow = 1.0;
			for ( int i = SUN_LIGHT_CASCADES - 1; i >= 0; i -- ) {
				vec4 cascade = sunShadowCascade[ cascadeOffset + i ];
				if ( viewDepth >= cascade.x && viewDepth < cascade.y ) {
					float cascadeShadow = getShadow(
						shadowMap,
						sunLightShadow.shadowMapSize,
						sunLightShadow.shadowIntensity,
						sunLightShadow.shadowBias,
						sunLightShadow.shadowRadius,
						sunShadowMatrix[ cascadeOffset + i ] * shadowWorldPosition
					);
					shadow = mix( cascadeShadow, shadow, smoothstep( cascade.z, cascade.y, viewDepth ) );
				}
			}
			return shadow;
		}
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
	#if defined( SHADOWMAP_TYPE_PCF )
	float getPointShadow( samplerCubeShadow shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord, float shadowCameraNear, float shadowCameraFar ) {
		float shadow = 1.0;
		vec3 lightToPosition = shadowCoord.xyz;
		vec3 bd3D = normalize( lightToPosition );
		vec3 absVec = abs( lightToPosition );
		float viewSpaceZ = max( max( absVec.x, absVec.y ), absVec.z );
		if ( viewSpaceZ - shadowCameraFar <= 0.0 && viewSpaceZ - shadowCameraNear >= 0.0 ) {
			float lightDistance = length( lightToPosition );
			float depthRange = shadowCameraFar - shadowCameraNear;
			#ifdef USE_REVERSED_DEPTH_BUFFER
				float depthA = - shadowCameraNear / depthRange - shadowBias;
				float depthB = shadowCameraNear * shadowCameraFar / ( depthRange * lightDistance );
			#else
				float depthA = shadowCameraFar / depthRange + shadowBias;
				float depthB = - shadowCameraNear * shadowCameraFar / ( depthRange * lightDistance );
			#endif
			float texelSize = shadowRadius / shadowMapSize.x;
			vec3 absDir = abs( bd3D );
			vec3 tangent = absDir.x > absDir.z ? vec3( 0.0, 1.0, 0.0 ) : vec3( 1.0, 0.0, 0.0 );
			tangent = normalize( cross( bd3D, tangent ) );
			vec3 bitangent = cross( bd3D, tangent );
			float phi = interleavedGradientNoise( gl_FragCoord.xy ) * PI2;
			shadow = 0.0;
			for ( int i = 0; i < 5; i ++ ) {
				vec2 offset = vogelDiskSample( i, 5, phi );
				vec3 direction = bd3D + ( tangent * offset.x + bitangent * offset.y ) * texelSize;
				vec3 absDirection = abs( direction );
				float dp = depthA + depthB / max( max( absDirection.x, absDirection.y ), absDirection.z );
				shadow += texture( shadowMap, vec4( direction, dp ) );
			}
			shadow *= 0.2;
		}
		return mix( 1.0, shadow, shadowIntensity );
	}
	#elif defined( SHADOWMAP_TYPE_BASIC )
	float getPointShadow( samplerCube shadowMap, vec2 shadowMapSize, float shadowIntensity, float shadowBias, float shadowRadius, vec4 shadowCoord, float shadowCameraNear, float shadowCameraFar ) {
		float shadow = 1.0;
		vec3 lightToPosition = shadowCoord.xyz;
		vec3 absVec = abs( lightToPosition );
		float viewSpaceZ = max( max( absVec.x, absVec.y ), absVec.z );
		if ( viewSpaceZ - shadowCameraFar <= 0.0 && viewSpaceZ - shadowCameraNear >= 0.0 ) {
			float dp = ( shadowCameraFar * ( viewSpaceZ - shadowCameraNear ) ) / ( viewSpaceZ * ( shadowCameraFar - shadowCameraNear ) );
			dp += shadowBias;
			vec3 bd3D = normalize( lightToPosition );
			float depth = textureLod( shadowMap, bd3D, 0.0 ).r;
			#ifdef USE_REVERSED_DEPTH_BUFFER
				depth = 1.0 - depth;
			#endif
			shadow = step( dp, depth );
		}
		return mix( 1.0, shadow, shadowIntensity );
	}
	#endif
	#endif
#endif`,uv=`#if NUM_SPOT_LIGHT_COORDS > 0
	uniform mat4 spotLightMatrix[ NUM_SPOT_LIGHT_COORDS ];
	varying vec4 vSpotLightCoord[ NUM_SPOT_LIGHT_COORDS ];
#endif
#ifdef USE_SHADOWMAP
	#if NUM_SUN_LIGHT_SHADOWS > 0
		varying vec4 vSunShadowWorldPosition;
		varying vec3 vSunShadowWorldNormal;
	#endif
	#if NUM_DIR_LIGHT_SHADOWS > 0
		uniform mat4 directionalShadowMatrix[ NUM_DIR_LIGHT_SHADOWS ];
		varying vec4 vDirectionalShadowCoord[ NUM_DIR_LIGHT_SHADOWS ];
		struct DirectionalLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform DirectionalLightShadow directionalLightShadows[ NUM_DIR_LIGHT_SHADOWS ];
	#endif
	#if NUM_SPOT_LIGHT_SHADOWS > 0
		struct SpotLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
		};
		uniform SpotLightShadow spotLightShadows[ NUM_SPOT_LIGHT_SHADOWS ];
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
		uniform mat4 pointShadowMatrix[ NUM_POINT_LIGHT_SHADOWS ];
		varying vec4 vPointShadowCoord[ NUM_POINT_LIGHT_SHADOWS ];
		struct PointLightShadow {
			float shadowIntensity;
			float shadowBias;
			float shadowNormalBias;
			float shadowRadius;
			vec2 shadowMapSize;
			float shadowCameraNear;
			float shadowCameraFar;
		};
		uniform PointLightShadow pointLightShadows[ NUM_POINT_LIGHT_SHADOWS ];
	#endif
#endif`,pv=`#if ( defined( USE_SHADOWMAP ) && ( NUM_DIR_LIGHT_SHADOWS > 0 || NUM_SUN_LIGHT_SHADOWS > 0 || NUM_POINT_LIGHT_SHADOWS > 0 ) ) || ( NUM_SPOT_LIGHT_COORDS > 0 )
	#ifdef HAS_NORMAL
		vec3 shadowWorldNormal = transformNormalByInverseViewMatrix( transformedNormal, viewMatrix );
	#else
		vec3 shadowWorldNormal = vec3( 0.0 );
	#endif
	vec4 shadowWorldPosition;
#endif
#if defined( USE_SHADOWMAP )
	#if NUM_SUN_LIGHT_SHADOWS > 0
		vSunShadowWorldPosition = vec4( worldPosition.xyz, - mvPosition.z );
		vSunShadowWorldNormal = shadowWorldNormal;
	#endif
	#if NUM_DIR_LIGHT_SHADOWS > 0
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_DIR_LIGHT_SHADOWS; i ++ ) {
			shadowWorldPosition = worldPosition + vec4( shadowWorldNormal * directionalLightShadows[ i ].shadowNormalBias, 0 );
			vDirectionalShadowCoord[ i ] = directionalShadowMatrix[ i ] * shadowWorldPosition;
		}
		#pragma unroll_loop_end
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0
		#pragma unroll_loop_start
		for ( int i = 0; i < NUM_POINT_LIGHT_SHADOWS; i ++ ) {
			shadowWorldPosition = worldPosition + vec4( shadowWorldNormal * pointLightShadows[ i ].shadowNormalBias, 0 );
			vPointShadowCoord[ i ] = pointShadowMatrix[ i ] * shadowWorldPosition;
		}
		#pragma unroll_loop_end
	#endif
#endif
#if NUM_SPOT_LIGHT_COORDS > 0
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SPOT_LIGHT_COORDS; i ++ ) {
		shadowWorldPosition = worldPosition;
		#if ( defined( USE_SHADOWMAP ) && UNROLLED_LOOP_INDEX < NUM_SPOT_LIGHT_SHADOWS )
			shadowWorldPosition.xyz += shadowWorldNormal * spotLightShadows[ i ].shadowNormalBias;
		#endif
		vSpotLightCoord[ i ] = spotLightMatrix[ i ] * shadowWorldPosition;
	}
	#pragma unroll_loop_end
#endif`,mv=`float getShadowMask() {
	float shadow = 1.0;
	#ifdef USE_SHADOWMAP
	#if NUM_SUN_LIGHT_SHADOWS > 0
	SunLightShadow sunLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SUN_LIGHT_SHADOWS; i ++ ) {
		sunLight = sunLightShadows[ i ];
		shadow *= receiveShadow ? getSunShadow( sunShadowMap[ i ], sunLight, UNROLLED_LOOP_INDEX ) : 1.0;
	}
	#pragma unroll_loop_end
	#endif
	#if NUM_DIR_LIGHT_SHADOWS > 0
	DirectionalLightShadow directionalLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_DIR_LIGHT_SHADOWS; i ++ ) {
		directionalLight = directionalLightShadows[ i ];
		shadow *= receiveShadow ? getShadow( directionalShadowMap[ i ], directionalLight.shadowMapSize, directionalLight.shadowIntensity, directionalLight.shadowBias, directionalLight.shadowRadius, vDirectionalShadowCoord[ i ] ) : 1.0;
	}
	#pragma unroll_loop_end
	#endif
	#if NUM_SPOT_LIGHT_SHADOWS > 0
	SpotLightShadow spotLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_SPOT_LIGHT_SHADOWS; i ++ ) {
		spotLight = spotLightShadows[ i ];
		shadow *= receiveShadow ? getShadow( spotShadowMap[ i ], spotLight.shadowMapSize, spotLight.shadowIntensity, spotLight.shadowBias, spotLight.shadowRadius, vSpotLightCoord[ i ] ) : 1.0;
	}
	#pragma unroll_loop_end
	#endif
	#if NUM_POINT_LIGHT_SHADOWS > 0 && ( defined( SHADOWMAP_TYPE_PCF ) || defined( SHADOWMAP_TYPE_BASIC ) )
	PointLightShadow pointLight;
	#pragma unroll_loop_start
	for ( int i = 0; i < NUM_POINT_LIGHT_SHADOWS; i ++ ) {
		pointLight = pointLightShadows[ i ];
		shadow *= receiveShadow ? getPointShadow( pointShadowMap[ i ], pointLight.shadowMapSize, pointLight.shadowIntensity, pointLight.shadowBias, pointLight.shadowRadius, vPointShadowCoord[ i ], pointLight.shadowCameraNear, pointLight.shadowCameraFar ) : 1.0;
	}
	#pragma unroll_loop_end
	#endif
	#endif
	return shadow;
}`,bv=`#ifdef USE_SKINNING
	mat4 boneMatX = getBoneMatrix( skinIndex.x );
	mat4 boneMatY = getBoneMatrix( skinIndex.y );
	mat4 boneMatZ = getBoneMatrix( skinIndex.z );
	mat4 boneMatW = getBoneMatrix( skinIndex.w );
#endif`,gv=`#ifdef USE_SKINNING
	uniform mat4 bindMatrix;
	uniform mat4 bindMatrixInverse;
	uniform highp sampler2D boneTexture;
	mat4 getBoneMatrix( const in float i ) {
		int size = textureSize( boneTexture, 0 ).x;
		int j = int( i ) * 4;
		int x = j % size;
		int y = j / size;
		vec4 v1 = texelFetch( boneTexture, ivec2( x, y ), 0 );
		vec4 v2 = texelFetch( boneTexture, ivec2( x + 1, y ), 0 );
		vec4 v3 = texelFetch( boneTexture, ivec2( x + 2, y ), 0 );
		vec4 v4 = texelFetch( boneTexture, ivec2( x + 3, y ), 0 );
		return mat4( v1, v2, v3, v4 );
	}
#endif`,xv=`#ifdef USE_SKINNING
	vec4 skinVertex = bindMatrix * vec4( transformed, 1.0 );
	vec4 skinned = vec4( 0.0 );
	skinned += boneMatX * skinVertex * skinWeight.x;
	skinned += boneMatY * skinVertex * skinWeight.y;
	skinned += boneMatZ * skinVertex * skinWeight.z;
	skinned += boneMatW * skinVertex * skinWeight.w;
	transformed = ( bindMatrixInverse * skinned ).xyz;
#endif`,vv=`#ifdef USE_SKINNING
	mat4 skinMatrix = mat4( 0.0 );
	skinMatrix += skinWeight.x * boneMatX;
	skinMatrix += skinWeight.y * boneMatY;
	skinMatrix += skinWeight.z * boneMatZ;
	skinMatrix += skinWeight.w * boneMatW;
	skinMatrix = bindMatrixInverse * skinMatrix * bindMatrix;
	objectNormal = vec4( skinMatrix * vec4( objectNormal, 0.0 ) ).xyz;
	#ifdef USE_TANGENT
		objectTangent = vec4( skinMatrix * vec4( objectTangent, 0.0 ) ).xyz;
	#endif
#endif`,yv=`float specularStrength;
#ifdef USE_SPECULARMAP
	vec4 texelSpecular = texture2D( specularMap, vSpecularMapUv );
	specularStrength = texelSpecular.r;
#else
	specularStrength = 1.0;
#endif`,_v=`#ifdef USE_SPECULARMAP
	uniform sampler2D specularMap;
#endif`,Mv=`#if defined( TONE_MAPPING )
	gl_FragColor.rgb = toneMapping( gl_FragColor.rgb );
#endif`,wv=`#ifndef saturate
#define saturate( a ) clamp( a, 0.0, 1.0 )
#endif
uniform float toneMappingExposure;
vec3 LinearToneMapping( vec3 color ) {
	return saturate( toneMappingExposure * color );
}
vec3 ReinhardToneMapping( vec3 color ) {
	color *= toneMappingExposure;
	return saturate( color / ( vec3( 1.0 ) + color ) );
}
vec3 CineonToneMapping( vec3 color ) {
	color *= toneMappingExposure;
	color = max( vec3( 0.0 ), color - 0.004 );
	return pow( ( color * ( 6.2 * color + 0.5 ) ) / ( color * ( 6.2 * color + 1.7 ) + 0.06 ), vec3( 2.2 ) );
}
vec3 RRTAndODTFit( vec3 v ) {
	vec3 a = v * ( v + 0.0245786 ) - 0.000090537;
	vec3 b = v * ( 0.983729 * v + 0.4329510 ) + 0.238081;
	return a / b;
}
vec3 ACESFilmicToneMapping( vec3 color ) {
	const mat3 ACESInputMat = mat3(
		vec3( 0.59719, 0.07600, 0.02840 ),		vec3( 0.35458, 0.90834, 0.13383 ),
		vec3( 0.04823, 0.01566, 0.83777 )
	);
	const mat3 ACESOutputMat = mat3(
		vec3(  1.60475, -0.10208, -0.00327 ),		vec3( -0.53108,  1.10813, -0.07276 ),
		vec3( -0.07367, -0.00605,  1.07602 )
	);
	color *= toneMappingExposure / 0.6;
	color = ACESInputMat * color;
	color = RRTAndODTFit( color );
	color = ACESOutputMat * color;
	return saturate( color );
}
const mat3 LINEAR_REC2020_TO_LINEAR_SRGB = mat3(
	vec3( 1.6605, - 0.1246, - 0.0182 ),
	vec3( - 0.5876, 1.1329, - 0.1006 ),
	vec3( - 0.0728, - 0.0083, 1.1187 )
);
const mat3 LINEAR_SRGB_TO_LINEAR_REC2020 = mat3(
	vec3( 0.6274, 0.0691, 0.0164 ),
	vec3( 0.3293, 0.9195, 0.0880 ),
	vec3( 0.0433, 0.0113, 0.8956 )
);
vec3 agxDefaultContrastApprox( vec3 x ) {
	vec3 x2 = x * x;
	vec3 x4 = x2 * x2;
	return + 15.5 * x4 * x2
		- 40.14 * x4 * x
		+ 31.96 * x4
		- 6.868 * x2 * x
		+ 0.4298 * x2
		+ 0.1191 * x
		- 0.00232;
}
vec3 AgXToneMapping( vec3 color ) {
	const mat3 AgXInsetMatrix = mat3(
		vec3( 0.856627153315983, 0.137318972929847, 0.11189821299995 ),
		vec3( 0.0951212405381588, 0.761241990602591, 0.0767994186031903 ),
		vec3( 0.0482516061458583, 0.101439036467562, 0.811302368396859 )
	);
	const mat3 AgXOutsetMatrix = mat3(
		vec3( 1.1271005818144368, - 0.1413297634984383, - 0.14132976349843826 ),
		vec3( - 0.11060664309660323, 1.157823702216272, - 0.11060664309660294 ),
		vec3( - 0.016493938717834573, - 0.016493938717834257, 1.2519364065950405 )
	);
	const float AgxMinEv = - 12.47393;	const float AgxMaxEv = 4.026069;
	color *= toneMappingExposure;
	color = LINEAR_SRGB_TO_LINEAR_REC2020 * color;
	color = AgXInsetMatrix * color;
	color = max( color, 1e-10 );	color = log2( color );
	color = ( color - AgxMinEv ) / ( AgxMaxEv - AgxMinEv );
	color = clamp( color, 0.0, 1.0 );
	color = agxDefaultContrastApprox( color );
	color = AgXOutsetMatrix * color;
	color = pow( max( vec3( 0.0 ), color ), vec3( 2.2 ) );
	color = LINEAR_REC2020_TO_LINEAR_SRGB * color;
	color = clamp( color, 0.0, 1.0 );
	return color;
}
vec3 NeutralToneMapping( vec3 color ) {
	const float StartCompression = 0.8 - 0.04;
	const float Desaturation = 0.15;
	color *= toneMappingExposure;
	float x = min( color.r, min( color.g, color.b ) );
	float offset = x < 0.08 ? x - 6.25 * x * x : 0.04;
	color -= offset;
	float peak = max( color.r, max( color.g, color.b ) );
	if ( peak < StartCompression ) return color;
	float d = 1. - StartCompression;
	float newPeak = 1. - d * d / ( peak + d - StartCompression );
	color *= newPeak / peak;
	float g = 1. - 1. / ( Desaturation * ( peak - newPeak ) + 1. );
	return mix( color, vec3( newPeak ), g );
}
vec3 CustomToneMapping( vec3 color ) { return color; }`,Sv=`#ifdef USE_TRANSMISSION
	material.transmission = transmission;
	material.transmissionAlpha = 1.0;
	material.thickness = thickness;
	material.attenuationDistance = attenuationDistance;
	material.attenuationColor = attenuationColor;
	#ifdef USE_TRANSMISSIONMAP
		material.transmission *= texture2D( transmissionMap, vTransmissionMapUv ).r;
	#endif
	#ifdef USE_THICKNESSMAP
		material.thickness *= texture2D( thicknessMap, vThicknessMapUv ).g;
	#endif
	vec3 pos = vWorldPosition;
	vec3 v = normalize( cameraPosition - pos );
	vec3 n = transformNormalByInverseViewMatrix( normal, viewMatrix );
	vec4 transmitted = getIBLVolumeRefraction(
		n, v, material.roughness, material.diffuseContribution, material.specularColorBlended, material.specularF90,
		pos, modelMatrix, viewMatrix, projectionMatrix, material.dispersion, material.ior, material.thickness,
		material.attenuationColor, material.attenuationDistance );
	material.transmissionAlpha = mix( material.transmissionAlpha, transmitted.a, material.transmission );
	totalDiffuse = mix( totalDiffuse, transmitted.rgb, material.transmission );
#endif`,Av=`#ifdef USE_TRANSMISSION
	uniform float transmission;
	uniform float thickness;
	uniform float attenuationDistance;
	uniform vec3 attenuationColor;
	#ifdef USE_TRANSMISSIONMAP
		uniform sampler2D transmissionMap;
	#endif
	#ifdef USE_THICKNESSMAP
		uniform sampler2D thicknessMap;
	#endif
	uniform vec2 transmissionSamplerSize;
	uniform sampler2D transmissionSamplerMap;
	uniform mat4 modelMatrix;
	uniform mat4 projectionMatrix;
	varying vec3 vWorldPosition;
	float w0( float a ) {
		return ( 1.0 / 6.0 ) * ( a * ( a * ( - a + 3.0 ) - 3.0 ) + 1.0 );
	}
	float w1( float a ) {
		return ( 1.0 / 6.0 ) * ( a *  a * ( 3.0 * a - 6.0 ) + 4.0 );
	}
	float w2( float a ){
		return ( 1.0 / 6.0 ) * ( a * ( a * ( - 3.0 * a + 3.0 ) + 3.0 ) + 1.0 );
	}
	float w3( float a ) {
		return ( 1.0 / 6.0 ) * ( a * a * a );
	}
	float g0( float a ) {
		return w0( a ) + w1( a );
	}
	float g1( float a ) {
		return w2( a ) + w3( a );
	}
	float h0( float a ) {
		return - 1.0 + w1( a ) / ( w0( a ) + w1( a ) );
	}
	float h1( float a ) {
		return 1.0 + w3( a ) / ( w2( a ) + w3( a ) );
	}
	vec4 bicubic( sampler2D tex, vec2 uv, vec4 texelSize, float lod ) {
		uv = uv * texelSize.zw + 0.5;
		vec2 iuv = floor( uv );
		vec2 fuv = fract( uv );
		float g0x = g0( fuv.x );
		float g1x = g1( fuv.x );
		float h0x = h0( fuv.x );
		float h1x = h1( fuv.x );
		float h0y = h0( fuv.y );
		float h1y = h1( fuv.y );
		vec2 p0 = ( vec2( iuv.x + h0x, iuv.y + h0y ) - 0.5 ) * texelSize.xy;
		vec2 p1 = ( vec2( iuv.x + h1x, iuv.y + h0y ) - 0.5 ) * texelSize.xy;
		vec2 p2 = ( vec2( iuv.x + h0x, iuv.y + h1y ) - 0.5 ) * texelSize.xy;
		vec2 p3 = ( vec2( iuv.x + h1x, iuv.y + h1y ) - 0.5 ) * texelSize.xy;
		return g0( fuv.y ) * ( g0x * textureLod( tex, p0, lod ) + g1x * textureLod( tex, p1, lod ) ) +
			g1( fuv.y ) * ( g0x * textureLod( tex, p2, lod ) + g1x * textureLod( tex, p3, lod ) );
	}
	vec4 textureBicubic( sampler2D sampler, vec2 uv, float lod ) {
		vec2 fLodSize = vec2( textureSize( sampler, int( lod ) ) );
		vec2 cLodSize = vec2( textureSize( sampler, int( lod + 1.0 ) ) );
		vec2 fLodSizeInv = 1.0 / fLodSize;
		vec2 cLodSizeInv = 1.0 / cLodSize;
		vec4 fSample = bicubic( sampler, uv, vec4( fLodSizeInv, fLodSize ), floor( lod ) );
		vec4 cSample = bicubic( sampler, uv, vec4( cLodSizeInv, cLodSize ), ceil( lod ) );
		return mix( fSample, cSample, fract( lod ) );
	}
	vec3 getVolumeTransmissionRay( const in vec3 n, const in vec3 v, const in float thickness, const in float ior, const in mat4 modelMatrix ) {
		vec3 refractionVector = refract( - v, normalize( n ), 1.0 / ior );
		vec3 modelScale;
		modelScale.x = length( vec3( modelMatrix[ 0 ].xyz ) );
		modelScale.y = length( vec3( modelMatrix[ 1 ].xyz ) );
		modelScale.z = length( vec3( modelMatrix[ 2 ].xyz ) );
		return normalize( refractionVector ) * thickness * modelScale;
	}
	float applyIorToRoughness( const in float roughness, const in float ior ) {
		return roughness * clamp( ior * 2.0 - 2.0, 0.0, 1.0 );
	}
	vec4 getTransmissionSample( const in vec2 fragCoord, const in float roughness, const in float ior ) {
		float lod = log2( transmissionSamplerSize.x ) * applyIorToRoughness( roughness, ior );
		return textureBicubic( transmissionSamplerMap, fragCoord.xy, lod );
	}
	vec3 volumeAttenuation( const in float transmissionDistance, const in vec3 attenuationColor, const in float attenuationDistance ) {
		if ( isinf( attenuationDistance ) ) {
			return vec3( 1.0 );
		} else {
			vec3 attenuationCoefficient = -log( attenuationColor ) / attenuationDistance;
			vec3 transmittance = exp( - attenuationCoefficient * transmissionDistance );			return transmittance;
		}
	}
	vec4 getIBLVolumeRefraction( const in vec3 n, const in vec3 v, const in float roughness, const in vec3 diffuseColor,
		const in vec3 specularColor, const in float specularF90, const in vec3 position, const in mat4 modelMatrix,
		const in mat4 viewMatrix, const in mat4 projMatrix, const in float dispersion, const in float ior, const in float thickness,
		const in vec3 attenuationColor, const in float attenuationDistance ) {
		vec4 transmittedLight;
		vec3 transmittance;
		#ifdef USE_DISPERSION
			float halfSpread = ( ior - 1.0 ) * 0.025 * dispersion;
			vec3 iors = vec3( ior - halfSpread, ior, ior + halfSpread );
			for ( int i = 0; i < 3; i ++ ) {
				vec3 transmissionRay = getVolumeTransmissionRay( n, v, thickness, iors[ i ], modelMatrix );
				vec3 refractedRayExit = position + transmissionRay;
				vec4 ndcPos = projMatrix * viewMatrix * vec4( refractedRayExit, 1.0 );
				vec2 refractionCoords = ndcPos.xy / ndcPos.w;
				refractionCoords += 1.0;
				refractionCoords /= 2.0;
				vec4 transmissionSample = getTransmissionSample( refractionCoords, roughness, iors[ i ] );
				transmittedLight[ i ] = transmissionSample[ i ];
				transmittedLight.a += transmissionSample.a;
				transmittance[ i ] = diffuseColor[ i ] * volumeAttenuation( length( transmissionRay ), attenuationColor, attenuationDistance )[ i ];
			}
			transmittedLight.a /= 3.0;
		#else
			vec3 transmissionRay = getVolumeTransmissionRay( n, v, thickness, ior, modelMatrix );
			vec3 refractedRayExit = position + transmissionRay;
			vec4 ndcPos = projMatrix * viewMatrix * vec4( refractedRayExit, 1.0 );
			vec2 refractionCoords = ndcPos.xy / ndcPos.w;
			refractionCoords += 1.0;
			refractionCoords /= 2.0;
			transmittedLight = getTransmissionSample( refractionCoords, roughness, ior );
			transmittance = diffuseColor * volumeAttenuation( length( transmissionRay ), attenuationColor, attenuationDistance );
		#endif
		vec3 attenuatedColor = transmittance * transmittedLight.rgb;
		vec3 F = EnvironmentBRDF( n, v, specularColor, specularF90, roughness );
		float transmittanceFactor = ( transmittance.r + transmittance.g + transmittance.b ) / 3.0;
		return vec4( ( 1.0 - F ) * attenuatedColor, 1.0 - ( 1.0 - transmittedLight.a ) * transmittanceFactor );
	}
#endif`,Tv=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
	varying vec2 vUv;
#endif
#ifdef USE_MAP
	varying vec2 vMapUv;
#endif
#ifdef USE_ALPHAMAP
	varying vec2 vAlphaMapUv;
#endif
#ifdef USE_LIGHTMAP
	varying vec2 vLightMapUv;
#endif
#ifdef USE_AOMAP
	varying vec2 vAoMapUv;
#endif
#ifdef USE_BUMPMAP
	varying vec2 vBumpMapUv;
#endif
#ifdef USE_NORMALMAP
	varying vec2 vNormalMapUv;
#endif
#ifdef USE_EMISSIVEMAP
	varying vec2 vEmissiveMapUv;
#endif
#ifdef USE_METALNESSMAP
	varying vec2 vMetalnessMapUv;
#endif
#ifdef USE_ROUGHNESSMAP
	varying vec2 vRoughnessMapUv;
#endif
#ifdef USE_DIFFUSE_ROUGHNESSMAP
	varying vec2 vDiffuseRoughnessMapUv;
#endif
#ifdef USE_ANISOTROPYMAP
	varying vec2 vAnisotropyMapUv;
#endif
#ifdef USE_CLEARCOATMAP
	varying vec2 vClearcoatMapUv;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	varying vec2 vClearcoatNormalMapUv;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	varying vec2 vClearcoatRoughnessMapUv;
#endif
#ifdef USE_IRIDESCENCEMAP
	varying vec2 vIridescenceMapUv;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	varying vec2 vIridescenceThicknessMapUv;
#endif
#ifdef USE_SHEEN_COLORMAP
	varying vec2 vSheenColorMapUv;
#endif
#ifdef USE_SHEEN_ROUGHNESSMAP
	varying vec2 vSheenRoughnessMapUv;
#endif
#ifdef USE_SPECULARMAP
	varying vec2 vSpecularMapUv;
#endif
#ifdef USE_SPECULAR_COLORMAP
	varying vec2 vSpecularColorMapUv;
#endif
#ifdef USE_SPECULAR_INTENSITYMAP
	varying vec2 vSpecularIntensityMapUv;
#endif
#ifdef USE_TRANSMISSIONMAP
	uniform mat3 transmissionMapTransform;
	varying vec2 vTransmissionMapUv;
#endif
#ifdef USE_THICKNESSMAP
	uniform mat3 thicknessMapTransform;
	varying vec2 vThicknessMapUv;
#endif`,Ev=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
	varying vec2 vUv;
#endif
#ifdef USE_MAP
	uniform mat3 mapTransform;
	varying vec2 vMapUv;
#endif
#ifdef USE_ALPHAMAP
	uniform mat3 alphaMapTransform;
	varying vec2 vAlphaMapUv;
#endif
#ifdef USE_LIGHTMAP
	uniform mat3 lightMapTransform;
	varying vec2 vLightMapUv;
#endif
#ifdef USE_AOMAP
	uniform mat3 aoMapTransform;
	varying vec2 vAoMapUv;
#endif
#ifdef USE_BUMPMAP
	uniform mat3 bumpMapTransform;
	varying vec2 vBumpMapUv;
#endif
#ifdef USE_NORMALMAP
	uniform mat3 normalMapTransform;
	varying vec2 vNormalMapUv;
#endif
#ifdef USE_DISPLACEMENTMAP
	uniform mat3 displacementMapTransform;
	varying vec2 vDisplacementMapUv;
#endif
#ifdef USE_EMISSIVEMAP
	uniform mat3 emissiveMapTransform;
	varying vec2 vEmissiveMapUv;
#endif
#ifdef USE_METALNESSMAP
	uniform mat3 metalnessMapTransform;
	varying vec2 vMetalnessMapUv;
#endif
#ifdef USE_ROUGHNESSMAP
	uniform mat3 roughnessMapTransform;
	varying vec2 vRoughnessMapUv;
#endif
#ifdef USE_DIFFUSE_ROUGHNESSMAP
	uniform mat3 diffuseRoughnessMapTransform;
	varying vec2 vDiffuseRoughnessMapUv;
#endif
#ifdef USE_ANISOTROPYMAP
	uniform mat3 anisotropyMapTransform;
	varying vec2 vAnisotropyMapUv;
#endif
#ifdef USE_CLEARCOATMAP
	uniform mat3 clearcoatMapTransform;
	varying vec2 vClearcoatMapUv;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	uniform mat3 clearcoatNormalMapTransform;
	varying vec2 vClearcoatNormalMapUv;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	uniform mat3 clearcoatRoughnessMapTransform;
	varying vec2 vClearcoatRoughnessMapUv;
#endif
#ifdef USE_SHEEN_COLORMAP
	uniform mat3 sheenColorMapTransform;
	varying vec2 vSheenColorMapUv;
#endif
#ifdef USE_SHEEN_ROUGHNESSMAP
	uniform mat3 sheenRoughnessMapTransform;
	varying vec2 vSheenRoughnessMapUv;
#endif
#ifdef USE_IRIDESCENCEMAP
	uniform mat3 iridescenceMapTransform;
	varying vec2 vIridescenceMapUv;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	uniform mat3 iridescenceThicknessMapTransform;
	varying vec2 vIridescenceThicknessMapUv;
#endif
#ifdef USE_SPECULARMAP
	uniform mat3 specularMapTransform;
	varying vec2 vSpecularMapUv;
#endif
#ifdef USE_SPECULAR_COLORMAP
	uniform mat3 specularColorMapTransform;
	varying vec2 vSpecularColorMapUv;
#endif
#ifdef USE_SPECULAR_INTENSITYMAP
	uniform mat3 specularIntensityMapTransform;
	varying vec2 vSpecularIntensityMapUv;
#endif
#ifdef USE_TRANSMISSIONMAP
	uniform mat3 transmissionMapTransform;
	varying vec2 vTransmissionMapUv;
#endif
#ifdef USE_THICKNESSMAP
	uniform mat3 thicknessMapTransform;
	varying vec2 vThicknessMapUv;
#endif`,Rv=`#if defined( USE_UV ) || defined( USE_ANISOTROPY )
	vUv = vec3( uv, 1 ).xy;
#endif
#ifdef USE_MAP
	vMapUv = ( mapTransform * vec3( MAP_UV, 1 ) ).xy;
#endif
#ifdef USE_ALPHAMAP
	vAlphaMapUv = ( alphaMapTransform * vec3( ALPHAMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_LIGHTMAP
	vLightMapUv = ( lightMapTransform * vec3( LIGHTMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_AOMAP
	vAoMapUv = ( aoMapTransform * vec3( AOMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_BUMPMAP
	vBumpMapUv = ( bumpMapTransform * vec3( BUMPMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_NORMALMAP
	vNormalMapUv = ( normalMapTransform * vec3( NORMALMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_DISPLACEMENTMAP
	vDisplacementMapUv = ( displacementMapTransform * vec3( DISPLACEMENTMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_EMISSIVEMAP
	vEmissiveMapUv = ( emissiveMapTransform * vec3( EMISSIVEMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_METALNESSMAP
	vMetalnessMapUv = ( metalnessMapTransform * vec3( METALNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_ROUGHNESSMAP
	vRoughnessMapUv = ( roughnessMapTransform * vec3( ROUGHNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_DIFFUSE_ROUGHNESSMAP
	vDiffuseRoughnessMapUv = ( diffuseRoughnessMapTransform * vec3( DIFFUSE_ROUGHNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_ANISOTROPYMAP
	vAnisotropyMapUv = ( anisotropyMapTransform * vec3( ANISOTROPYMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_CLEARCOATMAP
	vClearcoatMapUv = ( clearcoatMapTransform * vec3( CLEARCOATMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_CLEARCOAT_NORMALMAP
	vClearcoatNormalMapUv = ( clearcoatNormalMapTransform * vec3( CLEARCOAT_NORMALMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_CLEARCOAT_ROUGHNESSMAP
	vClearcoatRoughnessMapUv = ( clearcoatRoughnessMapTransform * vec3( CLEARCOAT_ROUGHNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_IRIDESCENCEMAP
	vIridescenceMapUv = ( iridescenceMapTransform * vec3( IRIDESCENCEMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_IRIDESCENCE_THICKNESSMAP
	vIridescenceThicknessMapUv = ( iridescenceThicknessMapTransform * vec3( IRIDESCENCE_THICKNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SHEEN_COLORMAP
	vSheenColorMapUv = ( sheenColorMapTransform * vec3( SHEEN_COLORMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SHEEN_ROUGHNESSMAP
	vSheenRoughnessMapUv = ( sheenRoughnessMapTransform * vec3( SHEEN_ROUGHNESSMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SPECULARMAP
	vSpecularMapUv = ( specularMapTransform * vec3( SPECULARMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SPECULAR_COLORMAP
	vSpecularColorMapUv = ( specularColorMapTransform * vec3( SPECULAR_COLORMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_SPECULAR_INTENSITYMAP
	vSpecularIntensityMapUv = ( specularIntensityMapTransform * vec3( SPECULAR_INTENSITYMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_TRANSMISSIONMAP
	vTransmissionMapUv = ( transmissionMapTransform * vec3( TRANSMISSIONMAP_UV, 1 ) ).xy;
#endif
#ifdef USE_THICKNESSMAP
	vThicknessMapUv = ( thicknessMapTransform * vec3( THICKNESSMAP_UV, 1 ) ).xy;
#endif`,Cv=`#if defined( USE_ENVMAP ) || defined( DISTANCE ) || defined ( USE_SHADOWMAP ) || defined ( USE_TRANSMISSION ) || NUM_SPOT_LIGHT_COORDS > 0
	vec4 worldPosition = vec4( transformed, 1.0 );
	#ifdef USE_BATCHING
		worldPosition = batchingMatrix * worldPosition;
	#endif
	#ifdef USE_INSTANCING
		worldPosition = instanceMatrix * worldPosition;
	#endif
	worldPosition = modelMatrix * worldPosition;
#endif`,Iv=`varying vec2 vUv;
uniform mat3 uvTransform;
void main() {
	vUv = ( uvTransform * vec3( uv, 1 ) ).xy;
	gl_Position = vec4( position.xy, 1.0, 1.0 );
}`,kv=`uniform sampler2D t2D;
uniform float backgroundIntensity;
varying vec2 vUv;
void main() {
	vec4 texColor = texture2D( t2D, vUv );
	#ifdef DECODE_VIDEO_TEXTURE
		texColor = vec4( mix( pow( texColor.rgb * 0.9478672986 + vec3( 0.0521327014 ), vec3( 2.4 ) ), texColor.rgb * 0.0773993808, vec3( lessThanEqual( texColor.rgb, vec3( 0.04045 ) ) ) ), texColor.w );
	#endif
	texColor.rgb *= backgroundIntensity;
	gl_FragColor = texColor;
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,Pv=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
	gl_Position.z = gl_Position.w;
}`,Lv=`uniform float backgroundBlurriness;
uniform float backgroundIntensity;
uniform mat3 backgroundRotation;
varying vec3 vWorldDirection;
#include <envmap_common_pars_fragment>
#ifndef ENVMAP_TYPE_PMREM
vec3 cubeDirection( int axis, float side, vec2 uv ) {
	vec3 d = vec3( 2.0 * uv - 1.0, side );
	return axis == 0 ? d.zxy : axis == 1 ? d.yzx : d;
}
vec4 sampleBlurred( vec3 direction ) {
	vec3 a = abs( direction );
	int axis = a.x > a.z && a.x > a.y ? 0 : a.z > a.y ? 2 : 1;
	vec3 d = direction / max( max( a.x, a.y ), a.z );
	float side = d[ axis ];
	vec2 uv = 0.5 * ( axis == 0 ? d.yz : axis == 1 ? d.zx : d.xy ) + 0.5;
	float size = float( textureSize( envMap, 0 ).x );
	vec2 p = uv * size - 0.5;
	vec2 i = floor( p );
	vec2 f = p - i;
	vec2 s1 = ( 1.0 + f * ( 3.0 + f * ( 3.0 - 2.0 * f ) ) ) / 6.0;
	vec2 s0 = 1.0 - s1;
	vec2 q = 1.0 - f;
	vec2 t0 = ( i + 0.5 - q * q * q / ( 6.0 * s0 ) ) / size;
	vec2 t1 = ( i + 1.5 + f * f * f / ( 6.0 * s1 ) ) / size;
	return mix(
		mix( textureCube( envMap, cubeDirection( axis, side, t0 ) ), textureCube( envMap, cubeDirection( axis, side, vec2( t1.x, t0.y ) ) ), s1.x ),
		mix( textureCube( envMap, cubeDirection( axis, side, vec2( t0.x, t1.y ) ) ), textureCube( envMap, cubeDirection( axis, side, t1 ) ), s1.x ),
		s1.y
	);
}
#endif
void main() {
	#ifdef ENVMAP_TYPE_PMREM
		vec4 texColor = textureLod( envMap, backgroundRotation * vWorldDirection, roughnessToMip( backgroundBlurriness ) );
	#else
		vec3 direction = backgroundRotation * vWorldDirection;
		vec4 texColor;
		if ( backgroundBlurriness > 0.0 ) {
			texColor = sampleBlurred( direction );
		} else {
			texColor = textureCube( envMap, direction );
		}
	#endif
	texColor.rgb *= backgroundIntensity;
	gl_FragColor = texColor;
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,Dv=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
	gl_Position.z = gl_Position.w;
}`,Fv=`uniform samplerCube tCube;
uniform float tFlip;
uniform float opacity;
varying vec3 vWorldDirection;
void main() {
	vec4 texColor = textureCube( tCube, vec3( tFlip * vWorldDirection.x, vWorldDirection.yz ) );
	gl_FragColor = texColor;
	gl_FragColor.a *= opacity;
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,Nv=`#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
varying vec2 vHighPrecisionZW;
void main() {
	#include <uv_vertex>
	#include <batching_vertex>
	#include <skinbase_vertex>
	#include <morphinstance_vertex>
	#ifdef USE_DISPLACEMENTMAP
		#include <beginnormal_vertex>
		#include <morphnormal_vertex>
		#include <skinnormal_vertex>
	#endif
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vHighPrecisionZW = gl_Position.zw;
}`,Uv=`#if DEPTH_PACKING == 3200
	uniform float opacity;
#endif
#include <common>
#include <packing>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
varying vec2 vHighPrecisionZW;
void main() {
	vec4 diffuseColor = vec4( 1.0 );
	#include <clipping_planes_fragment>
	#if DEPTH_PACKING == 3200
		diffuseColor.a = opacity;
	#endif
	#include <map_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <logdepthbuf_fragment>
	#ifdef USE_REVERSED_DEPTH_BUFFER
		float fragCoordZ = vHighPrecisionZW[ 0 ] / vHighPrecisionZW[ 1 ];
	#else
		float fragCoordZ = 0.5 * vHighPrecisionZW[ 0 ] / vHighPrecisionZW[ 1 ] + 0.5;
	#endif
	#if DEPTH_PACKING == 3200
		gl_FragColor = vec4( vec3( 1.0 - fragCoordZ ), opacity );
	#elif DEPTH_PACKING == 3201
		gl_FragColor = packDepthToRGBA( fragCoordZ );
	#elif DEPTH_PACKING == 3202
		gl_FragColor = vec4( packDepthToRGB( fragCoordZ ), 1.0 );
	#elif DEPTH_PACKING == 3203
		gl_FragColor = vec4( packDepthToRG( fragCoordZ ), 0.0, 1.0 );
	#endif
}`,Ov=`#define DISTANCE
varying vec3 vWorldPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <batching_vertex>
	#include <skinbase_vertex>
	#include <morphinstance_vertex>
	#ifdef USE_DISPLACEMENTMAP
		#include <beginnormal_vertex>
		#include <morphnormal_vertex>
		#include <skinnormal_vertex>
	#endif
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <worldpos_vertex>
	#include <clipping_planes_vertex>
	vWorldPosition = worldPosition.xyz;
}`,Bv=`#define DISTANCE
uniform vec3 referencePosition;
uniform float nearDistance;
uniform float farDistance;
varying vec3 vWorldPosition;
#include <common>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( 1.0 );
	#include <clipping_planes_fragment>
	#include <map_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	float dist = length( vWorldPosition - referencePosition );
	dist = ( dist - nearDistance ) / ( farDistance - nearDistance );
	dist = saturate( dist );
	gl_FragColor = vec4( dist, 0.0, 0.0, 1.0 );
}`,zv=`varying vec3 vWorldDirection;
#include <common>
void main() {
	vWorldDirection = transformDirection( position, modelMatrix );
	#include <begin_vertex>
	#include <project_vertex>
}`,Hv=`uniform sampler2D tEquirect;
varying vec3 vWorldDirection;
#include <common>
void main() {
	vec3 direction = normalize( vWorldDirection );
	vec2 sampleUV = equirectUv( direction );
	gl_FragColor = texture2D( tEquirect, sampleUV );
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
}`,Gv=`uniform float scale;
attribute float lineDistance;
varying float vLineDistance;
#include <common>
#include <uv_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	vLineDistance = scale * lineDistance;
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <fog_vertex>
}`,Vv=`uniform vec3 diffuse;
uniform float opacity;
uniform float dashSize;
uniform float totalSize;
varying float vLineDistance;
#include <common>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <fog_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	if ( mod( vLineDistance, totalSize ) > dashSize ) {
		discard;
	}
	vec3 outgoingLight = vec3( 0.0 );
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	outgoingLight = diffuseColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
}`,jv=`#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <envmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#if defined ( USE_ENVMAP ) || defined ( USE_SKINNING )
		#include <beginnormal_vertex>
		#include <morphnormal_vertex>
		#include <skinbase_vertex>
		#include <skinnormal_vertex>
		#include <defaultnormal_vertex>
	#endif
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <worldpos_vertex>
	#include <envmap_vertex>
	#include <fog_vertex>
}`,Wv=`uniform vec3 diffuse;
uniform float opacity;
#ifndef FLAT_SHADED
	varying vec3 vNormal;
#endif
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_pars_fragment>
#include <fog_pars_fragment>
#include <specularmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <specularmap_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	#ifdef USE_LIGHTMAP
		vec4 lightMapTexel = texture2D( lightMap, vLightMapUv );
		reflectedLight.indirectDiffuse += lightMapTexel.rgb * lightMapIntensity * RECIPROCAL_PI;
	#else
		reflectedLight.indirectDiffuse += vec3( 1.0 );
	#endif
	#include <aomap_fragment>
	reflectedLight.indirectDiffuse *= diffuseColor.rgb;
	vec3 outgoingLight = reflectedLight.indirectDiffuse;
	#include <envmap_fragment>
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,qv=`#define LAMBERT
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <envmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <envmap_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,Xv=`#define LAMBERT
uniform vec3 diffuse;
uniform vec3 emissive;
uniform float opacity;
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_pars_fragment>
#include <envmap_physical_pars_fragment>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_lambert_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <specularmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <specularmap_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_lambert_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 outgoingLight = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse + totalEmissiveRadiance;
	#include <envmap_fragment>
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,Kv=`#define MATCAP
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <color_pars_vertex>
#include <displacementmap_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <fog_vertex>
	vViewPosition = - mvPosition.xyz;
}`,Jv=`#define MATCAP
uniform vec3 diffuse;
uniform float opacity;
uniform sampler2D matcap;
varying vec3 vViewPosition;
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <fog_pars_fragment>
#include <normal_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	vec3 viewDir = normalize( vViewPosition );
	vec3 x = normalize( vec3( viewDir.z, 0.0, - viewDir.x ) );
	vec3 y = cross( viewDir, x );
	vec2 uv = vec2( dot( x, normal ), dot( y, normal ) ) * 0.495 + 0.5;
	#ifdef USE_MATCAP
		vec4 matcapColor = texture2D( matcap, uv );
	#else
		vec4 matcapColor = vec4( vec3( mix( 0.2, 0.8, uv.y ) ), 1.0 );
	#endif
	vec3 outgoingLight = diffuseColor.rgb * matcapColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,Yv=`#define NORMAL
#if defined( FLAT_SHADED ) || defined( USE_BUMPMAP ) || defined( USE_NORMALMAP_TANGENTSPACE )
	varying vec3 vViewPosition;
#endif
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphinstance_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
#if defined( FLAT_SHADED ) || defined( USE_BUMPMAP ) || defined( USE_NORMALMAP_TANGENTSPACE )
	vViewPosition = - mvPosition.xyz;
#endif
}`,Zv=`#define NORMAL
uniform float opacity;
#if defined( FLAT_SHADED ) || defined( USE_BUMPMAP ) || defined( USE_NORMALMAP_TANGENTSPACE )
	varying vec3 vViewPosition;
#endif
#include <uv_pars_fragment>
#include <normal_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( 0.0, 0.0, 0.0, opacity );
	#include <clipping_planes_fragment>
	#include <logdepthbuf_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	gl_FragColor = vec4( normalize( normal ) * 0.5 + 0.5, diffuseColor.a );
	#ifdef OPAQUE
		gl_FragColor.a = 1.0;
	#endif
}`,Qv=`#define PHONG
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <envmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphinstance_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <envmap_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,$v=`#define PHONG
uniform vec3 diffuse;
uniform vec3 emissive;
uniform vec3 specular;
uniform float shininess;
uniform float opacity;
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_pars_fragment>
#include <envmap_physical_pars_fragment>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_phong_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <specularmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <specularmap_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_phong_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 outgoingLight = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse + reflectedLight.directSpecular + reflectedLight.indirectSpecular + totalEmissiveRadiance;
	#include <envmap_fragment>
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,e3=`#define STANDARD
varying vec3 vViewPosition;
#ifdef USE_TRANSMISSION
	varying vec3 vWorldPosition;
#endif
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
#ifdef USE_TRANSMISSION
	vWorldPosition = worldPosition.xyz;
#endif
}`,t3=`#define STANDARD
#ifdef PHYSICAL
	#define IOR
	#define USE_SPECULAR
#endif
uniform vec3 diffuse;
uniform vec3 emissive;
uniform float roughness;
uniform float metalness;
uniform float opacity;
#ifdef IOR
	uniform float ior;
#endif
#ifdef USE_SPECULAR
	uniform float specularIntensity;
	uniform vec3 specularColor;
	#ifdef USE_SPECULAR_COLORMAP
		uniform sampler2D specularColorMap;
	#endif
	#ifdef USE_SPECULAR_INTENSITYMAP
		uniform sampler2D specularIntensityMap;
	#endif
#endif
#ifdef USE_CLEARCOAT
	uniform float clearcoat;
	uniform float clearcoatRoughness;
#endif
#ifdef USE_DIFFUSE_ROUGHNESS
	uniform float diffuseRoughness;
	#ifdef USE_DIFFUSE_ROUGHNESSMAP
		uniform sampler2D diffuseRoughnessMap;
	#endif
#endif
#ifdef USE_DISPERSION
	uniform float dispersion;
#endif
#ifdef USE_RETROREFLECTION
	uniform float retroreflectivity;
#endif
#ifdef USE_IRIDESCENCE
	uniform float iridescence;
	uniform float iridescenceIOR;
	uniform float iridescenceThicknessMinimum;
	uniform float iridescenceThicknessMaximum;
#endif
#ifdef USE_SHEEN
	uniform vec3 sheenColor;
	uniform float sheenRoughness;
	#ifdef USE_SHEEN_COLORMAP
		uniform sampler2D sheenColorMap;
	#endif
	#ifdef USE_SHEEN_ROUGHNESSMAP
		uniform sampler2D sheenRoughnessMap;
	#endif
#endif
#ifdef USE_ANISOTROPY
	uniform vec2 anisotropyVector;
	#ifdef USE_ANISOTROPYMAP
		uniform sampler2D anisotropyMap;
	#endif
#endif
varying vec3 vViewPosition;
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <iridescence_fragment>
#include <envmap_common_pars_fragment>
#include <envmap_physical_pars_fragment>
#include <fog_pars_fragment>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_physical_pars_fragment>
#include <transmission_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <clearcoat_pars_fragment>
#include <iridescence_pars_fragment>
#include <roughnessmap_pars_fragment>
#include <metalnessmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <roughnessmap_fragment>
	#include <metalnessmap_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <clearcoat_normal_fragment_begin>
	#include <clearcoat_normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_physical_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 totalDiffuse = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse;
	vec3 totalSpecular = reflectedLight.directSpecular + reflectedLight.indirectSpecular;
	#include <transmission_fragment>
	vec3 outgoingLight = totalDiffuse + totalSpecular + totalEmissiveRadiance;
	#ifdef USE_SHEEN
 
		outgoingLight = outgoingLight + sheenSpecularDirect + sheenSpecularIndirect;
 
 	#endif
	#ifdef USE_CLEARCOAT
		float dotNVcc = saturate( dot( geometryClearcoatNormal, geometryViewDir ) );
		vec3 Fcc = F_Schlick( material.clearcoatF0, material.clearcoatF90, dotNVcc );
		outgoingLight = outgoingLight * ( 1.0 - material.clearcoat * Fcc ) + ( clearcoatSpecularDirect + clearcoatSpecularIndirect ) * material.clearcoat;
	#endif
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,n3=`#define TOON
varying vec3 vViewPosition;
#include <common>
#include <batching_pars_vertex>
#include <uv_pars_vertex>
#include <displacementmap_pars_vertex>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <normal_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <normal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <displacementmap_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	vViewPosition = - mvPosition.xyz;
	#include <worldpos_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,i3=`#define TOON
uniform vec3 diffuse;
uniform vec3 emissive;
uniform float opacity;
#include <common>
#include <dithering_pars_fragment>
#include <color_pars_fragment>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <aomap_pars_fragment>
#include <lightmap_pars_fragment>
#include <emissivemap_pars_fragment>
#include <gradientmap_pars_fragment>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <normal_pars_fragment>
#include <lights_toon_pars_fragment>
#include <shadowmap_pars_fragment>
#include <bumpmap_pars_fragment>
#include <normalmap_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	ReflectedLight reflectedLight = ReflectedLight( vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ), vec3( 0.0 ) );
	vec3 totalEmissiveRadiance = emissive;
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <color_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	#include <normal_fragment_begin>
	#include <normal_fragment_maps>
	#include <emissivemap_fragment>
	#include <lights_toon_fragment>
	#include <lights_fragment_begin>
	#include <lights_fragment_maps>
	#include <lights_fragment_end>
	#include <aomap_fragment>
	vec3 outgoingLight = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse + totalEmissiveRadiance;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
	#include <dithering_fragment>
}`,a3=`uniform float size;
uniform float scale;
#include <common>
#include <color_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
#ifdef USE_POINTS_UV
	varying vec2 vUv;
	uniform mat3 uvTransform;
#endif
void main() {
	#ifdef USE_POINTS_UV
		vUv = ( uvTransform * vec3( uv, 1 ) ).xy;
	#endif
	#include <color_vertex>
	#include <morphinstance_vertex>
	#include <morphcolor_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <project_vertex>
	gl_PointSize = size;
	#ifdef USE_SIZEATTENUATION
		bool isPerspective = isPerspectiveMatrix( projectionMatrix );
		if ( isPerspective ) gl_PointSize *= ( scale / - mvPosition.z );
	#endif
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <worldpos_vertex>
	#include <fog_vertex>
}`,r3=`uniform vec3 diffuse;
uniform float opacity;
#include <common>
#include <color_pars_fragment>
#include <map_particle_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <fog_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	vec3 outgoingLight = vec3( 0.0 );
	#include <logdepthbuf_fragment>
	#include <map_particle_fragment>
	#include <color_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	outgoingLight = diffuseColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
}`,s3=`#include <common>
#include <batching_pars_vertex>
#include <fog_pars_vertex>
#include <morphtarget_pars_vertex>
#include <skinning_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <shadowmap_pars_vertex>
void main() {
	#include <batching_vertex>
	#include <beginnormal_vertex>
	#include <morphinstance_vertex>
	#include <morphnormal_vertex>
	#include <skinbase_vertex>
	#include <skinnormal_vertex>
	#include <defaultnormal_vertex>
	#include <begin_vertex>
	#include <morphtarget_vertex>
	#include <skinning_vertex>
	#include <project_vertex>
	#include <logdepthbuf_vertex>
	#include <worldpos_vertex>
	#include <shadowmap_vertex>
	#include <fog_vertex>
}`,o3=`uniform vec3 color;
uniform float opacity;
#include <common>
#include <fog_pars_fragment>
#include <bsdfs>
#include <lights_pars_begin>
#include <logdepthbuf_pars_fragment>
#include <shadowmap_pars_fragment>
#include <shadowmask_pars_fragment>
void main() {
	#include <logdepthbuf_fragment>
	gl_FragColor = vec4( color, opacity * ( 1.0 - getShadowMask() ) );
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
	#include <premultiplied_alpha_fragment>
}`,c3=`uniform float rotation;
uniform vec2 center;
#include <common>
#include <uv_pars_vertex>
#include <fog_pars_vertex>
#include <logdepthbuf_pars_vertex>
#include <clipping_planes_pars_vertex>
void main() {
	#include <uv_vertex>
	vec4 mvPosition = modelViewMatrix[ 3 ];
	vec2 scale = vec2( length( modelMatrix[ 0 ].xyz ), length( modelMatrix[ 1 ].xyz ) );
	#ifndef USE_SIZEATTENUATION
		bool isPerspective = isPerspectiveMatrix( projectionMatrix );
		if ( isPerspective ) scale *= - mvPosition.z;
	#endif
	vec2 alignedPosition = ( position.xy - ( center - vec2( 0.5 ) ) ) * scale;
	vec2 rotatedPosition;
	rotatedPosition.x = cos( rotation ) * alignedPosition.x - sin( rotation ) * alignedPosition.y;
	rotatedPosition.y = sin( rotation ) * alignedPosition.x + cos( rotation ) * alignedPosition.y;
	mvPosition.xy += rotatedPosition;
	gl_Position = projectionMatrix * mvPosition;
	#include <logdepthbuf_vertex>
	#include <clipping_planes_vertex>
	#include <fog_vertex>
}`,l3=`uniform vec3 diffuse;
uniform float opacity;
#include <common>
#include <uv_pars_fragment>
#include <map_pars_fragment>
#include <alphamap_pars_fragment>
#include <alphatest_pars_fragment>
#include <alphahash_pars_fragment>
#include <fog_pars_fragment>
#include <logdepthbuf_pars_fragment>
#include <clipping_planes_pars_fragment>
void main() {
	vec4 diffuseColor = vec4( diffuse, opacity );
	#include <clipping_planes_fragment>
	vec3 outgoingLight = vec3( 0.0 );
	#include <logdepthbuf_fragment>
	#include <map_fragment>
	#include <alphamap_fragment>
	#include <alphatest_fragment>
	#include <alphahash_fragment>
	outgoingLight = diffuseColor.rgb;
	#include <opaque_fragment>
	#include <tonemapping_fragment>
	#include <colorspace_fragment>
	#include <fog_fragment>
}`,Qe={alphahash_fragment:k1,alphahash_pars_fragment:P1,alphamap_fragment:L1,alphamap_pars_fragment:D1,alphatest_fragment:F1,alphatest_pars_fragment:N1,aomap_fragment:U1,aomap_pars_fragment:O1,batching_pars_vertex:B1,batching_vertex:z1,begin_vertex:H1,beginnormal_vertex:G1,bsdfs:V1,iridescence_fragment:j1,bumpmap_pars_fragment:W1,clipping_planes_fragment:q1,clipping_planes_pars_fragment:X1,clipping_planes_pars_vertex:K1,clipping_planes_vertex:J1,color_fragment:Y1,color_pars_fragment:Z1,color_pars_vertex:Q1,color_vertex:$1,common:ex,defaultnormal_vertex:tx,displacementmap_pars_vertex:nx,displacementmap_vertex:ix,emissivemap_fragment:ax,emissivemap_pars_fragment:rx,colorspace_fragment:sx,colorspace_pars_fragment:ox,envmap_fragment:cx,envmap_common_pars_fragment:lx,envmap_pars_fragment:dx,envmap_pars_vertex:hx,envmap_physical_pars_fragment:Mx,envmap_vertex:fx,fog_vertex:ux,fog_pars_vertex:px,fog_fragment:mx,fog_pars_fragment:bx,gradientmap_pars_fragment:gx,lightmap_pars_fragment:xx,lights_lambert_fragment:vx,lights_lambert_pars_fragment:yx,lights_pars_begin:_x,lights_toon_fragment:wx,lights_toon_pars_fragment:Sx,lights_phong_fragment:Ax,lights_phong_pars_fragment:Tx,lights_physical_fragment:Ex,lights_physical_pars_fragment:Rx,lights_fragment_begin:Cx,lights_fragment_maps:Ix,lights_fragment_end:kx,lightprobes_pars_fragment:Px,logdepthbuf_fragment:Lx,logdepthbuf_pars_fragment:Dx,logdepthbuf_pars_vertex:Fx,logdepthbuf_vertex:Nx,map_fragment:Ux,map_pars_fragment:Ox,map_particle_fragment:Bx,map_particle_pars_fragment:zx,metalnessmap_fragment:Hx,metalnessmap_pars_fragment:Gx,morphinstance_vertex:Vx,morphcolor_vertex:jx,morphnormal_vertex:Wx,morphtarget_pars_vertex:qx,morphtarget_vertex:Xx,normal_fragment_begin:Kx,normal_fragment_maps:Jx,normal_pars_fragment:Yx,normal_pars_vertex:Zx,normal_vertex:Qx,normalmap_pars_fragment:$x,clearcoat_normal_fragment_begin:ev,clearcoat_normal_fragment_maps:tv,clearcoat_pars_fragment:nv,iridescence_pars_fragment:iv,opaque_fragment:av,packing:rv,premultiplied_alpha_fragment:sv,project_vertex:ov,dithering_fragment:cv,dithering_pars_fragment:lv,roughnessmap_fragment:dv,roughnessmap_pars_fragment:hv,shadowmap_pars_fragment:fv,shadowmap_pars_vertex:uv,shadowmap_vertex:pv,shadowmask_pars_fragment:mv,skinbase_vertex:bv,skinning_pars_vertex:gv,skinning_vertex:xv,skinnormal_vertex:vv,specularmap_fragment:yv,specularmap_pars_fragment:_v,tonemapping_fragment:Mv,tonemapping_pars_fragment:wv,transmission_fragment:Sv,transmission_pars_fragment:Av,uv_pars_fragment:Tv,uv_pars_vertex:Ev,uv_vertex:Rv,worldpos_vertex:Cv,background_vert:Iv,background_frag:kv,backgroundCube_vert:Pv,backgroundCube_frag:Lv,cube_vert:Dv,cube_frag:Fv,depth_vert:Nv,depth_frag:Uv,distance_vert:Ov,distance_frag:Bv,equirect_vert:zv,equirect_frag:Hv,linedashed_vert:Gv,linedashed_frag:Vv,meshbasic_vert:jv,meshbasic_frag:Wv,meshlambert_vert:qv,meshlambert_frag:Xv,meshmatcap_vert:Kv,meshmatcap_frag:Jv,meshnormal_vert:Yv,meshnormal_frag:Zv,meshphong_vert:Qv,meshphong_frag:$v,meshphysical_vert:e3,meshphysical_frag:t3,meshtoon_vert:n3,meshtoon_frag:i3,points_vert:a3,points_frag:r3,shadow_vert:s3,shadow_frag:o3,sprite_vert:c3,sprite_frag:l3},ur=class extends dn{constructor(e=1,t={}){super(e,e,t),this.isWebGLCubeRenderTarget=!0;let n={width:e,height:e,depth:1},a=[n,n,n,n,n,n];this.texture=new ro(a),this._setTextureOptions(t),this.texture.isRenderTargetTexture=!0}fromEquirectangularTexture(e,t){this.texture.type=t.type,this.texture.colorSpace=t.colorSpace,this.texture.generateMipmaps=t.generateMipmaps,this.texture.minFilter=t.minFilter,this.texture.magFilter=t.magFilter;let n={uniforms:{tEquirect:{value:null}},vertexShader:`

				varying vec3 vWorldDirection;

				vec3 transformDirection( in vec3 dir, in mat4 matrix ) {

					return normalize( ( matrix * vec4( dir, 0.0 ) ).xyz );

				}

				void main() {

					vWorldDirection = transformDirection( position, modelMatrix );

					#include <begin_vertex>
					#include <project_vertex>

				}
			`,fragmentShader:`

				uniform sampler2D tEquirect;

				varying vec3 vWorldDirection;

				#include <common>

				void main() {

					vec3 direction = normalize( vWorldDirection );

					vec2 sampleUV = equirectUv( direction );

					gl_FragColor = texture2D( tEquirect, sampleUV );

				}
			`},a=new La(5,5,5),r=new Pt({name:"CubemapFromEquirect",uniforms:fr(n.uniforms),vertexShader:n.vertexShader,fragmentShader:n.fragmentShader,side:Mn,blending:dr});r.uniforms.tEquirect.value=t;let s=new Tt(a,r),o=t.minFilter;return t.minFilter===si&&(t.minFilter=Vt),new Na(1,10,this).update(e,s),t.minFilter=o,s.geometry.dispose(),s.material.dispose(),this}clear(e,t=!0,n=!0,a=!0){let r=e.getRenderTarget();for(let s=0;s<6;s++)e.setRenderTarget(this,s),e.clear(t,n,a);e.setRenderTarget(r)}},Fl=class{constructor(e,t){this._renderer=e,this._name=t,this._cubeCamera=new Na(1,10,null),this._boxMesh=new Tt(new La(5,5,5),null),this._cubemapMaterial=null,this._equirectMaterial=null}fromTexture(e,t){let n;return e.mapping===ga||e.mapping===Ua?(this._cubemapMaterial===null&&(this._cubemapMaterial=_p(this._name)),n=this._cubemapMaterial,n.uniforms.flipEnvMap.value=e.isRenderTargetTexture===!1?-1:1):(this._equirectMaterial===null&&(this._equirectMaterial=yp(this._name)),n=this._equirectMaterial),n.uniforms.envMap.value=e,this.render(t,0,n),t}render(e,t,n){let a=this._boxMesh,r=this._cubeCamera;a.material=n,r.renderTarget=e,r.activeMipmapLevel=t;let s=e.width>>t;e.viewport.set(0,0,s,s),r.update(this._renderer,a),e.viewport.set(0,0,e.width,e.height)}compileCubemapShader(){this._cubemapMaterial===null&&(this._cubemapMaterial=_p(this._name),this._compileMaterial(this._cubemapMaterial))}compileEquirectangularShader(){this._equirectMaterial===null&&(this._equirectMaterial=yp(this._name),this._compileMaterial(this._equirectMaterial))}dispose(){this._cubemapMaterial!==null&&this._cubemapMaterial.dispose(),this._equirectMaterial!==null&&this._equirectMaterial.dispose(),this._boxMesh.geometry.dispose()}_compileMaterial(e){this._boxMesh.material=e,this._renderer.compile(this._boxMesh,this._cubeCamera.children[0])}};function Nl(i,e,t){return new ur(i,{minFilter:si,generateMipmaps:e,type:wn,colorSpace:Bn,depthBuffer:t})}function bs(i,e,t){return new Pt({name:i,uniforms:e,vertexShader:Qe.cube_vert,fragmentShader:t,side:Mn,blending:dr,depthTest:!1,depthWrite:!1})}function yp(i){return bs(i+"EquirectangularToCubemap",{envMap:{value:null}},`

		varying vec3 vWorldDirection;

		uniform sampler2D envMap;

		#include <common>

		void main() {

			// Average four subpixel samples to preserve small, bright features.
			vec3 direction = normalize( vWorldDirection );
			vec3 dx = dFdx( direction ) * 0.25;
			vec3 dy = dFdy( direction ) * 0.25;

			vec3 color = textureLod( envMap, equirectUv( normalize( direction - dx - dy ) ), 0.0 ).rgb;
			color += textureLod( envMap, equirectUv( normalize( direction + dx - dy ) ), 0.0 ).rgb;
			color += textureLod( envMap, equirectUv( normalize( direction - dx + dy ) ), 0.0 ).rgb;
			color += textureLod( envMap, equirectUv( normalize( direction + dx + dy ) ), 0.0 ).rgb;
			gl_FragColor = vec4( color * 0.25, 1.0 );

		}
	`)}function _p(i){return bs(i+"CubemapToCubemap",{envMap:{value:null},flipEnvMap:{value:-1}},`

		varying vec3 vWorldDirection;

		uniform samplerCube envMap;
		uniform float flipEnvMap;

		void main() {

			gl_FragColor = vec4( textureLod( envMap, vec3( flipEnvMap * vWorldDirection.x, vWorldDirection.yz ), 0.0 ).rgb, 1.0 );

		}
	`)}var d3=256,Mp=256,h3=512,Sh=class{constructor(e){this._cubeMapGenerator=new Fl(e,"BackgroundBlur"),this._sourceTarget=null,this._blurMaterial=null}fromTexture(e,t,n=null){let a=t*9-1,r=(a<0?Math.max(a+1,0):Math.pow(2,a))/64,s=Math.min(Math.max(Eo(6/r),16),d3),o=Math.min(2*s,Mp),c=2/o,l=2/s,d=Math.max(Math.sqrt(Math.max(r*r-l*l/3-c*c/6,0)),.25*l);n!==null&&n.width!==s&&(n.dispose(),n=null),n===null&&(n=Nl(s,!1,!1),n.texture.minFilter=Vt);let f=this._getSourceTarget(e);this._blurMaterial===null&&(this._blurMaterial=f3());let h=this._blurMaterial.uniforms;return h.envMap.value=f.texture,h.falloff.value=-.5/(d*d),h.level.value=Math.log2(f.width/o),h.sourceSize.value=o,h.radius.value=s>16?Math.ceil(4*d/c):0,this._cubeMapGenerator.render(n,0,this._blurMaterial),n}dispose(){this._sourceTarget!==null&&this._sourceTarget.dispose(),this._blurMaterial!==null&&this._blurMaterial.dispose(),this._cubeMapGenerator.dispose()}_getSourceTarget(e){let t=e.image,a=e.mapping===ga||e.mapping===Ua?t[0].width||t[0].image.width:t.width/8,r=Math.min(Math.max(Eo(a),Mp),h3);return this._sourceTarget!==null&&this._sourceTarget.width!==r&&(this._sourceTarget.dispose(),this._sourceTarget=null),this._sourceTarget===null&&(this._sourceTarget=Nl(r,!0,!1)),this._cubeMapGenerator.fromTexture(e,this._sourceTarget),this._sourceTarget}};function f3(){return bs("BackgroundBlur",{envMap:{value:null},falloff:{value:0},level:{value:0},sourceSize:{value:0},radius:{value:0}},`

		#include <common>

		uniform samplerCube envMap;
		uniform float falloff;
		uniform float level;
		uniform int sourceSize;
		uniform int radius;

		varying vec3 vWorldDirection;

		// The texels of a cube map get smaller towards the edges of a face.
		// Taps read a coarser level there, so that they do not skip texels.
		vec3 sampleSource( vec3 tap ) {

			vec3 a = abs( tap );

			float m = max( a.x, max( a.y, a.z ) );

			return textureLod( envMap, tap, m < 1.0 ? level - 2.0 * log2( m ) : level ).rgb;

		}

		void main() {

			vec3 direction = normalize( vWorldDirection );
			float spacing = 2.0 / float( sourceSize );
			vec3 color = vec3( 0.0 );
			float weightSum = 0.0;

			if ( radius > 0 ) {

				vec3 up = abs( direction.z ) < 0.999 ? vec3( 0.0, 0.0, 1.0 ) : vec3( 1.0, 0.0, 0.0 );
				vec3 tangent = normalize( cross( up, direction ) );
				vec3 bitangent = cross( direction, tangent );

				// Weight tangent-plane taps by angular Gaussian and solid angle.
				// Uniform bounds prevent loop unrolling.
				int radius2 = radius * radius;

				for ( int i = - radius; i <= radius; i ++ ) {

					int jMax = int( sqrt( float( radius2 - i * i ) + 0.5 ) );
					float ox = float( i ) * spacing;
					vec3 row = direction + ox * tangent;

					for ( int j = 0; j <= jMax; j ++ ) {

						float oy = float( j ) * spacing;
						float r2 = ox * ox + oy * oy;
						float theta = atan( sqrt( r2 ) );
						float invR = inversesqrt( 1.0 + r2 );
						float weight = exp( falloff * theta * theta ) * invR * invR * invR;
						vec3 dy = oy * bitangent;

						color += weight * sampleSource( row + dy );
						weightSum += weight;

						// Mirrored taps share Gaussian and solid angle weights.
						if ( j > 0 ) {

							color += weight * sampleSource( row - dy );
							weightSum += weight;

						}

					}

				}

			} else {

				// Wide blurs pair every texel of the source with its antipode.
				for ( int axis = 0; axis < 3; axis ++ ) {

					for ( int y = 0; y < sourceSize; y ++ ) {

						for ( int x = 0; x < sourceSize; x ++ ) {

							vec2 st = ( vec2( float( x ), float( y ) ) + 0.5 ) * spacing - 1.0;

							vec3 d = axis == 0 ? vec3( 1.0, st ) : axis == 1 ? vec3( st.x, 1.0, st.y ) : vec3( st, 1.0 );
							float r2 = dot( d, d );
							float solidAngle = inversesqrt( r2 * r2 * r2 );
							float theta = acos( clamp( dot( direction, d * inversesqrt( r2 ) ), - 1.0, 1.0 ) );
							float weight = exp( falloff * theta * theta ) * solidAngle;

							color += weight * textureLod( envMap, d, level ).rgb;
							weightSum += weight;

							theta = PI - theta;
							weight = exp( falloff * theta * theta ) * solidAngle;

							color += weight * textureLod( envMap, - d, level ).rgb;
							weightSum += weight;

						}

					}

				}

			}

			gl_FragColor = vec4( color / weightSum, 1.0 );

		}
	`)}var _e={common:{diffuse:{value:new Pe(16777215)},opacity:{value:1},map:{value:null},mapTransform:{value:new Xe},alphaMap:{value:null},alphaMapTransform:{value:new Xe},alphaTest:{value:0}},specularmap:{specularMap:{value:null},specularMapTransform:{value:new Xe}},envmap:{envMap:{value:null},envMapRotation:{value:new Xe},reflectivity:{value:1},ior:{value:1.5},refractionRatio:{value:.98},dfgLUT:{value:null}},aomap:{aoMap:{value:null},aoMapIntensity:{value:1},aoMapTransform:{value:new Xe}},lightmap:{lightMap:{value:null},lightMapIntensity:{value:1},lightMapTransform:{value:new Xe}},bumpmap:{bumpMap:{value:null},bumpMapTransform:{value:new Xe},bumpScale:{value:1}},normalmap:{normalMap:{value:null},normalMapTransform:{value:new Xe},normalScale:{value:new Be(1,1)}},displacementmap:{displacementMap:{value:null},displacementMapTransform:{value:new Xe},displacementScale:{value:1},displacementBias:{value:0}},emissivemap:{emissiveMap:{value:null},emissiveMapTransform:{value:new Xe}},metalnessmap:{metalnessMap:{value:null},metalnessMapTransform:{value:new Xe}},roughnessmap:{roughnessMap:{value:null},roughnessMapTransform:{value:new Xe}},gradientmap:{gradientMap:{value:null}},fog:{fogDensity:{value:25e-5},fogNear:{value:1},fogFar:{value:2e3},fogColor:{value:new Pe(16777215)}},lights:{ambientLightColor:{value:[]},sunLights:{value:[],properties:{direction:{},color:{}}},sunLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{}}},sunShadowMatrix:{value:[]},sunShadowCascade:{value:[]},directionalLights:{value:[],properties:{direction:{},color:{}}},directionalLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{}}},directionalShadowMatrix:{value:[]},spotLights:{value:[],properties:{color:{},position:{},direction:{},distance:{},coneCos:{},penumbraCos:{},decay:{}}},spotLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{}}},spotLightMap:{value:[]},spotLightMatrix:{value:[]},pointLights:{value:[],properties:{color:{},position:{},decay:{},distance:{}}},pointLightShadows:{value:[],properties:{shadowIntensity:1,shadowBias:{},shadowNormalBias:{},shadowRadius:{},shadowMapSize:{},shadowCameraNear:{},shadowCameraFar:{}}},pointShadowMatrix:{value:[]},hemisphereLights:{value:[],properties:{direction:{},skyColor:{},groundColor:{}}},rectAreaLights:{value:[],properties:{color:{},position:{},width:{},height:{}}},ltc_1:{value:null},ltc_2:{value:null},probesSH:{value:[]},probesMin:{value:[]},probesMax:{value:[]},probesResolution:{value:[]},probesIntensity:{value:[]}},points:{diffuse:{value:new Pe(16777215)},opacity:{value:1},size:{value:1},scale:{value:1},map:{value:null},alphaMap:{value:null},alphaMapTransform:{value:new Xe},alphaTest:{value:0},uvTransform:{value:new Xe}},sprite:{diffuse:{value:new Pe(16777215)},opacity:{value:1},center:{value:new Be(.5,.5)},rotation:{value:0},map:{value:null},mapTransform:{value:new Xe},alphaMap:{value:null},alphaMapTransform:{value:new Xe},alphaTest:{value:0}}},qi={basic:{uniforms:Ln([_e.common,_e.specularmap,_e.envmap,_e.aomap,_e.lightmap,_e.fog]),vertexShader:Qe.meshbasic_vert,fragmentShader:Qe.meshbasic_frag},lambert:{uniforms:Ln([_e.common,_e.specularmap,_e.envmap,_e.aomap,_e.lightmap,_e.emissivemap,_e.bumpmap,_e.normalmap,_e.displacementmap,_e.fog,_e.lights,{emissive:{value:new Pe(0)},envMapIntensity:{value:1}}]),vertexShader:Qe.meshlambert_vert,fragmentShader:Qe.meshlambert_frag},phong:{uniforms:Ln([_e.common,_e.specularmap,_e.envmap,_e.aomap,_e.lightmap,_e.emissivemap,_e.bumpmap,_e.normalmap,_e.displacementmap,_e.fog,_e.lights,{emissive:{value:new Pe(0)},specular:{value:new Pe(1118481)},shininess:{value:30},envMapIntensity:{value:1}}]),vertexShader:Qe.meshphong_vert,fragmentShader:Qe.meshphong_frag},standard:{uniforms:Ln([_e.common,_e.envmap,_e.aomap,_e.lightmap,_e.emissivemap,_e.bumpmap,_e.normalmap,_e.displacementmap,_e.roughnessmap,_e.metalnessmap,_e.fog,_e.lights,{emissive:{value:new Pe(0)},roughness:{value:1},metalness:{value:0},envMapIntensity:{value:1}}]),vertexShader:Qe.meshphysical_vert,fragmentShader:Qe.meshphysical_frag},toon:{uniforms:Ln([_e.common,_e.aomap,_e.lightmap,_e.emissivemap,_e.bumpmap,_e.normalmap,_e.displacementmap,_e.gradientmap,_e.fog,_e.lights,{emissive:{value:new Pe(0)}}]),vertexShader:Qe.meshtoon_vert,fragmentShader:Qe.meshtoon_frag},matcap:{uniforms:Ln([_e.common,_e.bumpmap,_e.normalmap,_e.displacementmap,_e.fog,{matcap:{value:null}}]),vertexShader:Qe.meshmatcap_vert,fragmentShader:Qe.meshmatcap_frag},points:{uniforms:Ln([_e.points,_e.fog]),vertexShader:Qe.points_vert,fragmentShader:Qe.points_frag},dashed:{uniforms:Ln([_e.common,_e.fog,{scale:{value:1},dashSize:{value:1},totalSize:{value:2}}]),vertexShader:Qe.linedashed_vert,fragmentShader:Qe.linedashed_frag},depth:{uniforms:Ln([_e.common,_e.displacementmap]),vertexShader:Qe.depth_vert,fragmentShader:Qe.depth_frag},normal:{uniforms:Ln([_e.common,_e.bumpmap,_e.normalmap,_e.displacementmap,{opacity:{value:1}}]),vertexShader:Qe.meshnormal_vert,fragmentShader:Qe.meshnormal_frag},sprite:{uniforms:Ln([_e.sprite,_e.fog]),vertexShader:Qe.sprite_vert,fragmentShader:Qe.sprite_frag},background:{uniforms:{uvTransform:{value:new Xe},t2D:{value:null},backgroundIntensity:{value:1}},vertexShader:Qe.background_vert,fragmentShader:Qe.background_frag},backgroundCube:{uniforms:{envMap:{value:null},backgroundBlurriness:{value:0},backgroundIntensity:{value:1},backgroundRotation:{value:new Xe}},vertexShader:Qe.backgroundCube_vert,fragmentShader:Qe.backgroundCube_frag},cube:{uniforms:{tCube:{value:null},tFlip:{value:-1},opacity:{value:1}},vertexShader:Qe.cube_vert,fragmentShader:Qe.cube_frag},equirect:{uniforms:{tEquirect:{value:null}},vertexShader:Qe.equirect_vert,fragmentShader:Qe.equirect_frag},distance:{uniforms:Ln([_e.common,_e.displacementmap,{referencePosition:{value:new N},nearDistance:{value:1},farDistance:{value:1e3}}]),vertexShader:Qe.distance_vert,fragmentShader:Qe.distance_frag},shadow:{uniforms:Ln([_e.lights,_e.fog,{color:{value:new Pe(0)},opacity:{value:1}}]),vertexShader:Qe.shadow_vert,fragmentShader:Qe.shadow_frag}};qi.physical={uniforms:Ln([qi.standard.uniforms,{clearcoat:{value:0},clearcoatMap:{value:null},clearcoatMapTransform:{value:new Xe},clearcoatNormalMap:{value:null},clearcoatNormalMapTransform:{value:new Xe},clearcoatNormalScale:{value:new Be(1,1)},clearcoatRoughness:{value:0},clearcoatRoughnessMap:{value:null},clearcoatRoughnessMapTransform:{value:new Xe},diffuseRoughness:{value:0},diffuseRoughnessMap:{value:null},diffuseRoughnessMapTransform:{value:new Xe},dispersion:{value:0},retroreflectivity:{value:0},iridescence:{value:0},iridescenceMap:{value:null},iridescenceMapTransform:{value:new Xe},iridescenceIOR:{value:1.3},iridescenceThicknessMinimum:{value:100},iridescenceThicknessMaximum:{value:400},iridescenceThicknessMap:{value:null},iridescenceThicknessMapTransform:{value:new Xe},sheen:{value:0},sheenColor:{value:new Pe(0)},sheenColorMap:{value:null},sheenColorMapTransform:{value:new Xe},sheenRoughness:{value:1},sheenRoughnessMap:{value:null},sheenRoughnessMapTransform:{value:new Xe},transmission:{value:0},transmissionMap:{value:null},transmissionMapTransform:{value:new Xe},transmissionSamplerSize:{value:new Be},transmissionSamplerMap:{value:null},thickness:{value:0},thicknessMap:{value:null},thicknessMapTransform:{value:new Xe},attenuationDistance:{value:0},attenuationColor:{value:new Pe(0)},specularColor:{value:new Pe(1,1,1)},specularColorMap:{value:null},specularColorMapTransform:{value:new Xe},specularIntensity:{value:1},specularIntensityMap:{value:null},specularIntensityMapTransform:{value:new Xe},anisotropyVector:{value:new Be},anisotropyMap:{value:null},anisotropyMapTransform:{value:new Xe}}]),vertexShader:Qe.meshphysical_vert,fragmentShader:Qe.meshphysical_frag};var Ll={r:0,b:0,g:0},u3=new Ue,Gp=new Xe;Gp.set(-1,0,0,0,1,0,0,0,1);function p3(i,e,t,n,a,r){let s=new Pe(0),o=a===!0?0:1,c,l,d=null,f=0,h=null,p=new WeakMap,b=null;function g(S){let w=S.isScene===!0?S.background:null;if(w&&w.isTexture){let x=w.mapping;(x===ga||x===Ua||x===Oa||x===xo)&&S.backgroundBlurriness>0&&w.isPMREMTexture===!1?w=u(S):w=e.get(w)}return w}function u(S){let w=S.background,x=p.get(S);x===void 0&&(x={texture:null,version:0,blurriness:0,renderTarget:null,onTextureDispose:function(){x.texture.removeEventListener("dispose",x.onTextureDispose),x.texture=null,x.renderTarget.dispose(),x.renderTarget=null}},p.set(S,x));let y=S.backgroundBlurriness;if(x.texture!==w||x.version!==w.pmremVersion||x.blurriness!==y){let A=w.image;if(!(A&&(w.isCubeTexture===!0?A.length===6&&A.includes(void 0)===!1:A.height>0)))return null;b===null&&(b=new Sh(i)),x.renderTarget=b.fromTexture(w,y,x.renderTarget),x.texture!==w&&(x.texture!==null&&x.texture.removeEventListener("dispose",x.onTextureDispose),w.addEventListener("dispose",x.onTextureDispose),x.texture=w),x.version=w.pmremVersion,x.blurriness=y}return x.renderTarget.texture}function m(S){let w=!1,x=g(S);x===null?M(s,o):x&&x.isColor&&(M(x,1),w=!0);let y=i.xr.getEnvironmentBlendMode();y==="additive"?t.buffers.color.setClear(0,0,0,1,r):y==="alpha-blend"&&t.buffers.color.setClear(0,0,0,0,r),(i.autoClear||w)&&(t.buffers.depth.setTest(!0),t.buffers.depth.setMask(!0),t.buffers.color.setMask(!0),i.clear(i.autoClearColor,i.autoClearDepth,i.autoClearStencil))}function v(S,w){let x=g(w);x&&x.isCubeTexture?(l===void 0&&(l=new Tt(new La(1,1,1),new Pt({name:"BackgroundCubeMaterial",uniforms:fr(qi.backgroundCube.uniforms),vertexShader:qi.backgroundCube.vertexShader,fragmentShader:qi.backgroundCube.fragmentShader,side:Mn,depthTest:!1,depthWrite:!1,fog:!1,allowOverride:!1})),l.geometry.deleteAttribute("normal"),l.geometry.deleteAttribute("uv"),l.onBeforeRender=function(y,A,T){this.matrixWorld.copyPosition(T.matrixWorld)},Object.defineProperty(l.material,"envMap",{get:function(){return this.uniforms.envMap.value}}),n.update(l)),l.material.uniforms.envMap.value=x,l.material.uniforms.backgroundBlurriness.value=w.backgroundBlurriness,l.material.uniforms.backgroundIntensity.value=w.backgroundIntensity,l.material.uniforms.backgroundRotation.value.setFromMatrix4(u3.makeRotationFromEuler(w.backgroundRotation)).transpose(),x.isRenderTargetTexture===!1&&l.material.uniforms.backgroundRotation.value.premultiply(Gp),l.material.toneMapped=rt.getTransfer(x.colorSpace)!==At,(d!==x||f!==x.version||h!==i.toneMapping)&&(l.material.needsUpdate=!0,d=x,f=x.version,h=i.toneMapping),l.layers.enableAll(),S.unshift(l,l.geometry,l.material,0,0,null)):x&&x.isTexture&&(c===void 0&&(c=new Tt(new Gn(2,2),new Pt({name:"BackgroundMaterial",uniforms:fr(qi.background.uniforms),vertexShader:qi.background.vertexShader,fragmentShader:qi.background.fragmentShader,side:Bi,depthTest:!1,depthWrite:!1,fog:!1,allowOverride:!1})),c.geometry.deleteAttribute("normal"),Object.defineProperty(c.material,"map",{get:function(){return this.uniforms.t2D.value}}),n.update(c)),c.material.uniforms.t2D.value=x,c.material.uniforms.backgroundIntensity.value=w.backgroundIntensity,c.material.toneMapped=rt.getTransfer(x.colorSpace)!==At,x.matrixAutoUpdate===!0&&x.updateMatrix(),c.material.uniforms.uvTransform.value.copy(x.matrix),(d!==x||f!==x.version||h!==i.toneMapping)&&(c.material.needsUpdate=!0,d=x,f=x.version,h=i.toneMapping),c.layers.enableAll(),S.unshift(c,c.geometry,c.material,0,0,null))}function M(S,w){S.getRGB(Ll,xh(i)),t.buffers.color.setClear(Ll.r,Ll.g,Ll.b,w,r)}function _(){l!==void 0&&(l.geometry.dispose(),l.material.dispose(),l=void 0),c!==void 0&&(c.geometry.dispose(),c.material.dispose(),c=void 0),p=new WeakMap,b!==null&&(b.dispose(),b=null)}return{getClearColor:function(){return s},setClearColor:function(S,w=1){s.set(S),o=w,M(s,o)},getClearAlpha:function(){return o},setClearAlpha:function(S){o=S,M(s,o)},render:m,addToRenderList:v,dispose:_}}function m3(i,e){let t=i.getParameter(i.MAX_VERTEX_ATTRIBS),n={},a=h(null),r=a,s=!1;function o(I,k,E,L,F){let z=!1,U=f(I,L,E,k);r!==U&&(r=U,l(r.object)),z=p(I,L,E,F),z&&b(I,L,E,F),F!==null&&e.update(F,i.ELEMENT_ARRAY_BUFFER),(z||s)&&(s=!1,_(I,k,E,L),F!==null&&i.bindBuffer(i.ELEMENT_ARRAY_BUFFER,e.get(F).buffer))}function c(){return i.createVertexArray()}function l(I){return i.bindVertexArray(I)}function d(I){return i.deleteVertexArray(I)}function f(I,k,E,L){let F=L.wireframe===!0,z=n[k.id];z===void 0&&(z={},n[k.id]=z);let U=I.isInstancedMesh===!0?I.id:0,V=z[U];V===void 0&&(V={},z[U]=V);let G=V[E.id];G===void 0&&(G={},V[E.id]=G);let q=G[F];return q===void 0&&(q=h(c()),G[F]=q),q}function h(I){let k=[],E=[],L=[];for(let F=0;F<t;F++)k[F]=0,E[F]=0,L[F]=0;return{geometry:null,program:null,wireframe:!1,newAttributes:k,enabledAttributes:E,attributeDivisors:L,object:I,attributes:{},index:null}}function p(I,k,E,L){let F=r.attributes,z=k.attributes,U=0,V=E.getAttributes();for(let G in V)if(V[G].location>=0){let te=F[G],ie=z[G];if(ie===void 0&&(G==="instanceMatrix"&&I.instanceMatrix&&(ie=I.instanceMatrix),G==="instanceColor"&&I.instanceColor&&(ie=I.instanceColor)),te===void 0||te.attribute!==ie||ie&&te.data!==ie.data)return!0;U++}return r.attributesNum!==U||r.index!==L}function b(I,k,E,L){let F={},z=k.attributes,U=0,V=E.getAttributes();for(let G in V)if(V[G].location>=0){let te=z[G];te===void 0&&(G==="instanceMatrix"&&I.instanceMatrix&&(te=I.instanceMatrix),G==="instanceColor"&&I.instanceColor&&(te=I.instanceColor));let ie={};ie.attribute=te,te&&te.data&&(ie.data=te.data),F[G]=ie,U++}r.attributes=F,r.attributesNum=U,r.index=L}function g(){let I=r.newAttributes;for(let k=0,E=I.length;k<E;k++)I[k]=0}function u(I){m(I,0)}function m(I,k){let E=r.newAttributes,L=r.enabledAttributes,F=r.attributeDivisors;E[I]=1,L[I]===0&&(i.enableVertexAttribArray(I),L[I]=1),F[I]!==k&&(i.vertexAttribDivisor(I,k),F[I]=k)}function v(){let I=r.newAttributes,k=r.enabledAttributes;for(let E=0,L=k.length;E<L;E++)k[E]!==I[E]&&(i.disableVertexAttribArray(E),k[E]=0)}function M(I,k,E,L,F,z,U){U===!0?i.vertexAttribIPointer(I,k,E,F,z):i.vertexAttribPointer(I,k,E,L,F,z)}function _(I,k,E,L){g();let F=L.attributes,z=E.getAttributes(),U=k.defaultAttributeValues;for(let V in z){let G=z[V];if(G.location>=0){let q=F[V];if(q===void 0&&(V==="instanceMatrix"&&I.instanceMatrix&&(q=I.instanceMatrix),V==="instanceColor"&&I.instanceColor&&(q=I.instanceColor)),q!==void 0){let te=q.normalized,ie=q.itemSize,Le=e.get(q);if(Le===void 0)continue;let K=Le.buffer,ce=Le.type,he=Le.bytesPerElement,Ee=ce===i.INT||ce===i.UNSIGNED_INT||q.gpuType===Jc;if(q.isInterleavedBufferAttribute){let le=q.data,Te=le.isInterleavedBuffer===!0?le.stride:le.itemSize,ht=q.offset;if(le.isInstancedInterleavedBuffer||le.isInstancedBufferAttribute){for(let re=0;re<G.locationSize;re++)m(G.location+re,le.meshPerAttribute);I.isInstancedMesh!==!0&&L._maxInstanceCount===void 0&&(L._maxInstanceCount=le.meshPerAttribute*le.count)}else for(let re=0;re<G.locationSize;re++)u(G.location+re);i.bindBuffer(i.ARRAY_BUFFER,K);for(let re=0;re<G.locationSize;re++)M(G.location+re,ie/G.locationSize,ce,te,Te*he,(ht+ie/G.locationSize*re)*he,Ee)}else{if(q.isInstancedBufferAttribute){for(let le=0;le<G.locationSize;le++)m(G.location+le,q.meshPerAttribute);I.isInstancedMesh!==!0&&L._maxInstanceCount===void 0&&(L._maxInstanceCount=q.meshPerAttribute*q.count)}else for(let le=0;le<G.locationSize;le++)u(G.location+le);i.bindBuffer(i.ARRAY_BUFFER,K);for(let le=0;le<G.locationSize;le++)M(G.location+le,ie/G.locationSize,ce,te,ie*he,ie/G.locationSize*le*he,Ee)}}else if(U!==void 0){let te=U[V];if(te!==void 0)switch(te.length){case 2:i.vertexAttrib2fv(G.location,te);break;case 3:i.vertexAttrib3fv(G.location,te);break;case 4:i.vertexAttrib4fv(G.location,te);break;default:i.vertexAttrib1fv(G.location,te)}}}}v()}function S(){A();for(let I in n){let k=n[I];for(let E in k){let L=k[E];for(let F in L){let z=L[F];for(let U in z)d(z[U].object),delete z[U];delete L[F]}}delete n[I]}}function w(I){if(n[I.id]===void 0)return;let k=n[I.id];for(let E in k){let L=k[E];for(let F in L){let z=L[F];for(let U in z)d(z[U].object),delete z[U];delete L[F]}}delete n[I.id]}function x(I){for(let k in n){let E=n[k];for(let L in E){let F=E[L];if(F[I.id]===void 0)continue;let z=F[I.id];for(let U in z)d(z[U].object),delete z[U];delete F[I.id]}}}function y(I){for(let k in n){let E=n[k],L=I.isInstancedMesh===!0?I.id:0,F=E[L];if(F!==void 0){for(let z in F){let U=F[z];for(let V in U)d(U[V].object),delete U[V];delete F[z]}delete E[L],Object.keys(E).length===0&&delete n[k]}}}function A(){T(),s=!0,r!==a&&(r=a,l(r.object))}function T(){a.geometry=null,a.program=null,a.wireframe=!1}return{setup:o,reset:A,resetDefaultState:T,dispose:S,releaseStatesOfGeometry:w,releaseStatesOfObject:y,releaseStatesOfProgram:x,initAttributes:g,enableAttribute:u,disableUnusedAttributes:v}}function b3(i,e,t){let n;function a(c){n=c}function r(c,l){i.drawArrays(n,c,l),t.update(l,n,1)}function s(c,l,d){d!==0&&(i.drawArraysInstanced(n,c,l,d),t.update(l,n,d))}function o(c,l,d){if(d===0)return;e.get("WEBGL_multi_draw").multiDrawArraysWEBGL(n,c,0,l,0,d);let h=0;for(let p=0;p<d;p++)h+=l[p];t.update(h,n,1)}this.setMode=a,this.render=r,this.renderInstances=s,this.renderMultiDraw=o}function g3(i,e,t,n){let a;function r(){if(a!==void 0)return a;if(e.has("EXT_texture_filter_anisotropic")===!0){let x=e.get("EXT_texture_filter_anisotropic");a=i.getParameter(x.MAX_TEXTURE_MAX_ANISOTROPY_EXT)}else a=0;return a}function s(x){return!(x!==oi&&n.convert(x)!==i.getParameter(i.IMPLEMENTATION_COLOR_READ_FORMAT))}function o(x){let y=x===wn&&(e.has("EXT_color_buffer_half_float")||e.has("EXT_color_buffer_float"));return!(x!==Pn&&x!==Wn&&!y&&n.convert(x)!==i.getParameter(i.IMPLEMENTATION_COLOR_READ_TYPE))}function c(x){if(x==="highp"){if(i.getShaderPrecisionFormat(i.VERTEX_SHADER,i.HIGH_FLOAT).precision>0&&i.getShaderPrecisionFormat(i.FRAGMENT_SHADER,i.HIGH_FLOAT).precision>0)return"highp";x="mediump"}return x==="mediump"&&i.getShaderPrecisionFormat(i.VERTEX_SHADER,i.MEDIUM_FLOAT).precision>0&&i.getShaderPrecisionFormat(i.FRAGMENT_SHADER,i.MEDIUM_FLOAT).precision>0?"mediump":"lowp"}let l=t.precision!==void 0?t.precision:"highp",d=c(l);d!==l&&(Oe("WebGLRenderer:",l,"not supported, using",d,"instead."),l=d);let f=t.reversedDepthBuffer===!0&&e.has("EXT_clip_control"),h=t.logarithmicDepthBuffer===!0&&f===!1;t.reversedDepthBuffer===!0&&f===!1&&Oe("WebGLRenderer: Unable to use reversed depth buffer due to missing EXT_clip_control extension. Fallback to default depth buffer."),t.logarithmicDepthBuffer===!0&&f===!0&&Oe("WebGLRenderer: Logarithmic depth buffer is ignored when reversed depth buffer is enabled.");let p=i.getParameter(i.MAX_TEXTURE_IMAGE_UNITS),b=i.getParameter(i.MAX_VERTEX_TEXTURE_IMAGE_UNITS),g=i.getParameter(i.MAX_TEXTURE_SIZE),u=i.getParameter(i.MAX_CUBE_MAP_TEXTURE_SIZE),m=i.getParameter(i.MAX_VERTEX_ATTRIBS),v=i.getParameter(i.MAX_VERTEX_UNIFORM_VECTORS),M=i.getParameter(i.MAX_VARYING_VECTORS),_=i.getParameter(i.MAX_FRAGMENT_UNIFORM_VECTORS),S=i.getParameter(i.MAX_SAMPLES),w=i.getParameter(i.SAMPLES);return{isWebGL2:!0,getMaxAnisotropy:r,getMaxPrecision:c,textureFormatReadable:s,textureTypeReadable:o,precision:l,logarithmicDepthBuffer:h,reversedDepthBuffer:f,maxTextures:p,maxVertexTextures:b,maxTextureSize:g,maxCubemapSize:u,maxAttributes:m,maxVertexUniforms:v,maxVaryings:M,maxFragmentUniforms:_,maxSamples:S,samples:w}}function x3(i){let e=this,t=null,n=0,a=!1,r=!1,s=new yi,o=new Xe,c={value:null,needsUpdate:!1};this.uniform=c,this.numPlanes=0,this.numIntersection=0,this.init=function(f,h){let p=f.length!==0||h||n!==0||a;return a=h,n=f.length,p},this.beginShadows=function(){r=!0,d(null)},this.endShadows=function(){r=!1},this.setGlobalState=function(f,h){t=d(f,h,0)},this.setState=function(f,h,p){let b=f.clippingPlanes,g=f.clipIntersection,u=f.clipShadows,m=i.get(f);if(!a||b===null||b.length===0||r&&!u)r?d(null):l();else{let v=r?0:n,M=v*4,_=m.clippingState||null;c.value=_,_=d(b,h,M,p);for(let S=0;S!==M;++S)_[S]=t[S];m.clippingState=_,this.numIntersection=g?this.numPlanes:0,this.numPlanes+=v}};function l(){c.value!==t&&(c.value=t,c.needsUpdate=n>0),e.numPlanes=n,e.numIntersection=0}function d(f,h,p,b){let g=f!==null?f.length:0,u=null;if(g!==0){if(u=c.value,b!==!0||u===null){let m=p+g*4,v=h.matrixWorldInverse;o.getNormalMatrix(v),(u===null||u.length<m)&&(u=new Float32Array(m));for(let M=0,_=p;M!==g;++M,_+=4)s.copy(f[M]).applyMatrix4(v,o),s.normal.toArray(u,_),u[_+3]=s.constant}c.value=u,c.needsUpdate=!0}return e.numPlanes=g,e.numIntersection=0,u}}var wp=256,v3=3,y3=20,Vp=256,jp=16,_3=3,M3=new N,w3=new Pe,Ul=class i{constructor(e){this._renderer=e,this._cubeSize=0,this._sourceTarget=null,this._cubeMapGenerator=new Fl(e,"PMREM"),this._blurMaterial=null,this._ggxMaterial=null,this._integrationMaterial=null}fromScene(e,t=0,n=.1,a=100,r={}){let{size:s=256,position:o=M3}=r,c=this._renderer;this._setSize(s);let l=this._allocateTarget(),d=this._getSourceTarget(!0);t>0&&(d.texture.mipmapsAutoUpdate=!1);let f=c.autoClear,h=c.autoClearColor,p=c.autoClearDepth,b=c.autoClearStencil,g=e.background;c.autoClear=!0,c.autoClearColor=!0,c.autoClearDepth=!0,c.autoClearStencil=!0,g===null&&(e.background=c.getClearColor(w3));let u=new Na(n,a,d);return u.position.copy(o),u.update(c,e),c.autoClear=f,c.autoClearColor=h,c.autoClearDepth=p,c.autoClearStencil=b,e.background=g,t>0&&(d.texture.mipmapsAutoUpdate=!0,this._blur(l,t)),this._applyPMREM(l),l}fromEquirectangular(e,t=null){return this._fromTexture(e,t)}fromCubemap(e,t=null){return this._fromTexture(e,t)}compileCubemapShader(){this._cubeMapGenerator.compileCubemapShader()}compileEquirectangularShader(){this._cubeMapGenerator.compileEquirectangularShader()}dispose(){this._sourceTarget!==null&&this._sourceTarget.dispose(),this._blurMaterial!==null&&this._blurMaterial.dispose(),this._ggxMaterial!==null&&this._ggxMaterial.dispose(),this._integrationMaterial!==null&&this._integrationMaterial.dispose(),this._cubeMapGenerator.dispose()}static lodToRoughness(e,t){return t>0?1-Math.sqrt(1-e/t):0}_setSize(e){this._cubeSize=Math.max(wp,Eo(e))}_fromTexture(e,t){e.mapping===ga||e.mapping===Ua?this._setSize(e.image.length===0?wp:e.image[0].width||e.image[0].image.width):this._setSize(e.image.width/4);let n=t||this._allocateTarget();return this._cubeMapGenerator.fromTexture(e,this._getSourceTarget()),this._applyPMREM(n),n}_allocateTarget(){let e=this._cubeSize,t=Nl(e,!1,!1),n=Math.log2(e)-v3;for(let a=0;a<=n;a++)t.texture.mipmaps.push({width:e>>a,height:e>>a});return t.texture.name="PMREM",t.texture.isPMREMTexture=!0,t}_getSourceTarget(e=!1){let t=this._cubeSize,n=this._sourceTarget;return(n===null||n.width!==t||e&&n.depthBuffer===!1)&&(n!==null&&n.dispose(),this._sourceTarget=Nl(t,!0,e)),this._sourceTarget}_applyPMREM(e){this._ggxMaterial===null&&(this._ggxMaterial=S3(),this._integrationMaterial=A3());let t=this._cubeSize,n=e.texture.mipmaps.length-1,a=this._ggxMaterial.uniforms;a.envMap.value=this._sourceTarget.texture;let r=this._integrationMaterial.uniforms;r.envMap.value=this._sourceTarget.texture,r.sourceLod.value=Math.log2(t/jp);for(let s=0;s<=n;s++){let o=i.lodToRoughness(s,n);if(s>n-_3)r.roughness.value=o,this._cubeMapGenerator.render(e,s,this._integrationMaterial);else{let c=o>0?Math.log2(t)+.5*Math.log2(6/(Vp*Math.pow(o,4)))+.5:0;a.roughness.value=o,a.lodBias.value=c,this._cubeMapGenerator.render(e,s,this._ggxMaterial)}}}_blur(e,t){this._blurMaterial===null&&(this._blurMaterial=T3());let n=this._blurMaterial,a=n.uniforms,r=this._sourceTarget;a.sigma.value=Math.min(t,Math.PI)/Math.SQRT2,a.envMap.value=r.texture,this._cubeMapGenerator.render(e,0,n),a.envMap.value=e.texture,this._cubeMapGenerator.render(r,0,n)}};function S3(){return bs("PMREMGGXConvolution",{envMap:{value:null},roughness:{value:0},lodBias:{value:0}},`

		#define GGX_SAMPLES ${Vp}u

		varying vec3 vWorldDirection;

		uniform samplerCube envMap;
		uniform float roughness;
		uniform float lodBias;

		#include <common>

		// Van der Corput radical inverse
		float radicalInverse_VdC( uint bits ) {

			bits = ( bits << 16u ) | ( bits >> 16u );
			bits = ( ( bits & 0x55555555u ) << 1u ) | ( ( bits & 0xAAAAAAAAu ) >> 1u );
			bits = ( ( bits & 0x33333333u ) << 2u ) | ( ( bits & 0xCCCCCCCCu ) >> 2u );
			bits = ( ( bits & 0x0F0F0F0Fu ) << 4u ) | ( ( bits & 0xF0F0F0F0u ) >> 4u );
			bits = ( ( bits & 0x00FF00FFu ) << 8u ) | ( ( bits & 0xFF00FF00u ) >> 8u );
			return float( bits ) * 2.3283064365386963e-10; // / 0x100000000

		}

		// Hammersley sequence
		vec2 hammersley( uint i, uint N ) {

			return vec2( float( i ) / float( N ), radicalInverse_VdC( i ) );

		}

		void main() {

			vec3 N = normalize( vWorldDirection );

			// For very low roughness, just sample the environment directly
			if ( roughness < 0.001 ) {

				gl_FragColor = vec4( textureLod( envMap, N, 0.0 ).rgb, 1.0 );
				return;

			}

			float alpha = roughness * roughness;
			float alpha2 = alpha * alpha;

			// Tangent space basis for VNDF sampling
			vec3 up = abs( N.z ) < 0.999 ? vec3( 0.0, 0.0, 1.0 ) : vec3( 1.0, 0.0, 0.0 );
			vec3 tangent = normalize( cross( up, N ) );
			vec3 bitangent = cross( N, tangent );

			vec3 prefilteredColor = vec3( 0.0 );
			float totalWeight = 0.0;

			for ( uint i = 0u; i < GGX_SAMPLES; i ++ ) {

				vec2 Xi = hammersley( i, GGX_SAMPLES );

				// With V = N, sample the reflected direction directly.
				float invQ = 1.0 / ( 1.0 - Xi.x + alpha2 * Xi.x );
				float NdotL = ( 1.0 - Xi.x - alpha2 * Xi.x ) * invQ;

				if ( NdotL > 0.0 ) {

					float phi = 2.0 * PI * Xi.y;
					float sinTheta = 2.0 * alpha * sqrt( Xi.x * ( 1.0 - Xi.x ) ) * invQ;
					vec3 L = N * NdotL + ( tangent * cos( phi ) + bitangent * sin( phi ) ) * sinTheta;

					// Match the source mip to the sample's solid angle. The terms
					// independent of the sample are precomputed in lodBias.
					float d = alpha2 * invQ;
					float lod = max( log2( d ) + lodBias, 0.0 );

					// Weight by NdotL for the split-sum approximation
					prefilteredColor += textureLod( envMap, L, lod ).rgb * NdotL;
					totalWeight += NdotL;

				}

			}

			gl_FragColor = vec4( prefilteredColor / totalWeight, 1.0 );

		}
	`)}function A3(){return bs("PMREMGGXIntegration",{envMap:{value:null},roughness:{value:0},sourceLod:{value:0},sourceSize:{value:jp}},`

		varying vec3 vWorldDirection;

		uniform samplerCube envMap;
		uniform float roughness;
		uniform float sourceLod;
		uniform int sourceSize;

		void main() {

			vec3 N = normalize( vWorldDirection );

			float alpha = roughness * roughness;
			float alpha2 = alpha * alpha;

			float texelSize = 2.0 / float( sourceSize );

			vec3 prefilteredColor = vec3( 0.0 );
			float totalWeight = 0.0;

			// Pair opposite texels: only the one in N's hemisphere contributes.
			for ( int face = 0; face < 3; face ++ ) {

				for ( int y = 0; y < sourceSize; y ++ ) {

					for ( int x = 0; x < sourceSize; x ++ ) {

						vec2 uv = ( vec2( x, y ) + 0.5 ) * texelSize - 1.0;
						vec3 texelDirection = face == 0 ? vec3( 1.0, uv ) : ( face == 1 ? vec3( uv.x, 1.0, uv.y ) : vec3( uv, 1.0 ) );

						float invDistance = inversesqrt( 1.0 + dot( uv, uv ) );
						float NdotL = dot( N, texelDirection );
						texelDirection *= NdotL < 0.0 ? - 1.0 : 1.0;
						NdotL = abs( NdotL ) * invDistance;

						// With V = N, NdotH squared is ( 1 + NdotL ) / 2. Common factors
						// in the GGX distribution and texel solid angle cancel when normalized.
						float d = 1.0 + alpha2 + ( alpha2 - 1.0 ) * NdotL;
						float weight = NdotL * invDistance * invDistance * invDistance / ( d * d );

						prefilteredColor += textureLod( envMap, texelDirection, sourceLod ).rgb * weight;
						totalWeight += weight;

					}

				}

			}

			gl_FragColor = vec4( prefilteredColor / totalWeight, 1.0 );

		}
	`)}function T3(){return bs("PMREMSphericalGaussianBlur",{envMap:{value:null},sigma:{value:0}},`

		#define SAMPLES ${y3}
		#define GOLDEN_ANGLE 2.39996322973

		varying vec3 vWorldDirection;

		uniform samplerCube envMap;
		uniform float sigma;

		#include <common>

		void main() {

			vec3 outputDirection = normalize( vWorldDirection );

			vec3 up = abs( outputDirection.z ) < 0.999 ? vec3( 0.0, 0.0, 1.0 ) : vec3( 1.0, 0.0, 0.0 );
			vec3 tangent = normalize( cross( up, outputDirection ) );
			vec3 bitangent = cross( outputDirection, tangent );

			// Truncate the kernel at three standard deviations or at the antipode.
			float thetaMax = min( 3.0 * sigma, PI );
			float truncation = 1.0 - exp( - 0.5 * thetaMax * thetaMax / ( sigma * sigma ) );

			vec3 accumColor = vec3( 0.0 );
			float accumWeight = 0.0;

			for ( int i = 0; i < SAMPLES; i ++ ) {

				// Stratified inverse-CDF sampling of the Gaussian, placed on a golden-angle spiral.
				float stratum = ( float( i ) + 0.5 ) / float( SAMPLES );
				float theta = sigma * sqrt( - 2.0 * log( 1.0 - stratum * truncation ) );
				float phi = float( i ) * GOLDEN_ANGLE;

				vec3 offset = cos( phi ) * tangent + sin( phi ) * bitangent;
				vec3 sampleDirection = cos( theta ) * outputDirection + sin( theta ) * offset;

				// Correct the planar sample density to solid angle.
				float weight = sin( theta ) / theta;

				accumColor += weight * textureLod( envMap, sampleDirection, 0.0 ).rgb;
				accumWeight += weight;

			}

			gl_FragColor = vec4( accumColor / accumWeight, 1.0 );

		}
	`)}function E3(i){let e=new WeakMap,t=new WeakMap,n=null;function a(h,p=!1){return h==null?null:p?s(h):r(h)}function r(h){if(h&&h.isTexture){let p=h.mapping;if(p===Oa||p===xo)if(e.has(h)){let b=e.get(h).texture;return o(b,h.mapping)}else{let b=h.image;if(b&&b.height>0){let g=new ur(b.height);return g.fromEquirectangularTexture(i,h),e.set(h,g),h.addEventListener("dispose",l),o(g.texture,h.mapping)}else return null}}return h}function s(h){if(h&&h.isTexture&&h.isPMREMTexture!==!0){let p=h.mapping,b=p===Oa||p===xo,g=p===ga||p===Ua;if(b||g){let u=t.get(h),m=u!==void 0?u.texture.pmremVersion:0;if(h.isRenderTargetTexture&&h.pmremVersion!==m)return n===null&&(n=new Ul(i)),u=b?n.fromEquirectangular(h,u):n.fromCubemap(h,u),u.texture.pmremVersion=h.pmremVersion,t.set(h,u),u.texture;if(u!==void 0)return u.texture;{let v=h.image;return b&&v&&v.height>0||g&&v&&c(v)?(n===null&&(n=new Ul(i)),u=b?n.fromEquirectangular(h):n.fromCubemap(h),u.texture.pmremVersion=h.pmremVersion,t.set(h,u),h.addEventListener("dispose",d),u.texture):null}}}return h}function o(h,p){return p===Oa?h.mapping=ga:p===xo&&(h.mapping=Ua),h}function c(h){let p=0,b=6;for(let g=0;g<b;g++)h[g]!==void 0&&p++;return p===b}function l(h){let p=h.target;p.removeEventListener("dispose",l);let b=e.get(p);b!==void 0&&(e.delete(p),b.dispose())}function d(h){let p=h.target;p.removeEventListener("dispose",d);let b=t.get(p);b!==void 0&&(t.delete(p),b.dispose())}function f(){e=new WeakMap,t=new WeakMap,n!==null&&(n.dispose(),n=null)}return{get:a,dispose:f}}function R3(i){let e={};function t(n){if(e[n]!==void 0)return e[n];let a=i.getExtension(n);return e[n]=a,a}return{has:function(n){return t(n)!==null},init:function(){t("EXT_color_buffer_float"),t("WEBGL_clip_cull_distance"),t("OES_texture_float_linear"),t("EXT_color_buffer_half_float"),t("WEBGL_multisampled_render_to_texture"),t("WEBGL_render_shared_exponent")},get:function(n){let a=t(n);return a===null&&ri("WebGLRenderer: "+n+" extension not supported."),a}}}function C3(i,e,t,n){let a={},r=new WeakMap,s=new FinalizationRegistry(b=>delete a[b]);function o(b){c(b.target)}function c(b){b.index!==null&&e.remove(b.index);for(let u in b.attributes)e.remove(b.attributes[u]);b.removeEventListener("dispose",o),delete a[b.id],s.unregister(b);let g=r.get(b);g&&(e.remove(g),r.delete(b)),n.releaseStatesOfGeometry(b),b.isInstancedBufferGeometry===!0&&delete b._maxInstanceCount,t.memory.geometries--}function l(b,g){return a[g.id]!==void 0||(g.addEventListener("dispose",o),a[g.id]=new WeakRef(g),s.register(g,g.id,g),t.memory.geometries++),g}function d(b){let g=b.attributes;for(let u in g)e.update(g[u],i.ARRAY_BUFFER)}function f(b){let g=b.index,u=b.attributes.position,m=0;if(u===void 0)return;let v=g!==null?g.count:u.count-1,M=u.count>=65535?ts:es,_=new M(Math.ceil(v/3)*6,1),S=_.array;if(g!==null){let x=g.array;m=g.version;for(let y=0,A=0;y<v;y+=3){let T=x[y+0],I=x[y+1],k=x[y+2];S[A++]=T,S[A++]=I,S[A++]=I,S[A++]=k,S[A++]=k,S[A++]=T}}else{m=u.version;for(let x=0,y=0;x<v;x+=3){let A=x+0,T=x+1,I=x+2;S[y++]=A,S[y++]=T,S[y++]=T,S[y++]=I,S[y++]=I,S[y++]=A}}_.version=m;let w=r.get(b);w&&e.remove(w),r.set(b,_)}function h(b){let g=r.get(b);if(g){let u=b.index;u!==null&&g.version<u.version&&f(b)}else f(b);return r.get(b)}function p(){for(let b in a){let g=a[b].deref();g!==void 0&&c(g)}}return{get:l,update:d,getWireframeAttribute:h,dispose:p}}function I3(i,e,t){let n;function a(f){n=f}let r,s;function o(f){r=f.type,s=f.bytesPerElement}function c(f,h){i.drawElements(n,h,r,f*s),t.update(h,n,1)}function l(f,h,p){p!==0&&(i.drawElementsInstanced(n,h,r,f*s,p),t.update(h,n,p))}function d(f,h,p){if(p===0)return;e.get("WEBGL_multi_draw").multiDrawElementsWEBGL(n,h,0,r,f,0,p);let g=0;for(let u=0;u<p;u++)g+=h[u];t.update(g,n,1)}this.setMode=a,this.setIndex=o,this.render=c,this.renderInstances=l,this.renderMultiDraw=d}function k3(i){let e={geometries:0,textures:0},t={frame:0,calls:0,triangles:0,points:0,lines:0};function n(r,s,o){switch(t.calls++,s){case i.TRIANGLES:t.triangles+=o*(r/3);break;case i.LINES:t.lines+=o*(r/2);break;case i.LINE_STRIP:t.lines+=o*(r-1);break;case i.LINE_LOOP:t.lines+=o*r;break;case i.POINTS:t.points+=o*r;break;default:Je("WebGLInfo: Unknown draw mode:",s);break}}function a(){t.calls=0,t.triangles=0,t.points=0,t.lines=0}return{memory:e,render:t,programs:null,autoReset:!0,reset:a,update:n}}function P3(i,e,t){let n=new WeakMap,a=new je;function r(s,o,c){let l=s.morphTargetInfluences,d=o.morphAttributes.position||o.morphAttributes.normal||o.morphAttributes.color,f=d!==void 0?d.length:0,h=n.get(o);if(h===void 0||h.count!==f){let A=function(){x.dispose(),n.delete(o),o.removeEventListener("dispose",A)};h!==void 0&&h.texture.dispose();let p=o.morphAttributes.position!==void 0,b=o.morphAttributes.normal!==void 0,g=o.morphAttributes.color!==void 0,u=o.morphAttributes.position||[],m=o.morphAttributes.normal||[],v=o.morphAttributes.color||[],M=0;p===!0&&(M=1),b===!0&&(M=2),g===!0&&(M=3);let _=o.attributes.position.count*M,S=1;_>e.maxTextureSize&&(S=Math.ceil(_/e.maxTextureSize),_=e.maxTextureSize);let w=new Float32Array(_*S*4*f),x=new Zs(w,_,S,f);x.type=Wn,x.needsUpdate=!0;let y=M*4;for(let T=0;T<f;T++){let I=u[T],k=m[T],E=v[T],L=_*S*4*T;for(let F=0;F<I.count;F++){let z=F*y;p===!0&&(a.fromBufferAttribute(I,F),w[L+z+0]=a.x,w[L+z+1]=a.y,w[L+z+2]=a.z,w[L+z+3]=0),b===!0&&(a.fromBufferAttribute(k,F),w[L+z+4]=a.x,w[L+z+5]=a.y,w[L+z+6]=a.z,w[L+z+7]=0),g===!0&&(a.fromBufferAttribute(E,F),w[L+z+8]=a.x,w[L+z+9]=a.y,w[L+z+10]=a.z,w[L+z+11]=E.itemSize===4?a.w:1)}}h={count:f,texture:x,size:new Be(_,S)},n.set(o,h),o.addEventListener("dispose",A)}if(s.isInstancedMesh===!0&&s.morphTexture!==null)c.getUniforms().setValue(i,"morphTexture",s.morphTexture,t);else{let p=0;for(let g=0;g<l.length;g++)p+=l[g];let b=o.morphTargetsRelative?1:1-p;c.getUniforms().setValue(i,"morphTargetBaseInfluence",b),c.getUniforms().setValue(i,"morphTargetInfluences",l)}c.getUniforms().setValue(i,"morphTargetsTexture",h.texture,t),c.getUniforms().setValue(i,"morphTargetsTextureSize",h.size)}return{update:r}}function L3(i,e,t,n,a){let r=new WeakMap;function s(l){let d=a.render.frame,f=l.geometry,h=e.get(l,f);if(r.get(h)!==d&&(e.update(h),r.set(h,d)),l.isInstancedMesh&&(l.hasEventListener("dispose",c)===!1&&l.addEventListener("dispose",c),r.get(l)!==d&&(t.update(l.instanceMatrix,i.ARRAY_BUFFER),l.instanceColor!==null&&t.update(l.instanceColor,i.ARRAY_BUFFER),r.set(l,d))),l.isSkinnedMesh){let p=l.skeleton;r.get(p)!==d&&(p.update(),r.set(p,d))}return h}function o(){r=new WeakMap}function c(l){let d=l.target;d.removeEventListener("dispose",c),n.releaseStatesOfObject(d),t.remove(d.instanceMatrix),d.instanceColor!==null&&t.remove(d.instanceColor)}return{update:s,dispose:o}}var D3={[Yd]:"LINEAR_TONE_MAPPING",[Zd]:"REINHARD_TONE_MAPPING",[Qd]:"CINEON_TONE_MAPPING",[go]:"ACES_FILMIC_TONE_MAPPING",[eh]:"AGX_TONE_MAPPING",[th]:"NEUTRAL_TONE_MAPPING",[$d]:"CUSTOM_TONE_MAPPING"};function F3(i,e,t,n,a,r){let s=new dn(e,t,{type:i,depthBuffer:a,stencilBuffer:r,samples:n?4:0,storeMultisampledDepthBuffer:!1,storeMultisampledStencilBuffer:!1,resolveDepthBuffer:!1,resolveStencilBuffer:!1}),o=null,c=null,l=null,d=new St;d.setAttribute("position",new en([-1,3,0,-1,-1,0,3,-1,0],3)),d.setAttribute("uv",new en([0,2,0,0,2,0],2));let f=new Uc({uniforms:{tDiffuse:{value:null}},vertexShader:`
			precision highp float;

			uniform mat4 modelViewMatrix;
			uniform mat4 projectionMatrix;

			attribute vec3 position;
			attribute vec2 uv;

			varying vec2 vUv;

			void main() {
				vUv = uv;
				gl_Position = projectionMatrix * modelViewMatrix * vec4( position, 1.0 );
			}`,fragmentShader:`
			precision highp float;

			uniform sampler2D tDiffuse;

			varying vec2 vUv;

			#include <tonemapping_pars_fragment>
			#include <colorspace_pars_fragment>

			void main() {
				gl_FragColor = texture2D( tDiffuse, vUv );

				#ifdef LINEAR_TONE_MAPPING
					gl_FragColor.rgb = LinearToneMapping( gl_FragColor.rgb );
				#elif defined( REINHARD_TONE_MAPPING )
					gl_FragColor.rgb = ReinhardToneMapping( gl_FragColor.rgb );
				#elif defined( CINEON_TONE_MAPPING )
					gl_FragColor.rgb = CineonToneMapping( gl_FragColor.rgb );
				#elif defined( ACES_FILMIC_TONE_MAPPING )
					gl_FragColor.rgb = ACESFilmicToneMapping( gl_FragColor.rgb );
				#elif defined( AGX_TONE_MAPPING )
					gl_FragColor.rgb = AgXToneMapping( gl_FragColor.rgb );
				#elif defined( NEUTRAL_TONE_MAPPING )
					gl_FragColor.rgb = NeutralToneMapping( gl_FragColor.rgb );
				#elif defined( CUSTOM_TONE_MAPPING )
					gl_FragColor.rgb = CustomToneMapping( gl_FragColor.rgb );
				#endif

				#ifdef SRGB_TRANSFER
					gl_FragColor = sRGBTransferOETF( gl_FragColor );
				#endif
			}`,depthTest:!1,depthWrite:!1}),h=new Tt(d,f),p=new _i(-1,1,1,-1,0,1),b=null,g=null,u=!1,m,v=null,M=[],_=!1,S=performance.now();this.setSize=function(w,x){s.setSize(w,x),o!==null&&o.setSize(w,x),c!==null&&c.setSize(w,x);for(let y=0;y<M.length;y++){let A=M[y];A.setSize&&A.setSize(w,x)}},this.setEffects=function(w){M=w,_=M.length>0&&M[0].isRenderPass===!0;let x=s.width,y=s.height;M.length>0&&o===null&&(o=new dn(x,y,{type:wn,depthBuffer:!1,stencilBuffer:!1}),c=new dn(x,y,{type:wn,depthBuffer:!1,stencilBuffer:!1}));let A=a===!0&&M.some(T=>T.needsDepthTexture===!0);A!==(s.depthTexture!==null)&&(A===!0&&l===null&&(l=new $n(x,y),r===!0&&(l.format=Hi,l.type=hr)),s.dispose(),s.depthTexture=A?l:null,s.resolveDepthBuffer=A,s.storeMultisampledDepthBuffer=A);for(let T=0;T<M.length;T++){let I=M[T];I.setSize&&I.setSize(x,y),A&&I.needsDepthTexture===!0&&I.setDepthTexture&&I.setDepthTexture(l)}},this.begin=function(w,x){if(u||w.toneMapping===zi&&M.length===0)return!1;if(v=x,x!==null){let y=x.width,A=x.height;(s.width!==y||s.height!==A)&&this.setSize(y,A)}return _===!1&&w.setRenderTarget(s),m=w.toneMapping,w.toneMapping=zi,!0},this.hasRenderPass=function(){return _},this.end=function(w){w.toneMapping=m,u=!0;let x=performance.now(),y=(x-S)/1e3;S=x;let A=s,T=o;for(let I=0;I<M.length;I++){let k=M[I];k.enabled!==!1&&(k.render(w,T,A,y),k.needsSwap!==!1&&(A=T,T=T===o?c:o))}if(b!==w.outputColorSpace||g!==w.toneMapping){b=w.outputColorSpace,g=w.toneMapping,f.defines={},rt.getTransfer(b)===At&&(f.defines.SRGB_TRANSFER="");let I=D3[g];I&&(f.defines[I]=""),f.needsUpdate=!0}f.uniforms.tDiffuse.value=A.texture,w.setRenderTarget(v),w.render(h,p),v=null,u=!1},this.isCompositing=function(){return u},this.dispose=function(){s.dispose(),o!==null&&o.dispose(),c!==null&&c.dispose(),l!==null&&l.dispose(),d.dispose(),f.dispose()}}var Wp=new ln,qp=new $n(1,1),Xp=new so(1),Kp=new Zs,Jp=new Lc,Yp=new ro,Sp=[],Ap=[],Tp=new Float32Array(16),Ep=new Float32Array(9),Rp=new Float32Array(4);function gs(i,e,t){let n=i[0];if(n<=0||n>0)return i;let a=e*t,r=Sp[a];if(r===void 0&&(r=new Float32Array(a),Sp[a]=r),e!==0){n.toArray(r,0);for(let s=1,o=0;s!==e;++s)o+=t,i[s].toArray(r,o)}return r}function hn(i,e){if(i.length!==e.length)return!1;for(let t=0,n=i.length;t<n;t++)if(i[t]!==e[t])return!1;return!0}function fn(i,e){for(let t=0,n=e.length;t<n;t++)i[t]=e[t]}function Bl(i,e){let t=Ap[e];t===void 0&&(t=new Int32Array(e),Ap[e]=t);for(let n=0;n!==e;++n)t[n]=i.allocateTextureUnit();return t}function N3(i,e){let t=this.cache;t[0]!==e&&(i.uniform1f(this.addr,e),t[0]=e)}function U3(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y)&&(i.uniform2f(this.addr,e.x,e.y),t[0]=e.x,t[1]=e.y);else{if(hn(t,e))return;i.uniform2fv(this.addr,e),fn(t,e)}}function O3(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z)&&(i.uniform3f(this.addr,e.x,e.y,e.z),t[0]=e.x,t[1]=e.y,t[2]=e.z);else if(e.r!==void 0)(t[0]!==e.r||t[1]!==e.g||t[2]!==e.b)&&(i.uniform3f(this.addr,e.r,e.g,e.b),t[0]=e.r,t[1]=e.g,t[2]=e.b);else{if(hn(t,e))return;i.uniform3fv(this.addr,e),fn(t,e)}}function B3(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z||t[3]!==e.w)&&(i.uniform4f(this.addr,e.x,e.y,e.z,e.w),t[0]=e.x,t[1]=e.y,t[2]=e.z,t[3]=e.w);else{if(hn(t,e))return;i.uniform4fv(this.addr,e),fn(t,e)}}function z3(i,e){let t=this.cache,n=e.elements;if(n===void 0){if(hn(t,e))return;i.uniformMatrix2fv(this.addr,!1,e),fn(t,e)}else{if(hn(t,n))return;Rp.set(n),i.uniformMatrix2fv(this.addr,!1,Rp),fn(t,n)}}function H3(i,e){let t=this.cache,n=e.elements;if(n===void 0){if(hn(t,e))return;i.uniformMatrix3fv(this.addr,!1,e),fn(t,e)}else{if(hn(t,n))return;Ep.set(n),i.uniformMatrix3fv(this.addr,!1,Ep),fn(t,n)}}function G3(i,e){let t=this.cache,n=e.elements;if(n===void 0){if(hn(t,e))return;i.uniformMatrix4fv(this.addr,!1,e),fn(t,e)}else{if(hn(t,n))return;Tp.set(n),i.uniformMatrix4fv(this.addr,!1,Tp),fn(t,n)}}function V3(i,e){let t=this.cache;e=Number(e),t[0]!==e&&(i.uniform1i(this.addr,e),t[0]=e)}function j3(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y)&&(i.uniform2i(this.addr,e.x,e.y),t[0]=e.x,t[1]=e.y);else{if(hn(t,e))return;i.uniform2iv(this.addr,e),fn(t,e)}}function W3(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z)&&(i.uniform3i(this.addr,e.x,e.y,e.z),t[0]=e.x,t[1]=e.y,t[2]=e.z);else{if(hn(t,e))return;i.uniform3iv(this.addr,e),fn(t,e)}}function q3(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z||t[3]!==e.w)&&(i.uniform4i(this.addr,e.x,e.y,e.z,e.w),t[0]=e.x,t[1]=e.y,t[2]=e.z,t[3]=e.w);else{if(hn(t,e))return;i.uniform4iv(this.addr,e),fn(t,e)}}function X3(i,e){let t=this.cache;t[0]!==e&&(i.uniform1ui(this.addr,e),t[0]=e)}function K3(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y)&&(i.uniform2ui(this.addr,e.x,e.y),t[0]=e.x,t[1]=e.y);else{if(hn(t,e))return;i.uniform2uiv(this.addr,e),fn(t,e)}}function J3(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z)&&(i.uniform3ui(this.addr,e.x,e.y,e.z),t[0]=e.x,t[1]=e.y,t[2]=e.z);else{if(hn(t,e))return;i.uniform3uiv(this.addr,e),fn(t,e)}}function Y3(i,e){let t=this.cache;if(e.x!==void 0)(t[0]!==e.x||t[1]!==e.y||t[2]!==e.z||t[3]!==e.w)&&(i.uniform4ui(this.addr,e.x,e.y,e.z,e.w),t[0]=e.x,t[1]=e.y,t[2]=e.z,t[3]=e.w);else{if(hn(t,e))return;i.uniform4uiv(this.addr,e),fn(t,e)}}function zl(i){return i.version===0&&(i.compareFunction=fh,i.needsUpdate=!0),i}function Z3(i,e,t){let n=this.cache,a=t.allocateTextureUnit();n[0]!==a&&(i.uniform1i(this.addr,a),n[0]=a);let r;this.type===i.SAMPLER_2D_SHADOW?r=zl(qp):r=Wp,t.setTexture2D(e||r,a)}function Q3(i,e,t){let n=this.cache,a=t.allocateTextureUnit();n[0]!==a&&(i.uniform1i(this.addr,a),n[0]=a),t.setTexture3D(e||Jp,a)}function $3(i,e,t){let n=this.cache,a=t.allocateTextureUnit();n[0]!==a&&(i.uniform1i(this.addr,a),n[0]=a);let r;this.type===i.SAMPLER_CUBE_SHADOW?r=zl(Xp):r=Yp,t.setTextureCube(e||r,a)}function e2(i,e,t){let n=this.cache,a=t.allocateTextureUnit();n[0]!==a&&(i.uniform1i(this.addr,a),n[0]=a),t.setTexture2DArray(e||Kp,a)}function t2(i){switch(i){case 5126:return N3;case 35664:return U3;case 35665:return O3;case 35666:return B3;case 35674:return z3;case 35675:return H3;case 35676:return G3;case 5124:case 35670:return V3;case 35667:case 35671:return j3;case 35668:case 35672:return W3;case 35669:case 35673:return q3;case 5125:return X3;case 36294:return K3;case 36295:return J3;case 36296:return Y3;case 35678:case 36198:case 36298:case 36306:case 35682:return Z3;case 35679:case 36299:case 36307:return Q3;case 35680:case 36300:case 36308:case 36293:return $3;case 36289:case 36303:case 36311:case 36292:return e2}}function n2(i,e){i.uniform1fv(this.addr,e)}function i2(i,e){let t=gs(e,this.size,2);i.uniform2fv(this.addr,t)}function a2(i,e){let t=gs(e,this.size,3);i.uniform3fv(this.addr,t)}function r2(i,e){let t=gs(e,this.size,4);i.uniform4fv(this.addr,t)}function s2(i,e){let t=gs(e,this.size,4);i.uniformMatrix2fv(this.addr,!1,t)}function o2(i,e){let t=gs(e,this.size,9);i.uniformMatrix3fv(this.addr,!1,t)}function c2(i,e){let t=gs(e,this.size,16);i.uniformMatrix4fv(this.addr,!1,t)}function l2(i,e){i.uniform1iv(this.addr,e)}function d2(i,e){i.uniform2iv(this.addr,e)}function h2(i,e){i.uniform3iv(this.addr,e)}function f2(i,e){i.uniform4iv(this.addr,e)}function u2(i,e){i.uniform1uiv(this.addr,e)}function p2(i,e){i.uniform2uiv(this.addr,e)}function m2(i,e){i.uniform3uiv(this.addr,e)}function b2(i,e){i.uniform4uiv(this.addr,e)}function g2(i,e,t){let n=this.cache,a=e.length,r=Bl(t,a);hn(n,r)||(i.uniform1iv(this.addr,r),fn(n,r));let s;this.type===i.SAMPLER_2D_SHADOW?s=zl(qp):s=Wp;for(let o=0;o!==a;++o)t.setTexture2D(e[o]||s,r[o])}function x2(i,e,t){let n=this.cache,a=e.length,r=Bl(t,a);hn(n,r)||(i.uniform1iv(this.addr,r),fn(n,r));for(let s=0;s!==a;++s)t.setTexture3D(e[s]||Jp,r[s])}function v2(i,e,t){let n=this.cache,a=e.length,r=Bl(t,a);hn(n,r)||(i.uniform1iv(this.addr,r),fn(n,r));let s;this.type===i.SAMPLER_CUBE_SHADOW?s=zl(Xp):s=Yp;for(let o=0;o!==a;++o)t.setTextureCube(e[o]||s,r[o])}function y2(i,e,t){let n=this.cache,a=e.length,r=Bl(t,a);hn(n,r)||(i.uniform1iv(this.addr,r),fn(n,r));for(let s=0;s!==a;++s)t.setTexture2DArray(e[s]||Kp,r[s])}function _2(i){switch(i){case 5126:return n2;case 35664:return i2;case 35665:return a2;case 35666:return r2;case 35674:return s2;case 35675:return o2;case 35676:return c2;case 5124:case 35670:return l2;case 35667:case 35671:return d2;case 35668:case 35672:return h2;case 35669:case 35673:return f2;case 5125:return u2;case 36294:return p2;case 36295:return m2;case 36296:return b2;case 35678:case 36198:case 36298:case 36306:case 35682:return g2;case 35679:case 36299:case 36307:return x2;case 35680:case 36300:case 36308:case 36293:return v2;case 36289:case 36303:case 36311:case 36292:return y2}}var Ah=class{constructor(e,t,n){this.id=e,this.addr=n,this.cache=[],this.type=t.type,this.setValue=t2(t.type)}},Th=class{constructor(e,t,n){this.id=e,this.addr=n,this.cache=[],this.type=t.type,this.size=t.size,this.setValue=_2(t.type)}},Eh=class{constructor(e){this.id=e,this.seq=[],this.map={}}setValue(e,t,n){let a=this.seq;for(let r=0,s=a.length;r!==s;++r){let o=a[r];o.setValue(e,t[o.id],n)}}},Mh=/(\w+)(\])?(\[|\.)?/g;function Cp(i,e){i.seq.push(e),i.map[e.id]=e}function M2(i,e,t){let n=i.name,a=n.length;for(Mh.lastIndex=0;;){let r=Mh.exec(n),s=Mh.lastIndex,o=r[1],c=r[2]==="]",l=r[3];if(c&&(o=o|0),l===void 0||l==="["&&s+2===a){Cp(t,l===void 0?new Ah(o,i,e):new Th(o,i,e));break}else{let f=t.map[o];f===void 0&&(f=new Eh(o),Cp(t,f)),t=f}}}var ms=class{constructor(e,t){this.seq=[],this.map={};let n=e.getProgramParameter(t,e.ACTIVE_UNIFORMS);for(let s=0;s<n;++s){let o=e.getActiveUniform(t,s),c=e.getUniformLocation(t,o.name);M2(o,c,this)}let a=[],r=[];for(let s of this.seq)s.type===e.SAMPLER_2D_SHADOW||s.type===e.SAMPLER_CUBE_SHADOW||s.type===e.SAMPLER_2D_ARRAY_SHADOW?a.push(s):r.push(s);a.length>0&&(this.seq=a.concat(r))}setValue(e,t,n,a){let r=this.map[t];r!==void 0&&r.setValue(e,n,a)}setOptional(e,t,n){let a=t[n];a!==void 0&&this.setValue(e,n,a)}static upload(e,t,n,a){for(let r=0,s=t.length;r!==s;++r){let o=t[r],c=n[o.id];c.needsUpdate!==!1&&o.setValue(e,c.value,a)}}static seqWithValue(e,t){let n=[];for(let a=0,r=e.length;a!==r;++a){let s=e[a];s.id in t&&n.push(s)}return n}};function Ip(i,e,t){let n=i.createShader(e);return i.shaderSource(n,t),i.compileShader(n),n}var w2=37297,S2=0;function A2(i,e){let t=i.split(`
`),n=[],a=Math.max(e-6,0),r=Math.min(e+6,t.length);for(let s=a;s<r;s++){let o=s+1;n.push(`${o===e?">":" "} ${o}: ${t[s]}`)}return n.join(`
`)}var kp=new Xe;function T2(i){rt._getMatrix(kp,rt.workingColorSpace,i);let e=`mat3( ${kp.elements.map(t=>t.toFixed(4))} )`;switch(rt.getTransfer(i)){case Js:return[e,"LinearTransferOETF"];case At:return[e,"sRGBTransferOETF"];default:return Oe("WebGLProgram: Unsupported color space: ",i),[e,"LinearTransferOETF"]}}function Pp(i,e,t){let n=i.getShaderParameter(e,i.COMPILE_STATUS),r=(i.getShaderInfoLog(e)||"").trim();if(n&&r==="")return"";let s=/ERROR: 0:(\d+)/.exec(r);if(s){let o=parseInt(s[1]);return t.toUpperCase()+`

`+r+`

`+A2(i.getShaderSource(e),o)}else return r}function E2(i,e){let t=T2(e);return[`vec4 ${i}( vec4 value ) {`,`	return ${t[1]}( vec4( ${t[0]} * value.rgb, value.a ) );`,"}"].join(`
`)}var R2={[Yd]:"Linear",[Zd]:"Reinhard",[Qd]:"Cineon",[go]:"ACESFilmic",[eh]:"AgX",[th]:"Neutral",[$d]:"Custom"};function C2(i,e){let t=R2[e];return t===void 0?(Oe("WebGLProgram: Unsupported toneMapping:",e),"vec3 "+i+"( vec3 color ) { return LinearToneMapping( color ); }"):"vec3 "+i+"( vec3 color ) { return "+t+"ToneMapping( color ); }"}var Dl=new N;function I2(){rt.getLuminanceCoefficients(Dl);let i=Dl.x.toFixed(4),e=Dl.y.toFixed(4),t=Dl.z.toFixed(4);return["float luminance( const in vec3 rgb ) {",`	const vec3 weights = vec3( ${i}, ${e}, ${t} );`,"	return dot( weights, rgb );","}"].join(`
`)}function k2(i){return[i.extensionClipCullDistance?"#extension GL_ANGLE_clip_cull_distance : require":"",i.extensionMultiDraw?"#extension GL_ANGLE_multi_draw : require":""].filter(Co).join(`
`)}function P2(i){let e=[];for(let t in i){let n=i[t];n!==!1&&e.push("#define "+t+" "+n)}return e.join(`
`)}function L2(i,e){let t={},n=i.getProgramParameter(e,i.ACTIVE_ATTRIBUTES);for(let a=0;a<n;a++){let r=i.getActiveAttrib(e,a),s=r.name,o=1;r.type===i.FLOAT_MAT2&&(o=2),r.type===i.FLOAT_MAT3&&(o=3),r.type===i.FLOAT_MAT4&&(o=4),t[s]={type:r.type,location:i.getAttribLocation(e,s),locationSize:o}}return t}function Co(i){return i!==""}function Lp(i,e){let t=e.numSpotLightShadows+e.numSpotLightMaps-e.numSpotLightShadowsWithMaps;return i.replace(/NUM_SUN_LIGHTS/g,e.numSunLights).replace(/NUM_DIR_LIGHTS/g,e.numDirLights).replace(/NUM_SPOT_LIGHTS/g,e.numSpotLights).replace(/NUM_SPOT_LIGHT_MAPS/g,e.numSpotLightMaps).replace(/NUM_SPOT_LIGHT_COORDS/g,t).replace(/NUM_RECT_AREA_LIGHTS/g,e.numRectAreaLights).replace(/NUM_POINT_LIGHTS/g,e.numPointLights).replace(/NUM_HEMI_LIGHTS/g,e.numHemiLights).replace(/NUM_SUN_LIGHT_SHADOWS/g,e.numSunLightShadows).replace(/NUM_DIR_LIGHT_SHADOWS/g,e.numDirLightShadows).replace(/NUM_SPOT_LIGHT_SHADOWS_WITH_MAPS/g,e.numSpotLightShadowsWithMaps).replace(/NUM_SPOT_LIGHT_SHADOWS/g,e.numSpotLightShadows).replace(/NUM_POINT_LIGHT_SHADOWS/g,e.numPointLightShadows).replace(/NUM_LIGHT_PROBE_GRIDS/g,e.numLightProbeGrids)}function Dp(i,e){return i.replace(/NUM_CLIPPING_PLANES/g,e.numClippingPlanes).replace(/UNION_CLIPPING_PLANES/g,e.numClippingPlanes-e.numClipIntersection)}var D2=/^[ \t]*#include +<([\w\d./]+)>/gm;function Rh(i){return i.replace(D2,F2)}function F2(i,e){let t=Qe[e];if(t===void 0)throw new Error("THREE.WebGLProgram: Can not resolve #include <"+e+">");return Rh(t)}var N2=/#pragma unroll_loop_start\s+for\s*\(\s*int\s+i\s*=\s*(\d+)\s*;\s*i\s*<\s*(\d+)\s*;\s*i\s*\+\+\s*\)\s*{([\s\S]+?)}\s+#pragma unroll_loop_end/g;function Fp(i){return i.replace(N2,U2)}function U2(i,e,t,n){let a="";for(let r=parseInt(e);r<parseInt(t);r++)a+=n.replace(/\[\s*i\s*\]/g,"[ "+r+" ]").replace(/UNROLLED_LOOP_INDEX/g,r);return a}function Np(i){let e=`precision ${i.precision} float;
	precision ${i.precision} int;
	precision ${i.precision} sampler2D;
	precision ${i.precision} samplerCube;
	precision ${i.precision} sampler3D;
	precision ${i.precision} sampler2DArray;
	precision ${i.precision} sampler2DShadow;
	precision ${i.precision} samplerCubeShadow;
	precision ${i.precision} sampler2DArrayShadow;
	precision ${i.precision} isampler2D;
	precision ${i.precision} isampler3D;
	precision ${i.precision} isamplerCube;
	precision ${i.precision} isampler2DArray;
	precision ${i.precision} usampler2D;
	precision ${i.precision} usampler3D;
	precision ${i.precision} usamplerCube;
	precision ${i.precision} usampler2DArray;
	`;return i.precision==="highp"?e+=`
#define HIGH_PRECISION`:i.precision==="mediump"?e+=`
#define MEDIUM_PRECISION`:i.precision==="lowp"&&(e+=`
#define LOW_PRECISION`),e}var O2={[lr]:"SHADOWMAP_TYPE_PCF",[ls]:"SHADOWMAP_TYPE_VSM"};function B2(i){return O2[i.shadowMapType]||"SHADOWMAP_TYPE_BASIC"}var z2={[Ua]:"ENVMAP_MODE_REFRACTION"};function H2(i){return i.envMap===!1?"ENVMAP_MODE_REFLECTION":z2[i.envMapMode]||"ENVMAP_MODE_REFLECTION"}var G2={[Jd]:"ENVMAP_BLENDING_MULTIPLY",[tp]:"ENVMAP_BLENDING_MIX",[np]:"ENVMAP_BLENDING_ADD"};function V2(i){return i.envMap===!1?"ENVMAP_BLENDING_NONE":G2[i.combine]||"ENVMAP_BLENDING_NONE"}function j2(i,e,t,n){let a=i.getContext(),r=t.defines,s=t.vertexShader,o=t.fragmentShader,c=B2(t),l=t.envMapPMREM===!0?"ENVMAP_TYPE_PMREM":"ENVMAP_TYPE_CUBE",d=H2(t),f=V2(t),h=k2(t),p=P2(r),b=a.createProgram(),g,u,m=t.glslVersion?"#version "+t.glslVersion+`
`:"";t.isRawShaderMaterial?(g=["#define SHADER_TYPE "+t.shaderType,"#define SHADER_NAME "+t.shaderName,p].filter(Co).join(`
`),g.length>0&&(g+=`
`),u=["#define SHADER_TYPE "+t.shaderType,"#define SHADER_NAME "+t.shaderName,p].filter(Co).join(`
`),u.length>0&&(u+=`
`)):(g=[Np(t),"#define SHADER_TYPE "+t.shaderType,"#define SHADER_NAME "+t.shaderName,p,t.extensionClipCullDistance?"#define USE_CLIP_DISTANCE":"",t.batching?"#define USE_BATCHING":"",t.batchingColor?"#define USE_BATCHING_COLOR":"",t.instancing?"#define USE_INSTANCING":"",t.instancingColor?"#define USE_INSTANCING_COLOR":"",t.instancingMorph?"#define USE_INSTANCING_MORPH":"",t.useFog&&t.fog?"#define USE_FOG":"",t.useFog&&t.fogExp2?"#define FOG_EXP2":"",t.map?"#define USE_MAP":"",t.envMap?"#define USE_ENVMAP":"",t.envMap?"#define "+d:"",t.lightMap?"#define USE_LIGHTMAP":"",t.aoMap?"#define USE_AOMAP":"",t.bumpMap?"#define USE_BUMPMAP":"",t.normalMap?"#define USE_NORMALMAP":"",t.normalMapObjectSpace?"#define USE_NORMALMAP_OBJECTSPACE":"",t.normalMapTangentSpace?"#define USE_NORMALMAP_TANGENTSPACE":"",t.displacementMap?"#define USE_DISPLACEMENTMAP":"",t.emissiveMap?"#define USE_EMISSIVEMAP":"",t.anisotropy?"#define USE_ANISOTROPY":"",t.anisotropyMap?"#define USE_ANISOTROPYMAP":"",t.clearcoatMap?"#define USE_CLEARCOATMAP":"",t.clearcoatRoughnessMap?"#define USE_CLEARCOAT_ROUGHNESSMAP":"",t.clearcoatNormalMap?"#define USE_CLEARCOAT_NORMALMAP":"",t.diffuseRoughnessMap?"#define USE_DIFFUSE_ROUGHNESSMAP":"",t.iridescenceMap?"#define USE_IRIDESCENCEMAP":"",t.iridescenceThicknessMap?"#define USE_IRIDESCENCE_THICKNESSMAP":"",t.specularMap?"#define USE_SPECULARMAP":"",t.specularColorMap?"#define USE_SPECULAR_COLORMAP":"",t.specularIntensityMap?"#define USE_SPECULAR_INTENSITYMAP":"",t.roughnessMap?"#define USE_ROUGHNESSMAP":"",t.metalnessMap?"#define USE_METALNESSMAP":"",t.alphaMap?"#define USE_ALPHAMAP":"",t.alphaHash?"#define USE_ALPHAHASH":"",t.transmission?"#define USE_TRANSMISSION":"",t.transmissionMap?"#define USE_TRANSMISSIONMAP":"",t.thicknessMap?"#define USE_THICKNESSMAP":"",t.sheenColorMap?"#define USE_SHEEN_COLORMAP":"",t.sheenRoughnessMap?"#define USE_SHEEN_ROUGHNESSMAP":"",t.mapUv?"#define MAP_UV "+t.mapUv:"",t.alphaMapUv?"#define ALPHAMAP_UV "+t.alphaMapUv:"",t.lightMapUv?"#define LIGHTMAP_UV "+t.lightMapUv:"",t.aoMapUv?"#define AOMAP_UV "+t.aoMapUv:"",t.emissiveMapUv?"#define EMISSIVEMAP_UV "+t.emissiveMapUv:"",t.bumpMapUv?"#define BUMPMAP_UV "+t.bumpMapUv:"",t.normalMapUv?"#define NORMALMAP_UV "+t.normalMapUv:"",t.displacementMapUv?"#define DISPLACEMENTMAP_UV "+t.displacementMapUv:"",t.metalnessMapUv?"#define METALNESSMAP_UV "+t.metalnessMapUv:"",t.roughnessMapUv?"#define ROUGHNESSMAP_UV "+t.roughnessMapUv:"",t.anisotropyMapUv?"#define ANISOTROPYMAP_UV "+t.anisotropyMapUv:"",t.clearcoatMapUv?"#define CLEARCOATMAP_UV "+t.clearcoatMapUv:"",t.clearcoatNormalMapUv?"#define CLEARCOAT_NORMALMAP_UV "+t.clearcoatNormalMapUv:"",t.clearcoatRoughnessMapUv?"#define CLEARCOAT_ROUGHNESSMAP_UV "+t.clearcoatRoughnessMapUv:"",t.diffuseRoughnessMapUv?"#define DIFFUSE_ROUGHNESSMAP_UV "+t.diffuseRoughnessMapUv:"",t.iridescenceMapUv?"#define IRIDESCENCEMAP_UV "+t.iridescenceMapUv:"",t.iridescenceThicknessMapUv?"#define IRIDESCENCE_THICKNESSMAP_UV "+t.iridescenceThicknessMapUv:"",t.sheenColorMapUv?"#define SHEEN_COLORMAP_UV "+t.sheenColorMapUv:"",t.sheenRoughnessMapUv?"#define SHEEN_ROUGHNESSMAP_UV "+t.sheenRoughnessMapUv:"",t.specularMapUv?"#define SPECULARMAP_UV "+t.specularMapUv:"",t.specularColorMapUv?"#define SPECULAR_COLORMAP_UV "+t.specularColorMapUv:"",t.specularIntensityMapUv?"#define SPECULAR_INTENSITYMAP_UV "+t.specularIntensityMapUv:"",t.transmissionMapUv?"#define TRANSMISSIONMAP_UV "+t.transmissionMapUv:"",t.thicknessMapUv?"#define THICKNESSMAP_UV "+t.thicknessMapUv:"",t.vertexTangents&&t.flatShading===!1?"#define USE_TANGENT":"",t.vertexNormals?"#define HAS_NORMAL":"",t.vertexColors?"#define USE_COLOR":"",t.vertexAlphas?"#define USE_COLOR_ALPHA":"",t.vertexUv1s?"#define USE_UV1":"",t.vertexUv2s?"#define USE_UV2":"",t.vertexUv3s?"#define USE_UV3":"",t.pointsUvs?"#define USE_POINTS_UV":"",t.flatShading?"#define FLAT_SHADED":"",t.skinning?"#define USE_SKINNING":"",t.morphTargets?"#define USE_MORPHTARGETS":"",t.morphNormals&&t.flatShading===!1?"#define USE_MORPHNORMALS":"",t.morphColors?"#define USE_MORPHCOLORS":"",t.morphTargetsCount>0?"#define MORPHTARGETS_TEXTURE_STRIDE "+t.morphTextureStride:"",t.morphTargetsCount>0?"#define MORPHTARGETS_COUNT "+t.morphTargetsCount:"",t.doubleSided?"#define DOUBLE_SIDED":"",t.flipSided?"#define FLIP_SIDED":"",t.shadowMapEnabled?"#define USE_SHADOWMAP":"",t.shadowMapEnabled?"#define "+c:"",t.sizeAttenuation?"#define USE_SIZEATTENUATION":"",t.logarithmicDepthBuffer?"#define USE_LOGARITHMIC_DEPTH_BUFFER":"",t.reversedDepthBuffer?"#define USE_REVERSED_DEPTH_BUFFER":"","uniform mat4 modelMatrix;","uniform mat4 modelViewMatrix;","uniform mat4 projectionMatrix;","uniform mat4 viewMatrix;","uniform mat3 normalMatrix;","uniform vec3 cameraPosition;","uniform bool isOrthographic;","#ifdef USE_INSTANCING","	attribute mat4 instanceMatrix;","#endif","#ifdef USE_INSTANCING_COLOR","	attribute vec3 instanceColor;","#endif","#ifdef USE_INSTANCING_MORPH","	uniform sampler2D morphTexture;","#endif","attribute vec3 position;","attribute vec3 normal;","attribute vec2 uv;","#ifdef USE_UV1","	attribute vec2 uv1;","#endif","#ifdef USE_UV2","	attribute vec2 uv2;","#endif","#ifdef USE_UV3","	attribute vec2 uv3;","#endif","#ifdef USE_TANGENT","	attribute vec4 tangent;","#endif","#if defined( USE_COLOR_ALPHA )","	attribute vec4 color;","#elif defined( USE_COLOR )","	attribute vec3 color;","#endif","#ifdef USE_SKINNING","	attribute vec4 skinIndex;","	attribute vec4 skinWeight;","#endif",`
`].filter(Co).join(`
`),u=[Np(t),"#define SHADER_TYPE "+t.shaderType,"#define SHADER_NAME "+t.shaderName,p,t.useFog&&t.fog?"#define USE_FOG":"",t.useFog&&t.fogExp2?"#define FOG_EXP2":"",t.alphaToCoverage?"#define ALPHA_TO_COVERAGE":"",t.map?"#define USE_MAP":"",t.matcap?"#define USE_MATCAP":"",t.envMap?"#define USE_ENVMAP":"",t.envMap?"#define "+l:"",t.envMap?"#define "+d:"",t.envMap?"#define "+f:"",t.envMapPMREM?"#define ENVMAP_MAX_LOD "+t.envMapMaxLod+".0":"",t.envMapPMREM?"#define ENVMAP_SIZE "+t.envMapSize+".0":"",t.lightMap?"#define USE_LIGHTMAP":"",t.aoMap?"#define USE_AOMAP":"",t.bumpMap?"#define USE_BUMPMAP":"",t.normalMap?"#define USE_NORMALMAP":"",t.normalMapObjectSpace?"#define USE_NORMALMAP_OBJECTSPACE":"",t.normalMapTangentSpace?"#define USE_NORMALMAP_TANGENTSPACE":"",t.packedNormalMap?"#define USE_PACKED_NORMALMAP":"",t.emissiveMap?"#define USE_EMISSIVEMAP":"",t.anisotropy?"#define USE_ANISOTROPY":"",t.anisotropyMap?"#define USE_ANISOTROPYMAP":"",t.clearcoat?"#define USE_CLEARCOAT":"",t.clearcoatMap?"#define USE_CLEARCOATMAP":"",t.clearcoatRoughnessMap?"#define USE_CLEARCOAT_ROUGHNESSMAP":"",t.clearcoatNormalMap?"#define USE_CLEARCOAT_NORMALMAP":"",t.diffuseRoughness?"#define USE_DIFFUSE_ROUGHNESS":"",t.diffuseRoughnessMap?"#define USE_DIFFUSE_ROUGHNESSMAP":"",t.dispersion?"#define USE_DISPERSION":"",t.retroreflection?"#define USE_RETROREFLECTION":"",t.iridescence?"#define USE_IRIDESCENCE":"",t.iridescenceMap?"#define USE_IRIDESCENCEMAP":"",t.iridescenceThicknessMap?"#define USE_IRIDESCENCE_THICKNESSMAP":"",t.specularMap?"#define USE_SPECULARMAP":"",t.specularColorMap?"#define USE_SPECULAR_COLORMAP":"",t.specularIntensityMap?"#define USE_SPECULAR_INTENSITYMAP":"",t.roughnessMap?"#define USE_ROUGHNESSMAP":"",t.metalnessMap?"#define USE_METALNESSMAP":"",t.alphaMap?"#define USE_ALPHAMAP":"",t.alphaTest?"#define USE_ALPHATEST":"",t.alphaHash?"#define USE_ALPHAHASH":"",t.sheen?"#define USE_SHEEN":"",t.sheenColorMap?"#define USE_SHEEN_COLORMAP":"",t.sheenRoughnessMap?"#define USE_SHEEN_ROUGHNESSMAP":"",t.transmission?"#define USE_TRANSMISSION":"",t.transmissionMap?"#define USE_TRANSMISSIONMAP":"",t.thicknessMap?"#define USE_THICKNESSMAP":"",t.vertexTangents&&t.flatShading===!1?"#define USE_TANGENT":"",t.vertexColors||t.instancingColor?"#define USE_COLOR":"",t.vertexAlphas||t.batchingColor?"#define USE_COLOR_ALPHA":"",t.vertexUv1s?"#define USE_UV1":"",t.vertexUv2s?"#define USE_UV2":"",t.vertexUv3s?"#define USE_UV3":"",t.pointsUvs?"#define USE_POINTS_UV":"",t.gradientMap?"#define USE_GRADIENTMAP":"",t.flatShading?"#define FLAT_SHADED":"",t.doubleSided?"#define DOUBLE_SIDED":"",t.flipSided?"#define FLIP_SIDED":"",t.shadowMapEnabled?"#define USE_SHADOWMAP":"",t.shadowMapEnabled?"#define "+c:"",t.premultipliedAlpha?"#define PREMULTIPLIED_ALPHA":"",t.decodeVideoTexture?"#define DECODE_VIDEO_TEXTURE":"",t.decodeVideoTextureEmissive?"#define DECODE_VIDEO_TEXTURE_EMISSIVE":"",t.logarithmicDepthBuffer?"#define USE_LOGARITHMIC_DEPTH_BUFFER":"",t.reversedDepthBuffer?"#define USE_REVERSED_DEPTH_BUFFER":"","uniform mat4 viewMatrix;","uniform vec3 cameraPosition;","uniform bool isOrthographic;",t.toneMapping!==zi?"#define TONE_MAPPING":"",t.toneMapping!==zi?Qe.tonemapping_pars_fragment:"",t.toneMapping!==zi?C2("toneMapping",t.toneMapping):"",t.dithering?"#define DITHERING":"",t.opaque?"#define OPAQUE":"",Qe.colorspace_pars_fragment,E2("linearToOutputTexel",t.outputColorSpace),I2(),t.useDepthPacking?"#define DEPTH_PACKING "+t.depthPacking:"",`
`].filter(Co).join(`
`)),s=Rh(s),s=Lp(s,t),s=Dp(s,t),o=Rh(o),o=Lp(o,t),o=Dp(o,t),s=Fp(s),o=Fp(o),t.isRawShaderMaterial!==!0&&(m=`#version 300 es
`,g=[h,"#define attribute in","#define varying out","#define texture2D texture"].join(`
`)+`
`+g,u=["#define varying in",t.glslVersion===ph?"":"layout(location = 0) out highp vec4 pc_fragColor;",t.glslVersion===ph?"":"#define gl_FragColor pc_fragColor","#define gl_FragDepthEXT gl_FragDepth","#define texture2D texture","#define textureCube texture","#define texture2DProj textureProj","#define texture2DLodEXT textureLod","#define texture2DProjLodEXT textureProjLod","#define textureCubeLodEXT textureLod","#define texture2DGradEXT textureGrad","#define texture2DProjGradEXT textureProjGrad","#define textureCubeGradEXT textureGrad"].join(`
`)+`
`+u);let v=m+g+s,M=m+u+o,_=Ip(a,a.VERTEX_SHADER,v),S=Ip(a,a.FRAGMENT_SHADER,M);a.attachShader(b,_),a.attachShader(b,S),t.index0AttributeName!==void 0?a.bindAttribLocation(b,0,t.index0AttributeName):t.hasPositionAttribute===!0&&a.bindAttribLocation(b,0,"position"),a.linkProgram(b);function w(T){if(i.debug.checkShaderErrors){let I=a.getProgramInfoLog(b)||"",k=a.getShaderInfoLog(_)||"",E=a.getShaderInfoLog(S)||"",L=I.trim(),F=k.trim(),z=E.trim(),U=!0,V=!0;if(a.getProgramParameter(b,a.LINK_STATUS)===!1)if(U=!1,typeof i.debug.onShaderError=="function")i.debug.onShaderError(a,b,_,S);else{let G=Pp(a,_,"vertex"),q=Pp(a,S,"fragment");Je("WebGLProgram: Shader Error "+a.getError()+" - VALIDATE_STATUS "+a.getProgramParameter(b,a.VALIDATE_STATUS)+`

Material Name: `+T.name+`
Material Type: `+T.type+`

Program Info Log: `+L+`
`+G+`
`+q)}else L!==""?Oe("WebGLProgram: Program Info Log:",L):(F===""||z==="")&&(V=!1);V&&(T.diagnostics={runnable:U,programLog:L,vertexShader:{log:F,prefix:g},fragmentShader:{log:z,prefix:u}})}a.deleteShader(_),a.deleteShader(S),x=new ms(a,b),y=L2(a,b)}let x;this.getUniforms=function(){return x===void 0&&w(this),x};let y;this.getAttributes=function(){return y===void 0&&w(this),y};let A=t.rendererExtensionParallelShaderCompile===!1;return this.isReady=function(){return A===!1&&(A=a.getProgramParameter(b,w2)),A},this.destroy=function(){n.releaseStatesOfProgram(this),a.deleteProgram(b),this.program=void 0},this.type=t.shaderType,this.name=t.shaderName,this.id=S2++,this.cacheKey=e,this.usedTimes=1,this.program=b,this.vertexShader=_,this.fragmentShader=S,this}var W2=0,Ch=class{constructor(){this.shaderCache=new Map,this.materialCache=new Map}update(e,t,n){let a=this._getShaderCacheForMaterial(e);return a.has(t)===!1&&(a.add(t),t.usedTimes++),a.has(n)===!1&&(a.add(n),n.usedTimes++),this}remove(e){let t=this.materialCache.get(e);for(let n of t)n.usedTimes--,n.usedTimes===0&&this.shaderCache.delete(n.code);return this.materialCache.delete(e),this}getVertexShaderStage(e){return this._getShaderStage(e.vertexShader)}getFragmentShaderStage(e){return this._getShaderStage(e.fragmentShader)}dispose(){this.shaderCache.clear(),this.materialCache.clear()}_getShaderCacheForMaterial(e){let t=this.materialCache,n=t.get(e);return n===void 0&&(n=new Set,t.set(e,n)),n}_getShaderStage(e){let t=this.shaderCache,n=t.get(e);return n===void 0&&(n=new Ih(e),t.set(e,n)),n}},Ih=class{constructor(e){this.id=W2++,this.code=e,this.usedTimes=0}};function q2(i){return i===Gi||i===So||i===Ao}function X2(i,e,t,n,a,r){let s=new Qs,o=new Ch,c=new Set,l=[],d=new Map,f=n.logarithmicDepthBuffer,h={MeshDepthMaterial:"depth",MeshDistanceMaterial:"distance",MeshNormalMaterial:"normal",MeshBasicMaterial:"basic",MeshLambertMaterial:"lambert",MeshPhongMaterial:"phong",MeshToonMaterial:"toon",MeshStandardMaterial:"physical",MeshPhysicalMaterial:"physical",MeshMatcapMaterial:"matcap",LineBasicMaterial:"basic",LineDashedMaterial:"dashed",PointsMaterial:"points",ShadowMaterial:"shadow",SpriteMaterial:"sprite"};function p(x){return c.add(x),x===0?"uv":`uv${x}`}function b(x,y,A,T,I,k){let E=T.fog,L=I.geometry,F=x.isMeshStandardMaterial||x.isMeshLambertMaterial||x.isMeshPhongMaterial?T.environment:null,z=x.isMeshStandardMaterial||x.isMeshLambertMaterial&&!x.envMap||x.isMeshPhongMaterial&&!x.envMap,U=e.get(x.envMap||F,z),V=h[x.type],G=n.precision;x.precision!==null&&(G=n.getMaxPrecision(x.precision),G!==x.precision&&Oe("WebGLProgram.getParameters:",x.precision,"not supported, using",G,"instead."));let q=L.morphAttributes.position||L.morphAttributes.normal||L.morphAttributes.color,te=q!==void 0?q.length:0,ie=0;L.morphAttributes.position!==void 0&&(ie=1),L.morphAttributes.normal!==void 0&&(ie=2),L.morphAttributes.color!==void 0&&(ie=3);let Le,K,ce,he;if(V){let ve=qi[V];Le=ve.vertexShader,K=ve.fragmentShader}else{Le=x.vertexShader,K=x.fragmentShader;let ve=o.getVertexShaderStage(x),Ke=o.getFragmentShaderStage(x);o.update(x,ve,Ke),ce=ve.id,he=Ke.id}let Ee=i.getRenderTarget(),le=i.state.buffers.depth.getReversed(),Te=I.isInstancedMesh===!0,ht=I.isBatchedMesh===!0,re=!!x.map,ze=!!x.matcap,it=!!U,Fe=it&&U.isPMREMTexture===!0,nt=!!x.aoMap,Ce=!!x.lightMap,He=!!x.bumpMap&&x.wireframe===!1,fe=!!x.normalMap,et=!!x.displacementMap,Rt=!!x.emissiveMap,Ct=!!x.metalnessMap,Gt=!!x.roughnessMap,Xt=x.anisotropy>0,B=x.clearcoat>0,Kt=x.diffuseRoughness>0,vt=x.dispersion>0,mt=x.retroreflectivity>0,ue=x.iridescence>0,Dt=x.sheen>0,Ge=x.transmission>0,We=Xt&&!!x.anisotropyMap,P=B&&!!x.clearcoatMap,R=B&&!!x.clearcoatNormalMap,j=B&&!!x.clearcoatRoughnessMap,ae=Kt&&!!x.diffuseRoughnessMap,ee=ue&&!!x.iridescenceMap,me=ue&&!!x.iridescenceThicknessMap,pe=Dt&&!!x.sheenColorMap,Q=Dt&&!!x.sheenRoughnessMap,Y=!!x.specularMap,ge=!!x.specularColorMap,Re=!!x.specularIntensityMap,D=Ge&&!!x.transmissionMap,Z=Ge&&!!x.thicknessMap,se=!!x.gradientMap,de=!!x.alphaMap,be=x.alphaTest>0,Me=!!x.alphaHash,Ne=!!x.extensions,oe=zi;x.toneMapped&&(Ee===null||Ee.isXRRenderTarget===!0)&&(oe=i.toneMapping);let Ze=Fe?U.isCompressedCubeTexture?U.image[0].mipmaps:U.mipmaps:null,Ie={shaderID:V,shaderType:x.type,shaderName:x.name,vertexShader:Le,fragmentShader:K,defines:x.defines,customVertexShaderID:ce,customFragmentShaderID:he,isRawShaderMaterial:x.isRawShaderMaterial===!0,glslVersion:x.glslVersion,precision:G,batching:ht,batchingColor:ht&&I._colorsTexture!==null,instancing:Te,instancingColor:Te&&I.instanceColor!==null,instancingMorph:Te&&I.morphTexture!==null,outputColorSpace:Ee===null?i.outputColorSpace:Ee.isXRRenderTarget===!0?Ee.texture.colorSpace:rt.workingColorSpace,alphaToCoverage:!!x.alphaToCoverage,map:re,matcap:ze,envMap:it,envMapMode:it&&U.mapping,envMapPMREM:Fe,envMapMaxLod:Fe?Ze.length-1:null,envMapSize:Fe?Ze[0].width:null,aoMap:nt,lightMap:Ce,bumpMap:He,normalMap:fe,displacementMap:et,emissiveMap:Rt,normalMapObjectSpace:fe&&x.normalMapType===sp,normalMapTangentSpace:fe&&x.normalMapType===kl,packedNormalMap:fe&&x.normalMapType===kl&&q2(x.normalMap.format),metalnessMap:Ct,roughnessMap:Gt,anisotropy:Xt,anisotropyMap:We,clearcoat:B,clearcoatMap:P,clearcoatNormalMap:R,clearcoatRoughnessMap:j,diffuseRoughness:Kt,diffuseRoughnessMap:ae,dispersion:vt,retroreflection:mt,iridescence:ue,iridescenceMap:ee,iridescenceThicknessMap:me,sheen:Dt,sheenColorMap:pe,sheenRoughnessMap:Q,specularMap:Y,specularColorMap:ge,specularIntensityMap:Re,transmission:Ge,transmissionMap:D,thicknessMap:Z,gradientMap:se,opaque:x.transparent===!1&&x.blending===ds&&x.alphaToCoverage===!1,alphaMap:de,alphaTest:be,alphaHash:Me,combine:x.combine,mapUv:re&&p(x.map.channel),aoMapUv:nt&&p(x.aoMap.channel),lightMapUv:Ce&&p(x.lightMap.channel),bumpMapUv:He&&p(x.bumpMap.channel),normalMapUv:fe&&p(x.normalMap.channel),displacementMapUv:et&&p(x.displacementMap.channel),emissiveMapUv:Rt&&p(x.emissiveMap.channel),metalnessMapUv:Ct&&p(x.metalnessMap.channel),roughnessMapUv:Gt&&p(x.roughnessMap.channel),anisotropyMapUv:We&&p(x.anisotropyMap.channel),clearcoatMapUv:P&&p(x.clearcoatMap.channel),clearcoatNormalMapUv:R&&p(x.clearcoatNormalMap.channel),clearcoatRoughnessMapUv:j&&p(x.clearcoatRoughnessMap.channel),diffuseRoughnessMapUv:ae&&p(x.diffuseRoughnessMap.channel),iridescenceMapUv:ee&&p(x.iridescenceMap.channel),iridescenceThicknessMapUv:me&&p(x.iridescenceThicknessMap.channel),sheenColorMapUv:pe&&p(x.sheenColorMap.channel),sheenRoughnessMapUv:Q&&p(x.sheenRoughnessMap.channel),specularMapUv:Y&&p(x.specularMap.channel),specularColorMapUv:ge&&p(x.specularColorMap.channel),specularIntensityMapUv:Re&&p(x.specularIntensityMap.channel),transmissionMapUv:D&&p(x.transmissionMap.channel),thicknessMapUv:Z&&p(x.thicknessMap.channel),alphaMapUv:de&&p(x.alphaMap.channel),vertexTangents:!!L.attributes.tangent&&(fe||Xt),vertexNormals:!!L.attributes.normal,vertexColors:x.vertexColors,vertexAlphas:x.vertexColors===!0&&!!L.attributes.color&&L.attributes.color.itemSize===4,pointsUvs:I.isPoints===!0&&!!L.attributes.uv&&(re||de),fog:!!E,useFog:x.fog===!0,fogExp2:!!E&&E.isFogExp2,flatShading:x.wireframe===!1&&(x.flatShading===!0||L.attributes.normal===void 0&&fe===!1&&(x.isMeshLambertMaterial||x.isMeshPhongMaterial||x.isMeshStandardMaterial||x.isMeshPhysicalMaterial)),sizeAttenuation:x.sizeAttenuation===!0,logarithmicDepthBuffer:f,reversedDepthBuffer:le,skinning:I.isSkinnedMesh===!0,hasPositionAttribute:L.attributes.position!==void 0,morphTargets:L.morphAttributes.position!==void 0,morphNormals:L.morphAttributes.normal!==void 0,morphColors:L.morphAttributes.color!==void 0,morphTargetsCount:te,morphTextureStride:ie,numSunLights:y.sun.length,numDirLights:y.directional.length,numPointLights:y.point.length,numSpotLights:y.spot.length,numSpotLightMaps:y.spotLightMap.length,numRectAreaLights:y.rectArea.length,numHemiLights:y.hemi.length,numSunLightShadows:y.sunShadowMap.length,numDirLightShadows:y.directionalShadowMap.length,numPointLightShadows:y.pointShadowMap.length,numSpotLightShadows:y.spotShadowMap.length,numSpotLightShadowsWithMaps:y.numSpotLightShadowsWithMaps,numLightProbeGrids:k.filter(ve=>ve.texture!==null).length,numClippingPlanes:r.numPlanes,numClipIntersection:r.numIntersection,dithering:x.dithering,shadowMapEnabled:i.shadowMap.enabled&&A.length>0,shadowMapType:i.shadowMap.type,toneMapping:oe,decodeVideoTexture:re&&x.map.isVideoTexture===!0&&rt.getTransfer(x.map.colorSpace)===At,decodeVideoTextureEmissive:Rt&&x.emissiveMap.isVideoTexture===!0&&rt.getTransfer(x.emissiveMap.colorSpace)===At,premultipliedAlpha:x.premultipliedAlpha,doubleSided:x.side===yt,flipSided:x.side===Mn,useDepthPacking:x.depthPacking>=0,depthPacking:x.depthPacking||0,index0AttributeName:x.index0AttributeName,extensionClipCullDistance:Ne&&x.extensions.clipCullDistance===!0&&t.has("WEBGL_clip_cull_distance"),extensionMultiDraw:(Ne&&x.extensions.multiDraw===!0||ht)&&t.has("WEBGL_multi_draw"),rendererExtensionParallelShaderCompile:t.has("KHR_parallel_shader_compile"),customProgramCacheKey:x.customProgramCacheKey()};return Ie.vertexUv1s=c.has(1),Ie.vertexUv2s=c.has(2),Ie.vertexUv3s=c.has(3),c.clear(),Ie}function g(x){let y=[];if(x.shaderID?y.push(x.shaderID):(y.push(x.customVertexShaderID),y.push(x.customFragmentShaderID)),x.defines!==void 0)for(let A in x.defines)y.push(A),y.push(x.defines[A]);return x.isRawShaderMaterial===!1&&(u(y,x),m(y,x)),y.push(x.customProgramCacheKey),y.join()}function u(x,y){x.push(y.precision),x.push(y.outputColorSpace),x.push(y.envMapMode),x.push(y.envMapPMREM),x.push(y.envMapMaxLod),x.push(y.envMapSize),x.push(y.mapUv),x.push(y.alphaMapUv),x.push(y.lightMapUv),x.push(y.aoMapUv),x.push(y.bumpMapUv),x.push(y.normalMapUv),x.push(y.displacementMapUv),x.push(y.emissiveMapUv),x.push(y.metalnessMapUv),x.push(y.roughnessMapUv),x.push(y.anisotropyMapUv),x.push(y.clearcoatMapUv),x.push(y.clearcoatNormalMapUv),x.push(y.clearcoatRoughnessMapUv),x.push(y.diffuseRoughnessMapUv),x.push(y.iridescenceMapUv),x.push(y.iridescenceThicknessMapUv),x.push(y.sheenColorMapUv),x.push(y.sheenRoughnessMapUv),x.push(y.specularMapUv),x.push(y.specularColorMapUv),x.push(y.specularIntensityMapUv),x.push(y.transmissionMapUv),x.push(y.thicknessMapUv),x.push(y.combine),x.push(y.fogExp2),x.push(y.sizeAttenuation),x.push(y.morphTargetsCount),x.push(y.numSunLights),x.push(y.numDirLights),x.push(y.numPointLights),x.push(y.numSpotLights),x.push(y.numSpotLightMaps),x.push(y.numHemiLights),x.push(y.numRectAreaLights),x.push(y.numSunLightShadows),x.push(y.numDirLightShadows),x.push(y.numPointLightShadows),x.push(y.numSpotLightShadows),x.push(y.numSpotLightShadowsWithMaps),x.push(y.numLightProbeGrids),x.push(y.shadowMapType),x.push(y.toneMapping),x.push(y.numClippingPlanes),x.push(y.numClipIntersection),x.push(y.depthPacking)}function m(x,y){s.disableAll(),y.instancing&&s.enable(0),y.instancingColor&&s.enable(1),y.instancingMorph&&s.enable(2),y.matcap&&s.enable(3),y.envMap&&s.enable(4),y.normalMapObjectSpace&&s.enable(5),y.normalMapTangentSpace&&s.enable(6),y.clearcoat&&s.enable(7),y.iridescence&&s.enable(8),y.alphaTest&&s.enable(9),y.vertexColors&&s.enable(10),y.vertexAlphas&&s.enable(11),y.vertexUv1s&&s.enable(12),y.vertexUv2s&&s.enable(13),y.vertexUv3s&&s.enable(14),y.vertexTangents&&s.enable(15),y.anisotropy&&s.enable(16),y.alphaHash&&s.enable(17),y.batching&&s.enable(18),y.dispersion&&s.enable(19),y.retroreflection&&s.enable(24),y.diffuseRoughness&&s.enable(25),y.batchingColor&&s.enable(20),y.gradientMap&&s.enable(21),y.packedNormalMap&&s.enable(22),y.vertexNormals&&s.enable(23),x.push(s.mask),s.disableAll(),y.fog&&s.enable(0),y.useFog&&s.enable(1),y.flatShading&&s.enable(2),y.logarithmicDepthBuffer&&s.enable(3),y.reversedDepthBuffer&&s.enable(4),y.skinning&&s.enable(5),y.morphTargets&&s.enable(6),y.morphNormals&&s.enable(7),y.morphColors&&s.enable(8),y.premultipliedAlpha&&s.enable(9),y.shadowMapEnabled&&s.enable(10),y.doubleSided&&s.enable(11),y.flipSided&&s.enable(12),y.useDepthPacking&&s.enable(13),y.dithering&&s.enable(14),y.transmission&&s.enable(15),y.sheen&&s.enable(16),y.opaque&&s.enable(17),y.pointsUvs&&s.enable(18),y.decodeVideoTexture&&s.enable(19),y.decodeVideoTextureEmissive&&s.enable(20),y.alphaToCoverage&&s.enable(21),y.numLightProbeGrids>0&&s.enable(22),y.hasPositionAttribute&&s.enable(23),x.push(s.mask)}function v(x){let y=h[x.type],A;if(y){let T=qi[y];A=ji.clone(T.uniforms)}else A=x.uniforms;return A}function M(x,y){let A=d.get(y);return A!==void 0?++A.usedTimes:(A=new j2(i,y,x,a),l.push(A),d.set(y,A)),A}function _(x){if(--x.usedTimes===0){let y=l.indexOf(x);l[y]=l[l.length-1],l.pop(),d.delete(x.cacheKey),x.destroy()}}function S(x){o.remove(x)}function w(){o.dispose()}return{getParameters:b,getProgramCacheKey:g,getUniforms:v,acquireProgram:M,releaseProgram:_,releaseShaderCache:S,programs:l,dispose:w}}function K2(){let i=new WeakMap;function e(s){return i.has(s)}function t(s){let o=i.get(s);return o===void 0&&(o={},i.set(s,o)),o}function n(s){i.delete(s)}function a(s,o,c){i.get(s)[o]=c}function r(){i=new WeakMap}return{has:e,get:t,remove:n,update:a,dispose:r}}function J2(i,e){return i.groupOrder!==e.groupOrder?i.groupOrder-e.groupOrder:i.renderOrder!==e.renderOrder?i.renderOrder-e.renderOrder:i.material.id!==e.material.id?i.material.id-e.material.id:i.materialVariant!==e.materialVariant?i.materialVariant-e.materialVariant:i.z!==e.z?i.z-e.z:i.id-e.id}function Up(i,e){return i.groupOrder!==e.groupOrder?i.groupOrder-e.groupOrder:i.renderOrder!==e.renderOrder?i.renderOrder-e.renderOrder:i.z!==e.z?e.z-i.z:i.id-e.id}function Op(){let i=[],e=0,t=[],n=[],a=[];function r(){e=0,t.length=0,n.length=0,a.length=0}function s(h){let p=0;return h.isInstancedMesh&&(p+=2),h.isSkinnedMesh&&(p+=1),p}function o(h,p,b,g,u,m){let v=i[e];return v===void 0?(v={id:h.id,object:h,geometry:p,material:b,materialVariant:s(h),groupOrder:g,renderOrder:h.renderOrder,z:u,group:m},i[e]=v):(v.id=h.id,v.object=h,v.geometry=p,v.material=b,v.materialVariant=s(h),v.groupOrder=g,v.renderOrder=h.renderOrder,v.z=u,v.group=m),e++,v}function c(h,p,b,g,u,m,v){v.reversedDepth===!0&&(u=-u);let M=o(h,p,b,g,u,m);b.transmission>0?n.push(M):b.transparent===!0?a.push(M):t.push(M)}function l(h,p,b,g,u,m){let v=o(h,p,b,g,u,m);b.transmission>0?n.unshift(v):b.transparent===!0?a.unshift(v):t.unshift(v)}function d(h,p){t.length>1&&t.sort(h||J2),n.length>1&&n.sort(p||Up),a.length>1&&a.sort(p||Up)}function f(){for(let h=e,p=i.length;h<p;h++){let b=i[h];if(b.id===null)break;b.id=null,b.object=null,b.geometry=null,b.material=null,b.group=null}}return{opaque:t,transmissive:n,transparent:a,init:r,push:c,unshift:l,finish:f,sort:d}}function Y2(){let i=new WeakMap;function e(n,a){let r=i.get(n),s;return r===void 0?(s=new Op,i.set(n,[s])):a>=r.length?(s=new Op,r.push(s)):s=r[a],s}function t(){i=new WeakMap}return{get:e,dispose:t}}function Z2(){let i={};return{get:function(e){if(i[e.id]!==void 0)return i[e.id];let t;switch(e.type){case"SunLight":case"DirectionalLight":t={direction:new N,color:new Pe};break;case"SpotLight":t={position:new N,direction:new N,color:new Pe,distance:0,coneCos:0,penumbraCos:0,decay:0};break;case"PointLight":t={position:new N,color:new Pe,distance:0,decay:0};break;case"HemisphereLight":t={direction:new N,skyColor:new Pe,groundColor:new Pe};break;case"RectAreaLight":t={color:new Pe,position:new N,halfWidth:new N,halfHeight:new N};break}return i[e.id]=t,t}}}function Q2(){let i={};return{get:function(e){if(i[e.id]!==void 0)return i[e.id];let t;switch(e.type){case"SunLight":case"DirectionalLight":t={shadowIntensity:1,shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new Be};break;case"SpotLight":t={shadowIntensity:1,shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new Be};break;case"PointLight":t={shadowIntensity:1,shadowBias:0,shadowNormalBias:0,shadowRadius:1,shadowMapSize:new Be,shadowCameraNear:1,shadowCameraFar:1e3};break}return i[e.id]=t,t}}}var $2=0;function ey(i,e){return(e.castShadow?2:0)-(i.castShadow?2:0)+(e.map?1:0)-(i.map?1:0)}function ty(i){let e=new Z2,t=Q2(),n={version:0,hash:{sunLength:-1,directionalLength:-1,pointLength:-1,spotLength:-1,rectAreaLength:-1,hemiLength:-1,numSunShadows:-1,numDirectionalShadows:-1,numPointShadows:-1,numSpotShadows:-1,numSpotMaps:-1},ambient:[0,0,0],sun:[],sunShadow:[],sunShadowMap:[],sunShadowMatrix:[],sunShadowCascade:[],directional:[],directionalShadow:[],directionalShadowMap:[],directionalShadowMatrix:[],spot:[],spotLightMap:[],spotShadow:[],spotShadowMap:[],spotLightMatrix:[],rectArea:[],rectAreaLTC1:null,rectAreaLTC2:null,point:[],pointShadow:[],pointShadowMap:[],pointShadowMatrix:[],hemi:[],numSpotLightShadowsWithMaps:0},a=new N,r=new Ue,s=new Ue;function o(l){let d=0,f=0,h=0,p=0,b=0,g=0,u=0,m=0,v=0,M=0,_=0,S=0,w=0,x=0,y=0,A=0;l.sort(ey);for(let I=0,k=l.length;I<k;I++){let E=l[I],L=E.color,F=E.intensity,z=E.distance,U=null;if(E.shadow&&E.shadow.map&&(E.shadow.map.texture.format===Gi?U=E.shadow.map.texture:U=E.shadow.map.depthTexture||E.shadow.map.texture),E.isAmbientLight)d+=L.r*F,f+=L.g*F,h+=L.b*F;else if(E.isSunLight){let V=e.get(E);if(V.color.copy(E.color).multiplyScalar(E.intensity),E.castShadow){let G=E.shadow,q=t.get(E);q.shadowIntensity=G.intensity,q.shadowBias=G.bias,q.shadowNormalBias=G.normalBias,q.shadowRadius=G.radius,q.shadowMapSize.copy(G.mapSize).multiply(G.getFrameExtents()),n.sunShadow[b]=q,n.sunShadowMap[b]=U;let te=G.getViewportCount();for(let ie=0;ie<te;ie++)n.sunShadowMatrix[g+ie]=G.getMatrix(ie),n.sunShadowCascade[g+ie]=G._cascadeData[ie];g+=te,b++}n.sun[p]=V,p++}else if(E.isDirectionalLight){let V=e.get(E);if(V.color.copy(E.color).multiplyScalar(E.intensity),E.castShadow){let G=E.shadow,q=t.get(E);q.shadowIntensity=G.intensity,q.shadowBias=G.bias,q.shadowNormalBias=G.normalBias,q.shadowRadius=G.radius,q.shadowMapSize=G.mapSize,n.directionalShadow[u]=q,n.directionalShadowMap[u]=U,n.directionalShadowMatrix[u]=E.shadow.matrix,S++}n.directional[u]=V,u++}else if(E.isSpotLight){let V=e.get(E);V.position.setFromMatrixPosition(E.matrixWorld),V.color.copy(L).multiplyScalar(F),V.distance=z,V.coneCos=Math.cos(E.angle),V.penumbraCos=Math.cos(E.angle*(1-E.penumbra)),V.decay=E.decay,n.spot[v]=V;let G=E.shadow;if(E.map&&(n.spotLightMap[y]=E.map,y++,G.updateMatrices(E),E.castShadow&&A++),n.spotLightMatrix[v]=G.matrix,E.castShadow){let q=t.get(E);q.shadowIntensity=G.intensity,q.shadowBias=G.bias,q.shadowNormalBias=G.normalBias,q.shadowRadius=G.radius,q.shadowMapSize=G.mapSize,n.spotShadow[v]=q,n.spotShadowMap[v]=U,x++}v++}else if(E.isRectAreaLight){let V=e.get(E);V.color.copy(L).multiplyScalar(F),V.halfWidth.set(E.width*.5,0,0),V.halfHeight.set(0,E.height*.5,0),n.rectArea[M]=V,M++}else if(E.isPointLight){let V=e.get(E);if(V.color.copy(E.color).multiplyScalar(E.intensity),V.distance=E.distance,V.decay=E.decay,E.castShadow){let G=E.shadow,q=t.get(E);q.shadowIntensity=G.intensity,q.shadowBias=G.bias,q.shadowNormalBias=G.normalBias,q.shadowRadius=G.radius,q.shadowMapSize=G.mapSize,q.shadowCameraNear=G.camera.near,q.shadowCameraFar=G.camera.far,n.pointShadow[m]=q,n.pointShadowMap[m]=U,n.pointShadowMatrix[m]=E.shadow.matrix,w++}n.point[m]=V,m++}else if(E.isHemisphereLight){let V=e.get(E);V.skyColor.copy(E.color).multiplyScalar(F),V.groundColor.copy(E.groundColor).multiplyScalar(F),n.hemi[_]=V,_++}}M>0&&(i.has("OES_texture_float_linear")===!0?(n.rectAreaLTC1=_e.LTC_FLOAT_1,n.rectAreaLTC2=_e.LTC_FLOAT_2):(n.rectAreaLTC1=_e.LTC_HALF_1,n.rectAreaLTC2=_e.LTC_HALF_2)),n.ambient[0]=d,n.ambient[1]=f,n.ambient[2]=h;let T=n.hash;(T.sunLength!==p||T.directionalLength!==u||T.pointLength!==m||T.spotLength!==v||T.rectAreaLength!==M||T.hemiLength!==_||T.numSunShadows!==b||T.numDirectionalShadows!==S||T.numPointShadows!==w||T.numSpotShadows!==x||T.numSpotMaps!==y)&&(n.sun.length=p,n.directional.length=u,n.spot.length=v,n.rectArea.length=M,n.point.length=m,n.hemi.length=_,n.sunShadow.length=b,n.sunShadowMap.length=b,n.sunShadowMatrix.length=g,n.sunShadowCascade.length=g,n.directionalShadow.length=S,n.directionalShadowMap.length=S,n.directionalShadowMatrix.length=S,n.pointShadow.length=w,n.pointShadowMap.length=w,n.pointShadowMatrix.length=w,n.spotShadow.length=x,n.spotShadowMap.length=x,n.spotLightMatrix.length=x+y-A,n.spotLightMap.length=y,n.numSpotLightShadowsWithMaps=A,T.sunLength=p,T.directionalLength=u,T.pointLength=m,T.spotLength=v,T.rectAreaLength=M,T.hemiLength=_,T.numSunShadows=b,T.numDirectionalShadows=S,T.numPointShadows=w,T.numSpotShadows=x,T.numSpotMaps=y,n.version=$2++)}function c(l,d){let f=0,h=0,p=0,b=0,g=0,u=0,m=d.matrixWorldInverse;for(let v=0,M=l.length;v<M;v++){let _=l[v];if(_.isSunLight){let S=n.sun[f];S.direction.setFromMatrixPosition(_.matrixWorld),S.direction.transformDirection(m),f++}else if(_.isDirectionalLight){let S=n.directional[h];S.direction.setFromMatrixPosition(_.matrixWorld),a.setFromMatrixPosition(_.target.matrixWorld),S.direction.sub(a),S.direction.transformDirection(m),h++}else if(_.isSpotLight){let S=n.spot[b];S.position.setFromMatrixPosition(_.matrixWorld),S.position.applyMatrix4(m),S.direction.setFromMatrixPosition(_.matrixWorld),a.setFromMatrixPosition(_.target.matrixWorld),S.direction.sub(a),S.direction.transformDirection(m),b++}else if(_.isRectAreaLight){let S=n.rectArea[g];S.position.setFromMatrixPosition(_.matrixWorld),S.position.applyMatrix4(m),s.identity(),r.copy(_.matrixWorld),r.premultiply(m),s.extractRotation(r),S.halfWidth.set(_.width*.5,0,0),S.halfHeight.set(0,_.height*.5,0),S.halfWidth.applyMatrix4(s),S.halfHeight.applyMatrix4(s),g++}else if(_.isPointLight){let S=n.point[p];S.position.setFromMatrixPosition(_.matrixWorld),S.position.applyMatrix4(m),p++}else if(_.isHemisphereLight){let S=n.hemi[u];S.direction.setFromMatrixPosition(_.matrixWorld),S.direction.transformDirection(m),u++}}}return{setup:o,setupView:c,state:n}}function Bp(i){let e=new ty(i),t=[],n=[],a=[];function r(f){d.camera=f,t.length=0,n.length=0,a.length=0}function s(f){f.isLightProbeGrid?a.push(f):t.push(f)}function o(f){n.push(f)}function c(){e.setup(t),a.sort((f,h)=>f.priority-h.priority||f.id-h.id)}function l(f){e.setupView(t,f)}let d={lightsArray:t,shadowsArray:n,lightProbeGridArray:a,camera:null,lights:e,transmissionRenderTarget:{},textureUnits:0};return{init:r,state:d,setupLights:c,setupLightsView:l,pushLight:s,pushShadow:o}}function ny(i){let e=new WeakMap;function t(a,r=0){let s=e.get(a),o;return s===void 0?(o=new Bp(i),e.set(a,[o])):r>=s.length?(o=new Bp(i),s.push(o)):o=s[r],o}function n(){e=new WeakMap}return{get:t,dispose:n}}var iy=`void main() {
	gl_Position = vec4( position, 1.0 );
}`,ay=`uniform sampler2D shadow_pass;
uniform vec2 resolution;
uniform float radius;
void main() {
	const float samples = float( VSM_SAMPLES );
	float mean = 0.0;
	float squared_mean = 0.0;
	float uvStride = samples <= 1.0 ? 0.0 : 2.0 / ( samples - 1.0 );
	float uvStart = samples <= 1.0 ? 0.0 : - 1.0;
	for ( float i = 0.0; i < samples; i ++ ) {
		float uvOffset = uvStart + i * uvStride;
		#ifdef HORIZONTAL_PASS
			vec2 distribution = textureLod( shadow_pass, ( gl_FragCoord.xy + vec2( uvOffset, 0.0 ) * radius ) / resolution, 0.0 ).rg;
			mean += distribution.x;
			squared_mean += distribution.y * distribution.y + distribution.x * distribution.x;
		#else
			float depth = textureLod( shadow_pass, ( gl_FragCoord.xy + vec2( 0.0, uvOffset ) * radius ) / resolution, 0.0 ).r;
			mean += depth;
			squared_mean += depth * depth;
		#endif
	}
	mean = mean / samples;
	squared_mean = squared_mean / samples;
	float std_dev = sqrt( max( 0.0, squared_mean - mean * mean ) );
	gl_FragColor = vec4( mean, std_dev, 0.0, 1.0 );
}`,ry=[new N(1,0,0),new N(-1,0,0),new N(0,1,0),new N(0,-1,0),new N(0,0,1),new N(0,0,-1)],sy=[new N(0,-1,0),new N(0,-1,0),new N(0,0,1),new N(0,0,-1),new N(0,-1,0),new N(0,-1,0)],zp=new Ue,Ro=new N,wh=new N;function oy(i,e,t){let n=new Pa,a=new Be,r=new Be,s=new je,o=new ss,c=new Oc,l={},d=t.maxTextureSize,f={[Bi]:Mn,[Mn]:Bi,[yt]:yt},h=new Pt({defines:{VSM_SAMPLES:8},uniforms:{shadow_pass:{value:null},resolution:{value:new Be},radius:{value:4}},vertexShader:iy,fragmentShader:ay}),p=h.clone();p.defines.HORIZONTAL_PASS=1;let b=new St;b.setAttribute("position",new ut(new Float32Array([-1,-1,.5,3,-1,.5,-1,3,.5]),3));let g=new Tt(b,h),u=this;this.enabled=!1,this.autoUpdate=!0,this.needsUpdate=!1,this.type=lr;let m=this.type;this.render=function(w,x,y){if(u.enabled===!1||u.autoUpdate===!1&&u.needsUpdate===!1||w.length===0)return;this.type===Ou&&(Oe("WebGLShadowMap: PCFSoftShadowMap has been removed. Using PCFShadowMap instead."),this.type=lr);let A=i.getRenderTarget(),T=i.getActiveCubeFace(),I=i.getActiveMipmapLevel(),k=i.state;k.setBlending(dr),k.buffers.depth.getReversed()===!0?k.buffers.color.setClear(0,0,0,0):k.buffers.color.setClear(1,1,1,1),k.buffers.depth.setTest(!0),k.setScissorTest(!1);let E=m!==this.type;E&&x.traverse(function(L){L.material&&(Array.isArray(L.material)?L.material.forEach(F=>F.needsUpdate=!0):L.material.needsUpdate=!0)});for(let L=0,F=w.length;L<F;L++){let z=w[L],U=z.shadow;if(U===void 0){Oe("WebGLShadowMap:",z,"has no shadow.");continue}if(U.autoUpdate===!1&&U.needsUpdate===!1)continue;a.copy(U.mapSize);let V=U.getFrameExtents();a.multiply(V),r.copy(U.mapSize),(a.x>d||a.y>d)&&(a.x>d&&(r.x=Math.floor(d/V.x),a.x=r.x*V.x,U.mapSize.x=r.x),a.y>d&&(r.y=Math.floor(d/V.y),a.y=r.y*V.y,U.mapSize.y=r.y));let G=i.state.buffers.depth.getReversed();if(U.camera._reversedDepth=G,U.map===null||E===!0){if(U.map!==null&&(U.map.depthTexture!==null&&(U.map.depthTexture.dispose(),U.map.depthTexture=null),U.map.dispose()),this.type===ls){if(z.isPointLight){Oe("WebGLShadowMap: VSM shadow maps are not supported for PointLights. Use PCF or BasicShadowMap instead.");continue}U.map=new dn(a.x,a.y,{format:Gi,type:wn,minFilter:Vt,magFilter:Vt,generateMipmaps:!1}),U.map.texture.name=z.name+".shadowMap",U.map.depthTexture=new $n(a.x,a.y,Wn),U.map.depthTexture.name=z.name+".shadowMapDepth",U.map.depthTexture.format=Di,U.map.depthTexture.compareFunction=null,U.map.depthTexture.minFilter=bt,U.map.depthTexture.magFilter=bt}else z.isPointLight?(U.map=new ur(a.x),U.map.depthTexture=new so(a.x,jn)):(U.map=new dn(a.x,a.y),U.map.depthTexture=new $n(a.x,a.y,jn)),U.map.depthTexture.name=z.name+".shadowMap",U.map.depthTexture.format=Di,this.type===lr?(U.map.depthTexture.compareFunction=G?hh:dh,U.map.depthTexture.minFilter=Vt,U.map.depthTexture.magFilter=Vt):(U.map.depthTexture.compareFunction=null,U.map.depthTexture.minFilter=bt,U.map.depthTexture.magFilter=bt);U.camera.updateProjectionMatrix()}U.map.isWebGLCubeRenderTarget!==!0&&(U.map.width!==a.x||U.map.height!==a.y)&&U.map.setSize(a.x,a.y);let q=U.map.isWebGLCubeRenderTarget?6:U.getViewportCount();z.isPointLight!==!0&&U.updateMatrices(z,y);let te=(U.camera.layers.mask&4294967294)!==0?U.camera.layers:y.layers;for(let ie=0;ie<q;ie++){let Le=U.getCamera(ie);if(z.isPointLight){let K=U.camera,ce=U.matrix,he=z.distance||K.far;he!==K.far&&(K.far=he,K.updateProjectionMatrix()),Ro.setFromMatrixPosition(z.matrixWorld),K.position.copy(Ro),wh.copy(K.position),wh.add(ry[ie]),K.up.copy(sy[ie]),K.lookAt(wh),K.updateMatrixWorld(),ce.makeTranslation(-Ro.x,-Ro.y,-Ro.z),zp.multiplyMatrices(K.projectionMatrix,K.matrixWorldInverse),U._frustum.setFromProjectionMatrix(zp,K.coordinateSystem,K.reversedDepth)}if(U.map.isWebGLCubeRenderTarget)i.setRenderTarget(U.map,ie),i.clear();else{ie===0&&(i.setRenderTarget(U.map),i.clear());let K=U.getViewport(ie);s.set(r.x*K.x,r.y*K.y,r.x*K.z,r.y*K.w),k.viewport(s)}n=U.getFrustum(ie),_(x,y,Le,z,te,this.type)}U.isPointLightShadow!==!0&&this.type===ls&&v(U,y),U.needsUpdate=!1}m=this.type,u.needsUpdate=!1,i.setRenderTarget(A,T,I)};function v(w,x){let y=e.update(g);h.defines.VSM_SAMPLES!==w.blurSamples&&(h.defines.VSM_SAMPLES=w.blurSamples,p.defines.VSM_SAMPLES=w.blurSamples,h.needsUpdate=!0,p.needsUpdate=!0),w.mapPass===null?w.mapPass=new dn(a.x,a.y,{format:Gi,type:wn}):(w.mapPass.width!==w.map.width||w.mapPass.height!==w.map.height)&&w.mapPass.setSize(w.map.width,w.map.height),h.uniforms.shadow_pass.value=w.map.depthTexture,h.uniforms.resolution.value.set(w.map.width,w.map.height),h.uniforms.radius.value=w.radius,i.setRenderTarget(w.mapPass),i.clear(),i.renderBufferDirect(x,null,y,h,g,null),p.uniforms.shadow_pass.value=w.mapPass.texture,p.uniforms.resolution.value.set(w.map.width,w.map.height),p.uniforms.radius.value=w.radius,i.setRenderTarget(w.map),i.clear(),i.renderBufferDirect(x,null,y,p,g,null)}function M(w,x,y,A){let T=null,I=y.isPointLight===!0?w.customDistanceMaterial:w.customDepthMaterial;if(I!==void 0)T=I;else if(T=y.isPointLight===!0?c:o,i.localClippingEnabled&&x.clipShadows===!0&&Array.isArray(x.clippingPlanes)&&x.clippingPlanes.length!==0||x.displacementMap&&x.displacementScale!==0||x.alphaMap&&x.alphaTest>0||x.map&&x.alphaTest>0||x.alphaToCoverage===!0){let k=T.uuid,E=x.uuid,L=l[k];L===void 0&&(L={},l[k]=L);let F=L[E];F===void 0&&(F=T.clone(),L[E]=F,x.addEventListener("dispose",S)),T=F}if(T.visible=x.visible,T.wireframe=x.wireframe,A===ls?T.side=x.shadowSide!==null?x.shadowSide:x.side:T.side=x.shadowSide!==null?x.shadowSide:f[x.side],T.alphaMap=x.alphaMap,T.alphaTest=x.alphaToCoverage===!0?.5:x.alphaTest,T.map=x.map,T.clipShadows=x.clipShadows,T.clippingPlanes=x.clippingPlanes,T.clipIntersection=x.clipIntersection,T.displacementMap=x.displacementMap,T.displacementScale=x.displacementScale,T.displacementBias=x.displacementBias,T.wireframeLinewidth=x.wireframeLinewidth,T.linewidth=x.linewidth,y.isPointLight===!0&&T.isMeshDistanceMaterial===!0){let k=i.properties.get(T);k.light=y}return T}function _(w,x,y,A,T,I){if(w.visible===!1)return;if(w.layers.test(T)&&(w.isMesh||w.isLine||w.isPoints)&&(w.castShadow||w.receiveShadow&&I===ls)&&(!w.frustumCulled||w.intersectsFrustum(n))){w.modelViewMatrix.multiplyMatrices(y.matrixWorldInverse,w.matrixWorld);let L=e.update(w),F=w.material;if(Array.isArray(F)){let z=L.groups;for(let U=0,V=z.length;U<V;U++){let G=z[U],q=F[G.materialIndex];if(q&&q.visible){let te=M(w,q,A,I);w.onBeforeShadow(i,w,x,y,L,te,G),i.renderBufferDirect(y,null,L,te,w,G),w.onAfterShadow(i,w,x,y,L,te,G)}}}else if(F.visible){let z=M(w,F,A,I);w.onBeforeShadow(i,w,x,y,L,z,null),i.renderBufferDirect(y,null,L,z,w,null),w.onAfterShadow(i,w,x,y,L,z,null)}}let E=w.children;for(let L=0,F=E.length;L<F;L++)_(E[L],x,y,A,T,I)}function S(w){w.target.removeEventListener("dispose",S);for(let y in l){let A=l[y],T=w.target.uuid;T in A&&(A[T].dispose(),delete A[T])}}}function cy(i,e){function t(){let D=!1,Z=new je,se=null,de=new je(0,0,0,0);return{setMask:function(be){se!==be&&!D&&(i.colorMask(be,be,be,be),se=be)},setLocked:function(be){D=be},setClear:function(be,Me,Ne,oe,Ze){Ze===!0&&(be*=oe,Me*=oe,Ne*=oe),Z.set(be,Me,Ne,oe),de.equals(Z)===!1&&(i.clearColor(be,Me,Ne,oe),de.copy(Z))},reset:function(){D=!1,se=null,de.set(-1,0,0,0)}}}function n(){let D=!1,Z=!1,se=null,de=null,be=null;return{setReversed:function(Me){if(Z!==Me){let Ne=e.get("EXT_clip_control");Me?Ne.clipControlEXT(Ne.LOWER_LEFT_EXT,Ne.ZERO_TO_ONE_EXT):Ne.clipControlEXT(Ne.LOWER_LEFT_EXT,Ne.NEGATIVE_ONE_TO_ONE_EXT),Z=Me;let oe=be;be=null,this.setClear(oe)}},getReversed:function(){return Z},setTest:function(Me){Me?le(i.DEPTH_TEST):Te(i.DEPTH_TEST)},setMask:function(Me){se!==Me&&!D&&(i.depthMask(Me),se=Me)},setFunc:function(Me){if(Z&&(Me=bp[Me]),de!==Me){switch(Me){case Sc:i.depthFunc(i.NEVER);break;case Ac:i.depthFunc(i.ALWAYS);break;case Tc:i.depthFunc(i.LESS);break;case Xr:i.depthFunc(i.LEQUAL);break;case Ec:i.depthFunc(i.EQUAL);break;case Rc:i.depthFunc(i.GEQUAL);break;case Cc:i.depthFunc(i.GREATER);break;case Ic:i.depthFunc(i.NOTEQUAL);break;default:i.depthFunc(i.LEQUAL)}de=Me}},setLocked:function(Me){D=Me},setClear:function(Me){be!==Me&&(be=Me,Z&&(Me=1-Me),i.clearDepth(Me))},reset:function(){D=!1,se=null,de=null,be=null,Z=!1}}}function a(){let D=!1,Z=null,se=null,de=null,be=null,Me=null,Ne=null,oe=null,Ze=null;return{setTest:function(Ie){D||(Ie?le(i.STENCIL_TEST):Te(i.STENCIL_TEST))},setMask:function(Ie){Z!==Ie&&!D&&(i.stencilMask(Ie),Z=Ie)},setFunc:function(Ie,ve,Ke){(se!==Ie||de!==ve||be!==Ke)&&(i.stencilFunc(Ie,ve,Ke),se=Ie,de=ve,be=Ke)},setOp:function(Ie,ve,Ke){(Me!==Ie||Ne!==ve||oe!==Ke)&&(i.stencilOp(Ie,ve,Ke),Me=Ie,Ne=ve,oe=Ke)},setLocked:function(Ie){D=Ie},setClear:function(Ie){Ze!==Ie&&(i.clearStencil(Ie),Ze=Ie)},reset:function(){D=!1,Z=null,se=null,de=null,be=null,Me=null,Ne=null,oe=null,Ze=null}}}let r=new t,s=new n,o=new a,c={},l=new WeakMap,d={},f={},h={},p=new WeakMap,b=[],g=null,u=!1,m=null,v=null,M=null,_=null,S=null,w=null,x=null,y=new Pe(0,0,0),A=0,T=!1,I=null,k=null,E=null,L=null,F=null,z=i.getParameter(i.MAX_COMBINED_TEXTURE_IMAGE_UNITS),U=!1,V=0,G=i.getParameter(i.VERSION);G.indexOf("WebGL")!==-1?(V=parseFloat(/^WebGL (\d)/.exec(G)[1]),U=V>=1):G.indexOf("OpenGL ES")!==-1&&(V=parseFloat(/^OpenGL ES (\d)/.exec(G)[1]),U=V>=2);let q=null,te={},ie=i.getParameter(i.SCISSOR_BOX),Le=i.getParameter(i.VIEWPORT),K=new je().fromArray(ie),ce=new je().fromArray(Le);function he(D,Z,se,de){let be=new Uint8Array(4),Me=i.createTexture();i.bindTexture(D,Me),i.texParameteri(D,i.TEXTURE_MIN_FILTER,i.NEAREST),i.texParameteri(D,i.TEXTURE_MAG_FILTER,i.NEAREST);for(let Ne=0;Ne<se;Ne++)D===i.TEXTURE_3D||D===i.TEXTURE_2D_ARRAY?i.texImage3D(Z,0,i.RGBA,1,1,de,0,i.RGBA,i.UNSIGNED_BYTE,be):i.texImage2D(Z+Ne,0,i.RGBA,1,1,0,i.RGBA,i.UNSIGNED_BYTE,be);return Me}let Ee={};Ee[i.TEXTURE_2D]=he(i.TEXTURE_2D,i.TEXTURE_2D,1),Ee[i.TEXTURE_CUBE_MAP]=he(i.TEXTURE_CUBE_MAP,i.TEXTURE_CUBE_MAP_POSITIVE_X,6),Ee[i.TEXTURE_2D_ARRAY]=he(i.TEXTURE_2D_ARRAY,i.TEXTURE_2D_ARRAY,1,1),Ee[i.TEXTURE_3D]=he(i.TEXTURE_3D,i.TEXTURE_3D,1,1),r.setClear(0,0,0,1),s.setClear(1),o.setClear(0),le(i.DEPTH_TEST),s.setFunc(Xr),fe(!1),et(jd),le(i.CULL_FACE),Ce(dr);function le(D){d[D]!==!0&&(i.enable(D),d[D]=!0)}function Te(D){d[D]!==!1&&(i.disable(D),d[D]=!1)}function ht(D,Z){return D===i.FRAMEBUFFER?h[i.DRAW_FRAMEBUFFER]===Z&&h[i.READ_FRAMEBUFFER]===Z?!1:(i.bindFramebuffer(i.FRAMEBUFFER,Z),h[i.DRAW_FRAMEBUFFER]=Z,h[i.READ_FRAMEBUFFER]=Z,!0):h[D]===Z?!1:(i.bindFramebuffer(D,Z),h[D]=Z,!0)}function re(D){return D===i.FRAMEBUFFER&&(D=i.DRAW_FRAMEBUFFER),h[D]||null}function ze(D,Z){let se=b,de=!1;if(D){se=p.get(Z),se===void 0&&(se=[],p.set(Z,se));let be=D.textures;if(se.length!==be.length||se[0]!==i.COLOR_ATTACHMENT0){for(let Me=0,Ne=be.length;Me<Ne;Me++)se[Me]=i.COLOR_ATTACHMENT0+Me;se.length=be.length,de=!0}}else se[0]!==i.BACK&&(se[0]=i.BACK,de=!0);de&&i.drawBuffers(se)}function it(D){return g!==D?(i.useProgram(D),g=D,!0):!1}let Fe={[ba]:i.FUNC_ADD,[Bu]:i.FUNC_SUBTRACT,[zu]:i.FUNC_REVERSE_SUBTRACT};Fe[Hu]=i.MIN,Fe[Gu]=i.MAX;let nt={[Vu]:i.ZERO,[bo]:i.ONE,[ju]:i.SRC_COLOR,[Xd]:i.SRC_ALPHA,[Yu]:i.SRC_ALPHA_SATURATE,[Ku]:i.DST_COLOR,[qu]:i.DST_ALPHA,[Wu]:i.ONE_MINUS_SRC_COLOR,[Kd]:i.ONE_MINUS_SRC_ALPHA,[Ju]:i.ONE_MINUS_DST_COLOR,[Xu]:i.ONE_MINUS_DST_ALPHA,[Zu]:i.CONSTANT_COLOR,[Qu]:i.ONE_MINUS_CONSTANT_COLOR,[$u]:i.CONSTANT_ALPHA,[ep]:i.ONE_MINUS_CONSTANT_ALPHA};function Ce(D,Z,se,de,be,Me,Ne,oe,Ze,Ie){if(D===dr){u===!0&&(Te(i.BLEND),u=!1);return}if(u===!1&&(le(i.BLEND),u=!0),D!==Xc){if(D!==m||Ie!==T){if((v!==ba||S!==ba)&&(i.blendEquation(i.FUNC_ADD),v=ba,S=ba),Ie)switch(D){case ds:i.blendFuncSeparate(i.ONE,i.ONE_MINUS_SRC_ALPHA,i.ONE,i.ONE_MINUS_SRC_ALPHA);break;case mo:i.blendFunc(i.ONE,i.ONE);break;case Wd:i.blendFuncSeparate(i.ZERO,i.ONE_MINUS_SRC_COLOR,i.ZERO,i.ONE);break;case qd:i.blendFuncSeparate(i.DST_COLOR,i.ONE_MINUS_SRC_ALPHA,i.ZERO,i.ONE);break;default:Je("WebGLState: Invalid blending: ",D);break}else switch(D){case ds:i.blendFuncSeparate(i.SRC_ALPHA,i.ONE_MINUS_SRC_ALPHA,i.ONE,i.ONE_MINUS_SRC_ALPHA);break;case mo:i.blendFuncSeparate(i.SRC_ALPHA,i.ONE,i.ONE,i.ONE);break;case Wd:Je("WebGLState: SubtractiveBlending requires material.premultipliedAlpha = true");break;case qd:Je("WebGLState: MultiplyBlending requires material.premultipliedAlpha = true");break;default:Je("WebGLState: Invalid blending: ",D);break}M=null,_=null,w=null,x=null,y.set(0,0,0),A=0,m=D,T=Ie}return}be=be||Z,Me=Me||se,Ne=Ne||de,(Z!==v||be!==S)&&(i.blendEquationSeparate(Fe[Z],Fe[be]),v=Z,S=be),(se!==M||de!==_||Me!==w||Ne!==x)&&(i.blendFuncSeparate(nt[se],nt[de],nt[Me],nt[Ne]),M=se,_=de,w=Me,x=Ne),(oe.equals(y)===!1||Ze!==A)&&(i.blendColor(oe.r,oe.g,oe.b,Ze),y.copy(oe),A=Ze),m=D,T=!1}function He(D,Z){D.side===yt?Te(i.CULL_FACE):le(i.CULL_FACE);let se=D.side===Mn;Z&&(se=!se),fe(se),D.blending===ds&&D.transparent===!1?Ce(dr):Ce(D.blending,D.blendEquation,D.blendSrc,D.blendDst,D.blendEquationAlpha,D.blendSrcAlpha,D.blendDstAlpha,D.blendColor,D.blendAlpha,D.premultipliedAlpha),s.setFunc(D.depthFunc),s.setTest(D.depthTest),s.setMask(D.depthWrite),r.setMask(D.colorWrite);let de=D.stencilWrite;o.setTest(de),de&&(o.setMask(D.stencilWriteMask),o.setFunc(D.stencilFunc,D.stencilRef,D.stencilFuncMask),o.setOp(D.stencilFail,D.stencilZFail,D.stencilZPass)),Ct(D.polygonOffset,D.polygonOffsetFactor,D.polygonOffsetUnits),D.alphaToCoverage===!0?le(i.SAMPLE_ALPHA_TO_COVERAGE):Te(i.SAMPLE_ALPHA_TO_COVERAGE)}function fe(D){I!==D&&(D?i.frontFace(i.CW):i.frontFace(i.CCW),I=D)}function et(D){D!==Nu?(le(i.CULL_FACE),D!==k&&(D===jd?i.cullFace(i.BACK):D===Uu?i.cullFace(i.FRONT):i.cullFace(i.FRONT_AND_BACK))):Te(i.CULL_FACE),k=D}function Rt(D){D!==E&&(U&&i.lineWidth(D),E=D)}function Ct(D,Z,se){D?(le(i.POLYGON_OFFSET_FILL),(L!==Z||F!==se)&&(L=Z,F=se,s.getReversed()&&(Z=-Z,se=-se),i.polygonOffset(Z,se))):Te(i.POLYGON_OFFSET_FILL)}function Gt(D){D?le(i.SCISSOR_TEST):Te(i.SCISSOR_TEST)}function Xt(D){D===void 0&&(D=i.TEXTURE0+z-1),q!==D&&(i.activeTexture(D),q=D)}function B(D,Z,se){se===void 0&&(q===null?se=i.TEXTURE0+z-1:se=q);let de=te[se];de===void 0&&(de={type:void 0,texture:void 0},te[se]=de),(de.type!==D||de.texture!==Z)&&(q!==se&&(i.activeTexture(se),q=se),i.bindTexture(D,Z||Ee[D]),de.type=D,de.texture=Z)}function Kt(){let D=te[q];D!==void 0&&D.type!==void 0&&(i.bindTexture(D.type,null),D.type=void 0,D.texture=void 0)}function vt(){try{i.compressedTexImage2D(...arguments)}catch(D){Je("WebGLState:",D)}}function mt(){try{i.compressedTexImage3D(...arguments)}catch(D){Je("WebGLState:",D)}}function ue(){try{i.texSubImage2D(...arguments)}catch(D){Je("WebGLState:",D)}}function Dt(){try{i.texSubImage3D(...arguments)}catch(D){Je("WebGLState:",D)}}function Ge(){try{i.compressedTexSubImage2D(...arguments)}catch(D){Je("WebGLState:",D)}}function We(){try{i.compressedTexSubImage3D(...arguments)}catch(D){Je("WebGLState:",D)}}function P(){try{i.texStorage2D(...arguments)}catch(D){Je("WebGLState:",D)}}function R(){try{i.texStorage3D(...arguments)}catch(D){Je("WebGLState:",D)}}function j(){try{i.texImage2D(...arguments)}catch(D){Je("WebGLState:",D)}}function ae(){try{i.texImage3D(...arguments)}catch(D){Je("WebGLState:",D)}}function ee(D){return f[D]!==void 0?f[D]:i.getParameter(D)}function me(D,Z){f[D]!==Z&&(i.pixelStorei(D,Z),f[D]=Z)}function pe(D){K.equals(D)===!1&&(i.scissor(D.x,D.y,D.z,D.w),K.copy(D))}function Q(D){ce.equals(D)===!1&&(i.viewport(D.x,D.y,D.z,D.w),ce.copy(D))}function Y(D,Z){let se=l.get(Z);se===void 0&&(se=new WeakMap,l.set(Z,se));let de=se.get(D);de===void 0&&(de=i.getUniformBlockIndex(Z,D.name),i.uniformBlockBinding(Z,de,de),se.set(D,de))}function ge(D,Z,se){let be=l.get(Z).get(D);c[be]!==se&&(i.bindBufferBase(i.UNIFORM_BUFFER,be,se),c[be]=se)}function Re(){i.disable(i.BLEND),i.disable(i.CULL_FACE),i.disable(i.DEPTH_TEST),i.disable(i.POLYGON_OFFSET_FILL),i.disable(i.SCISSOR_TEST),i.disable(i.STENCIL_TEST),i.disable(i.SAMPLE_ALPHA_TO_COVERAGE),i.blendEquation(i.FUNC_ADD),i.blendFunc(i.ONE,i.ZERO),i.blendFuncSeparate(i.ONE,i.ZERO,i.ONE,i.ZERO),i.blendColor(0,0,0,0),i.colorMask(!0,!0,!0,!0),i.clearColor(0,0,0,0),i.depthMask(!0),i.depthFunc(i.LESS),s.setReversed(!1),i.clearDepth(1),i.stencilMask(4294967295),i.stencilFunc(i.ALWAYS,0,4294967295),i.stencilOp(i.KEEP,i.KEEP,i.KEEP),i.clearStencil(0),i.cullFace(i.BACK),i.frontFace(i.CCW),i.polygonOffset(0,0),i.activeTexture(i.TEXTURE0),i.bindFramebuffer(i.FRAMEBUFFER,null),i.bindFramebuffer(i.DRAW_FRAMEBUFFER,null),i.bindFramebuffer(i.READ_FRAMEBUFFER,null),i.useProgram(null),i.lineWidth(1),i.scissor(0,0,i.canvas.width,i.canvas.height),i.viewport(0,0,i.canvas.width,i.canvas.height),i.pixelStorei(i.PACK_ALIGNMENT,4),i.pixelStorei(i.UNPACK_ALIGNMENT,4),i.pixelStorei(i.UNPACK_FLIP_Y_WEBGL,!1),i.pixelStorei(i.UNPACK_PREMULTIPLY_ALPHA_WEBGL,!1),i.pixelStorei(i.UNPACK_COLORSPACE_CONVERSION_WEBGL,i.BROWSER_DEFAULT_WEBGL),i.pixelStorei(i.PACK_ROW_LENGTH,0),i.pixelStorei(i.PACK_SKIP_PIXELS,0),i.pixelStorei(i.PACK_SKIP_ROWS,0),i.pixelStorei(i.UNPACK_ROW_LENGTH,0),i.pixelStorei(i.UNPACK_IMAGE_HEIGHT,0),i.pixelStorei(i.UNPACK_SKIP_PIXELS,0),i.pixelStorei(i.UNPACK_SKIP_ROWS,0),i.pixelStorei(i.UNPACK_SKIP_IMAGES,0),d={},f={},q=null,te={},h={},c={},p=new WeakMap,b=[],g=null,u=!1,m=null,v=null,M=null,_=null,S=null,w=null,x=null,y=new Pe(0,0,0),A=0,T=!1,I=null,k=null,E=null,L=null,F=null,K.set(0,0,i.canvas.width,i.canvas.height),ce.set(0,0,i.canvas.width,i.canvas.height),r.reset(),s.reset(),o.reset()}return{buffers:{color:r,depth:s,stencil:o},enable:le,disable:Te,bindFramebuffer:ht,getBoundFramebuffer:re,drawBuffers:ze,useProgram:it,setBlending:Ce,setMaterial:He,setFlipSided:fe,setCullFace:et,setLineWidth:Rt,setPolygonOffset:Ct,setScissorTest:Gt,activeTexture:Xt,bindTexture:B,unbindTexture:Kt,compressedTexImage2D:vt,compressedTexImage3D:mt,texImage2D:j,texImage3D:ae,pixelStorei:me,getParameter:ee,updateUBOMapping:Y,uniformBlockBinding:ge,texStorage2D:P,texStorage3D:R,texSubImage2D:ue,texSubImage3D:Dt,compressedTexSubImage2D:Ge,compressedTexSubImage3D:We,scissor:pe,viewport:Q,reset:Re}}function ly(i,e,t,n,a,r,s){let o=e.has("WEBGL_multisampled_render_to_texture")?e.get("WEBGL_multisampled_render_to_texture"):null,c=typeof navigator>"u"?!1:/OculusBrowser/g.test(navigator.userAgent),l=new Be,d=new WeakMap,f=new Set,h,p=new WeakMap,b=new Set,g=new FinalizationRegistry(P=>b.delete(P)),u=!1;try{u=typeof OffscreenCanvas<"u"&&new OffscreenCanvas(1,1).getContext("2d")!==null}catch{}function m(P,R){return u?new OffscreenCanvas(P,R):Yr("canvas")}function v(P,R,j){let ae=1,ee=We(P);if((ee.width>j||ee.height>j)&&(ae=j/Math.max(ee.width,ee.height)),ae<1)if(typeof HTMLImageElement<"u"&&P instanceof HTMLImageElement||typeof HTMLCanvasElement<"u"&&P instanceof HTMLCanvasElement||typeof ImageBitmap<"u"&&P instanceof ImageBitmap||typeof VideoFrame<"u"&&P instanceof VideoFrame){let me=Math.floor(ae*ee.width),pe=Math.floor(ae*ee.height);h===void 0&&(h=m(me,pe));let Q=R?m(me,pe):h;return Q.width=me,Q.height=pe,Q.getContext("2d").drawImage(P,0,0,me,pe),Oe("WebGLRenderer: Texture has been resized from ("+ee.width+"x"+ee.height+") to ("+me+"x"+pe+")."),Q}else return"data"in P&&Oe("WebGLRenderer: Image in DataTexture is too big ("+ee.width+"x"+ee.height+")."),P;return P}function M(P){return P.type===Wn&&(e.has("OES_texture_float_linear")===!1||e.has("EXT_color_buffer_float")===!1)?!1:P.generateMipmaps}function _(P){i.generateMipmap(P)}function S(P){return P.isWebGLCubeRenderTarget?i.TEXTURE_CUBE_MAP:P.isWebGL3DRenderTarget?i.TEXTURE_3D:P.isWebGLArrayRenderTarget||P.isCompressedArrayTexture?i.TEXTURE_2D_ARRAY:i.TEXTURE_2D}function w(P,R,j,ae,ee,me=!1){if(P!==null){if(i[P]!==void 0)return i[P];Oe("WebGLRenderer: Attempt to use non-existing WebGL internal format '"+P+"'")}let pe;ae&&(pe=e.get("EXT_texture_norm16"),pe||Oe("WebGLRenderer: Unable to use normalized textures without EXT_texture_norm16 extension"));let Q=R;if(R===i.RED&&(j===i.FLOAT&&(Q=i.R32F),j===i.HALF_FLOAT&&(Q=i.R16F),j===i.UNSIGNED_BYTE&&(Q=i.R8),j===i.UNSIGNED_SHORT&&pe&&(Q=pe.R16_EXT),j===i.SHORT&&pe&&(Q=pe.R16_SNORM_EXT)),R===i.RED_INTEGER&&(j===i.UNSIGNED_BYTE&&(Q=i.R8UI),j===i.UNSIGNED_SHORT&&(Q=i.R16UI),j===i.UNSIGNED_INT&&(Q=i.R32UI),j===i.BYTE&&(Q=i.R8I),j===i.SHORT&&(Q=i.R16I),j===i.INT&&(Q=i.R32I)),R===i.RG&&(j===i.FLOAT&&(Q=i.RG32F),j===i.HALF_FLOAT&&(Q=i.RG16F),j===i.UNSIGNED_BYTE&&(Q=i.RG8),j===i.UNSIGNED_SHORT&&pe&&(Q=pe.RG16_EXT),j===i.SHORT&&pe&&(Q=pe.RG16_SNORM_EXT)),R===i.RG_INTEGER&&(j===i.UNSIGNED_BYTE&&(Q=i.RG8UI),j===i.UNSIGNED_SHORT&&(Q=i.RG16UI),j===i.UNSIGNED_INT&&(Q=i.RG32UI),j===i.BYTE&&(Q=i.RG8I),j===i.SHORT&&(Q=i.RG16I),j===i.INT&&(Q=i.RG32I)),R===i.RGB_INTEGER&&(j===i.UNSIGNED_BYTE&&(Q=i.RGB8UI),j===i.UNSIGNED_SHORT&&(Q=i.RGB16UI),j===i.UNSIGNED_INT&&(Q=i.RGB32UI),j===i.BYTE&&(Q=i.RGB8I),j===i.SHORT&&(Q=i.RGB16I),j===i.INT&&(Q=i.RGB32I)),R===i.RGBA_INTEGER&&(j===i.UNSIGNED_BYTE&&(Q=i.RGBA8UI),j===i.UNSIGNED_SHORT&&(Q=i.RGBA16UI),j===i.UNSIGNED_INT&&(Q=i.RGBA32UI),j===i.BYTE&&(Q=i.RGBA8I),j===i.SHORT&&(Q=i.RGBA16I),j===i.INT&&(Q=i.RGBA32I)),R===i.RGB&&(j===i.UNSIGNED_SHORT&&pe&&(Q=pe.RGB16_EXT),j===i.SHORT&&pe&&(Q=pe.RGB16_SNORM_EXT),j===i.UNSIGNED_INT_5_9_9_9_REV&&(Q=i.RGB9_E5),j===i.UNSIGNED_INT_10F_11F_11F_REV&&(Q=i.R11F_G11F_B10F)),R===i.RGBA){let Y=me?Js:rt.getTransfer(ee);j===i.FLOAT&&(Q=i.RGBA32F),j===i.HALF_FLOAT&&(Q=i.RGBA16F),j===i.UNSIGNED_BYTE&&(Q=Y===At?i.SRGB8_ALPHA8:i.RGBA8),j===i.UNSIGNED_SHORT&&pe&&(Q=pe.RGBA16_EXT),j===i.SHORT&&pe&&(Q=pe.RGBA16_SNORM_EXT),j===i.UNSIGNED_SHORT_4_4_4_4&&(Q=i.RGBA4),j===i.UNSIGNED_SHORT_5_5_5_1&&(Q=i.RGB5_A1)}return(Q===i.R16F||Q===i.R32F||Q===i.RG16F||Q===i.RG32F||Q===i.RGBA16F||Q===i.RGBA32F)&&e.get("EXT_color_buffer_float"),Q}function x(P,R){let j;return P?R===null||R===jn||R===hr?j=i.DEPTH24_STENCIL8:R===Wn?j=i.DEPTH32F_STENCIL8:R===fs&&(j=i.DEPTH24_STENCIL8,Oe("DepthTexture: 16 bit depth attachment is not supported with stencil. Using 24-bit attachment.")):R===null||R===jn||R===hr?j=i.DEPTH_COMPONENT24:R===Wn?j=i.DEPTH_COMPONENT32F:R===fs&&(j=i.DEPTH_COMPONENT16),j}function y(P,R){return M(P)===!0||P.isFramebufferTexture&&P.minFilter!==bt&&P.minFilter!==Vt?Math.log2(Math.max(R.width,R.height))+1:P.mipmaps.length>0?P.mipmaps.length:P.isCompressedTexture&&Array.isArray(P.image)?R.mipmaps.length:1}function A(P){let R=new WeakRef(P);n.get(P).__ref=R,b.add(R),g.register(P,R,R)}function T(P){let R=n.get(P).__ref;R!==void 0&&(b.delete(R),g.unregister(R))}function I(P){E(P.target)}function k(P){L(P.target)}function E(P){P.removeEventListener("dispose",I),T(P),z(P),P.isVideoTexture&&d.delete(P),P.isHTMLTexture&&f.delete(P)}function L(P){P.removeEventListener("dispose",k),T(P),V(P)}function F(){for(let P of b){let R=P.deref();R!==void 0&&(R.isRenderTarget===!0?L(R):E(R))}b.clear(),f.clear()}function z(P){let R=n.get(P);if(R.__webglInit===void 0)return;let j=P.source,ae=p.get(j);if(ae){let ee=ae[R.__cacheKey];ee.usedTimes--,ee.usedTimes===0&&U(P),Object.keys(ae).length===0&&p.delete(j)}n.remove(P)}function U(P){let R=n.get(P);i.deleteTexture(R.__webglTexture);let j=P.source,ae=p.get(j);delete ae[R.__cacheKey],s.memory.textures--}function V(P){let R=n.get(P);R.__depthDisposeCallback&&R.__depthDisposeCallback();let j=P.depthTexture;if(j&&j.renderTarget===P&&E(j),P.isWebGLCubeRenderTarget)for(let ee=0;ee<6;ee++){if(Array.isArray(R.__webglFramebuffer[ee]))for(let me=0;me<R.__webglFramebuffer[ee].length;me++)i.deleteFramebuffer(R.__webglFramebuffer[ee][me]);else i.deleteFramebuffer(R.__webglFramebuffer[ee]);R.__webglDepthbuffer&&i.deleteRenderbuffer(R.__webglDepthbuffer[ee])}else{if(Array.isArray(R.__webglFramebuffer))for(let ee=0;ee<R.__webglFramebuffer.length;ee++)i.deleteFramebuffer(R.__webglFramebuffer[ee]);else i.deleteFramebuffer(R.__webglFramebuffer);if(R.__webglDepthbuffer&&i.deleteRenderbuffer(R.__webglDepthbuffer),R.__webglMultisampledFramebuffer&&i.deleteFramebuffer(R.__webglMultisampledFramebuffer),R.__webglColorRenderbuffer)for(let ee=0;ee<R.__webglColorRenderbuffer.length;ee++)R.__webglColorRenderbuffer[ee]&&i.deleteRenderbuffer(R.__webglColorRenderbuffer[ee]);R.__webglDepthRenderbuffer&&i.deleteRenderbuffer(R.__webglDepthRenderbuffer)}let ae=P.textures;for(let ee=0,me=ae.length;ee<me;ee++){let pe=n.get(ae[ee]);pe.__webglTexture&&(i.deleteTexture(pe.__webglTexture),s.memory.textures--),n.remove(ae[ee])}n.remove(P)}let G=0;function q(){G=0}function te(){return G}function ie(P){G=P}function Le(){let P=G;return P>=a.maxTextures&&Oe("WebGLTextures: Trying to use "+(P+1)+" texture units while this GPU supports only "+a.maxTextures),G+=1,P}function K(P){let R=[];return R.push(P.wrapS),R.push(P.wrapT),R.push(P.wrapR||0),R.push(P.magFilter),R.push(P.minFilter),R.push(P.anisotropy),R.push(P.internalFormat),R.push(P.format),R.push(P.type),R.push(P.generateMipmaps),R.push(P.mipmapsAutoUpdate),R.push(P.premultiplyAlpha),R.push(P.flipY),R.push(P.unpackAlignment),R.push(P.colorSpace),R.join()}function ce(P,R){let j=n.get(P);if(P.isVideoTexture&&Dt(P),P.isRenderTargetTexture===!1&&P.isExternalTexture!==!0&&P.version>0&&j.__version!==P.version){let ae=P.image;if(ae===null)Oe("WebGLRenderer: Texture marked for update but no image data found.");else if(ae.complete===!1)Oe("WebGLRenderer: Texture marked for update but image is incomplete");else{Ce(j,P,R);return}}else P.isExternalTexture&&(j.__webglTexture=P.sourceTexture?P.sourceTexture:null);t.bindTexture(i.TEXTURE_2D,j.__webglTexture,i.TEXTURE0+R)}function he(P,R){let j=n.get(P);if(P.isRenderTargetTexture===!1&&P.version>0&&j.__version!==P.version){Ce(j,P,R);return}else P.isExternalTexture&&(j.__webglTexture=P.sourceTexture?P.sourceTexture:null);t.bindTexture(i.TEXTURE_2D_ARRAY,j.__webglTexture,i.TEXTURE0+R)}function Ee(P,R){let j=n.get(P);if(P.isRenderTargetTexture===!1&&P.version>0&&j.__version!==P.version){Ce(j,P,R);return}t.bindTexture(i.TEXTURE_3D,j.__webglTexture,i.TEXTURE0+R)}function le(P,R){let j=n.get(P);if(P.version>0&&j.__version!==P.version){He(j,P,R);return}t.bindTexture(i.TEXTURE_CUBE_MAP,j.__webglTexture,i.TEXTURE0+R)}let Te={[bn]:i.REPEAT,[ii]:i.CLAMP_TO_EDGE,[Kr]:i.MIRRORED_REPEAT},ht={[bt]:i.NEAREST,[hs]:i.NEAREST_MIPMAP_NEAREST,[vo]:i.NEAREST_MIPMAP_LINEAR,[Vt]:i.LINEAR,[Kc]:i.LINEAR_MIPMAP_NEAREST,[si]:i.LINEAR_MIPMAP_LINEAR},re={[cp]:i.NEVER,[fh]:i.ALWAYS,[lp]:i.LESS,[dh]:i.LEQUAL,[dp]:i.EQUAL,[hh]:i.GEQUAL,[hp]:i.GREATER,[fp]:i.NOTEQUAL};function ze(P,R){let j=R.magFilter,ae=R.minFilter;if(R.type===Wn&&R.format!==Di&&R.format!==Hi&&e.has("OES_texture_float_linear")===!1&&((j!==bt||ae!==bt&&ae!==hs)&&ri("WebGLRenderer: Unable to use linear filtering with floating point textures. OES_texture_float_linear not supported on this device. Falling back to nearest filtering."),j=bt,ae=ae!==bt&&ae!==Vt&&R.mipmaps.length>0?hs:bt),i.texParameteri(P,i.TEXTURE_WRAP_S,Te[R.wrapS]),i.texParameteri(P,i.TEXTURE_WRAP_T,Te[R.wrapT]),(P===i.TEXTURE_3D||P===i.TEXTURE_2D_ARRAY)&&i.texParameteri(P,i.TEXTURE_WRAP_R,Te[R.wrapR]),i.texParameteri(P,i.TEXTURE_MAG_FILTER,ht[j]),i.texParameteri(P,i.TEXTURE_MIN_FILTER,ht[ae]),R.compareFunction&&(i.texParameteri(P,i.TEXTURE_COMPARE_MODE,i.COMPARE_REF_TO_TEXTURE),i.texParameteri(P,i.TEXTURE_COMPARE_FUNC,re[R.compareFunction])),e.has("EXT_texture_filter_anisotropic")===!0){if(R.magFilter===bt||R.minFilter!==vo&&R.minFilter!==si||R.type===Wn&&e.has("OES_texture_float_linear")===!1)return;if(R.anisotropy>1||n.get(R).__currentAnisotropy){let ee=e.get("EXT_texture_filter_anisotropic");i.texParameterf(P,ee.TEXTURE_MAX_ANISOTROPY_EXT,Math.min(R.anisotropy,a.getMaxAnisotropy())),n.get(R).__currentAnisotropy=R.anisotropy}}}function it(P,R){let j=!1;P.__webglInit===void 0&&(P.__webglInit=!0,R.addEventListener("dispose",I),A(R));let ae=R.source,ee=p.get(ae);ee===void 0&&(ee={},p.set(ae,ee));let me=K(R);if(me!==P.__cacheKey){ee[me]===void 0&&(ee[me]={texture:i.createTexture(),usedTimes:0},s.memory.textures++,j=!0),ee[me].usedTimes++;let pe=ee[P.__cacheKey];pe!==void 0&&(ee[P.__cacheKey].usedTimes--,pe.usedTimes===0&&U(R)),P.__cacheKey=me,P.__webglTexture=ee[me].texture}return j}function Fe(P,R,j){return Math.floor(Math.floor(P/j)/R)}function nt(P,R,j,ae){let me=P.updateRanges;if(me.length===0)t.texSubImage2D(i.TEXTURE_2D,0,0,0,R.width,R.height,j,ae,R.data);else{me.sort((Re,D)=>Re.start-D.start);let pe=0;for(let Re=1;Re<me.length;Re++){let D=me[pe],Z=me[Re],se=D.start+D.count,de=Fe(Z.start,R.width,4),be=Fe(D.start,R.width,4);Z.start<=se+1&&de===be&&Fe(Z.start+Z.count-1,R.width,4)===de?D.count=Math.max(D.count,Z.start+Z.count-D.start):(++pe,me[pe]=Z)}me.length=pe+1;let Q=t.getParameter(i.UNPACK_ROW_LENGTH),Y=t.getParameter(i.UNPACK_SKIP_PIXELS),ge=t.getParameter(i.UNPACK_SKIP_ROWS);t.pixelStorei(i.UNPACK_ROW_LENGTH,R.width);for(let Re=0,D=me.length;Re<D;Re++){let Z=me[Re],se=Math.floor(Z.start/4),de=Math.ceil(Z.count/4),be=se%R.width,Me=Math.floor(se/R.width),Ne=de,oe=1;t.pixelStorei(i.UNPACK_SKIP_PIXELS,be),t.pixelStorei(i.UNPACK_SKIP_ROWS,Me),t.texSubImage2D(i.TEXTURE_2D,0,be,Me,Ne,oe,j,ae,R.data)}P.clearUpdateRanges(),t.pixelStorei(i.UNPACK_ROW_LENGTH,Q),t.pixelStorei(i.UNPACK_SKIP_PIXELS,Y),t.pixelStorei(i.UNPACK_SKIP_ROWS,ge)}}function Ce(P,R,j){let ae=i.TEXTURE_2D;(R.isDataArrayTexture||R.isCompressedArrayTexture)&&(ae=i.TEXTURE_2D_ARRAY),R.isData3DTexture&&(ae=i.TEXTURE_3D);let ee=it(P,R),me=R.source;t.bindTexture(ae,P.__webglTexture,i.TEXTURE0+j);let pe=n.get(me);if(me.version!==pe.__version||ee===!0){if(t.activeTexture(i.TEXTURE0+j),(typeof ImageBitmap<"u"&&R.image instanceof ImageBitmap)===!1){let oe=rt.getPrimaries(rt.workingColorSpace),Ze=R.colorSpace===xa?null:rt.getPrimaries(R.colorSpace),Ie=R.colorSpace===xa||oe===Ze?i.NONE:i.BROWSER_DEFAULT_WEBGL;t.pixelStorei(i.UNPACK_FLIP_Y_WEBGL,R.flipY),t.pixelStorei(i.UNPACK_PREMULTIPLY_ALPHA_WEBGL,R.premultiplyAlpha),t.pixelStorei(i.UNPACK_COLORSPACE_CONVERSION_WEBGL,Ie)}t.pixelStorei(i.UNPACK_ALIGNMENT,R.unpackAlignment);let Y=v(R.image,!1,a.maxTextureSize);Y=Ge(R,Y);let ge=r.convert(R.format,R.colorSpace),Re=r.convert(R.type),D=w(R.internalFormat,ge,Re,R.normalized,R.colorSpace,R.isVideoTexture);ze(ae,R);let Z,se=R.mipmaps,de=R.isVideoTexture!==!0,be=pe.__version===void 0||ee===!0,Me=me.dataReady,Ne=y(R,Y);if(R.isDepthTexture)D=x(R.format===Hi,R.type),be&&(de?t.texStorage2D(i.TEXTURE_2D,1,D,Y.width,Y.height):t.texImage2D(i.TEXTURE_2D,0,D,Y.width,Y.height,0,ge,Re,null));else if(R.isDataTexture)if(se.length>0){de&&be&&t.texStorage2D(i.TEXTURE_2D,Ne,D,se[0].width,se[0].height);for(let oe=0,Ze=se.length;oe<Ze;oe++)Z=se[oe],de?Me&&t.texSubImage2D(i.TEXTURE_2D,oe,0,0,Z.width,Z.height,ge,Re,Z.data):t.texImage2D(i.TEXTURE_2D,oe,D,Z.width,Z.height,0,ge,Re,Z.data);R.generateMipmaps=!1}else de?(be&&t.texStorage2D(i.TEXTURE_2D,Ne,D,Y.width,Y.height),Me&&nt(R,Y,ge,Re)):t.texImage2D(i.TEXTURE_2D,0,D,Y.width,Y.height,0,ge,Re,Y.data);else if(R.isCompressedTexture)if(R.isCompressedArrayTexture){de&&be&&t.texStorage3D(i.TEXTURE_2D_ARRAY,Ne,D,se[0].width,se[0].height,Y.depth);for(let oe=0,Ze=se.length;oe<Ze;oe++)if(Z=se[oe],R.format!==oi)if(ge!==null)if(de){if(Me)if(R.layerUpdates.size>0){let Ie=_h(Z.width,Z.height,R.format,R.type);for(let ve of R.layerUpdates){let Ke=Z.data.subarray(ve*Ie/Z.data.BYTES_PER_ELEMENT,(ve+1)*Ie/Z.data.BYTES_PER_ELEMENT);t.compressedTexSubImage3D(i.TEXTURE_2D_ARRAY,oe,0,0,ve,Z.width,Z.height,1,ge,Ke)}}else t.compressedTexSubImage3D(i.TEXTURE_2D_ARRAY,oe,0,0,0,Z.width,Z.height,Y.depth,ge,Z.data)}else t.compressedTexImage3D(i.TEXTURE_2D_ARRAY,oe,D,Z.width,Z.height,Y.depth,0,Z.data,0,0);else Oe("WebGLRenderer: Attempt to load unsupported compressed texture format in .uploadTexture()");else de?Me&&t.texSubImage3D(i.TEXTURE_2D_ARRAY,oe,0,0,0,Z.width,Z.height,Y.depth,ge,Re,Z.data):t.texImage3D(i.TEXTURE_2D_ARRAY,oe,D,Z.width,Z.height,Y.depth,0,ge,Re,Z.data);R.layerUpdates.size>0&&R.clearLayerUpdates()}else{de&&be&&t.texStorage2D(i.TEXTURE_2D,Ne,D,se[0].width,se[0].height);for(let oe=0,Ze=se.length;oe<Ze;oe++)Z=se[oe],R.format!==oi?ge!==null?de?Me&&t.compressedTexSubImage2D(i.TEXTURE_2D,oe,0,0,Z.width,Z.height,ge,Z.data):t.compressedTexImage2D(i.TEXTURE_2D,oe,D,Z.width,Z.height,0,Z.data):Oe("WebGLRenderer: Attempt to load unsupported compressed texture format in .uploadTexture()"):de?Me&&t.texSubImage2D(i.TEXTURE_2D,oe,0,0,Z.width,Z.height,ge,Re,Z.data):t.texImage2D(i.TEXTURE_2D,oe,D,Z.width,Z.height,0,ge,Re,Z.data)}else if(R.isDataArrayTexture)if(de){if(be&&t.texStorage3D(i.TEXTURE_2D_ARRAY,Ne,D,Y.width,Y.height,Y.depth),Me)if(R.layerUpdates.size>0){let oe=_h(Y.width,Y.height,R.format,R.type);for(let Ze of R.layerUpdates){let Ie=Y.data.subarray(Ze*oe/Y.data.BYTES_PER_ELEMENT,(Ze+1)*oe/Y.data.BYTES_PER_ELEMENT);t.texSubImage3D(i.TEXTURE_2D_ARRAY,0,0,0,Ze,Y.width,Y.height,1,ge,Re,Ie)}R.clearLayerUpdates()}else t.texSubImage3D(i.TEXTURE_2D_ARRAY,0,0,0,0,Y.width,Y.height,Y.depth,ge,Re,Y.data)}else t.texImage3D(i.TEXTURE_2D_ARRAY,0,D,Y.width,Y.height,Y.depth,0,ge,Re,Y.data);else if(R.isData3DTexture)de?(be&&t.texStorage3D(i.TEXTURE_3D,Ne,D,Y.width,Y.height,Y.depth),Me&&t.texSubImage3D(i.TEXTURE_3D,0,0,0,0,Y.width,Y.height,Y.depth,ge,Re,Y.data)):t.texImage3D(i.TEXTURE_3D,0,D,Y.width,Y.height,Y.depth,0,ge,Re,Y.data);else if(R.isFramebufferTexture){if(be)if(de)t.texStorage2D(i.TEXTURE_2D,Ne,D,Y.width,Y.height);else{let oe=Y.width,Ze=Y.height;for(let Ie=0;Ie<Ne;Ie++)t.texImage2D(i.TEXTURE_2D,Ie,D,oe,Ze,0,ge,Re,null),oe>>=1,Ze>>=1}}else if(R.isHTMLTexture){if(typeof i.texElementSubImage2D=="function"){let oe=i.canvas;if(oe.getAttribute("content")!=="drawable"&&oe.setAttribute("content","drawable"),Y.hasAttribute("drawable")||Y.setAttribute("drawable",""),Y.parentNode!==oe){oe.appendChild(Y),f.add(R),oe.onpaint=Ke=>{let It=Ke.changedElements;for(let yn of f)It.includes(yn.image)&&(yn.needsUpdate=!0)},oe.requestPaint();return}let Ze;try{Ze=oe.getElementImageDefaultSize(Y)}catch(Ke){if(Ke.name!=="InvalidStateError")throw Ke;oe.requestPaint();return}let Ie=Math.ceil(Ze.width),ve=Math.ceil(Ze.height);if(Ie===0||ve===0)return;(be||P.__width!==Ie||P.__height!==ve)&&(t.texImage2D(i.TEXTURE_2D,0,i.RGBA8,Ie,ve,0,i.RGBA,i.UNSIGNED_BYTE,null),P.__width=Ie,P.__height=ve),i.texElementSubImage2D(i.TEXTURE_2D,0,0,0,Y,{width:Ie,height:ve}),i.texParameteri(i.TEXTURE_2D,i.TEXTURE_MIN_FILTER,i.LINEAR),i.texParameteri(i.TEXTURE_2D,i.TEXTURE_WRAP_S,i.CLAMP_TO_EDGE),i.texParameteri(i.TEXTURE_2D,i.TEXTURE_WRAP_T,i.CLAMP_TO_EDGE)}}else if(se.length>0){if(de&&be){let oe=We(se[0]);t.texStorage2D(i.TEXTURE_2D,Ne,D,oe.width,oe.height)}for(let oe=0,Ze=se.length;oe<Ze;oe++)Z=se[oe],de?Me&&t.texSubImage2D(i.TEXTURE_2D,oe,0,0,ge,Re,Z):t.texImage2D(i.TEXTURE_2D,oe,D,ge,Re,Z);R.generateMipmaps=!1}else if(de){if(be){let oe=We(Y);t.texStorage2D(i.TEXTURE_2D,Ne,D,oe.width,oe.height)}Me&&t.texSubImage2D(i.TEXTURE_2D,0,0,0,ge,Re,Y)}else t.texImage2D(i.TEXTURE_2D,0,D,ge,Re,Y);M(R)&&R.mipmapsAutoUpdate===!0&&_(ae),pe.__version=me.version,R.onUpdate&&R.onUpdate(R)}P.__version=R.version}function He(P,R,j){if(R.image.length!==6)return;let ae=it(P,R),ee=R.source;t.bindTexture(i.TEXTURE_CUBE_MAP,P.__webglTexture,i.TEXTURE0+j);let me=n.get(ee);if(ee.version!==me.__version||ae===!0){t.activeTexture(i.TEXTURE0+j);let pe=rt.getPrimaries(rt.workingColorSpace),Q=R.colorSpace===xa?null:rt.getPrimaries(R.colorSpace),Y=R.colorSpace===xa||pe===Q?i.NONE:i.BROWSER_DEFAULT_WEBGL;t.pixelStorei(i.UNPACK_FLIP_Y_WEBGL,R.flipY),t.pixelStorei(i.UNPACK_PREMULTIPLY_ALPHA_WEBGL,R.premultiplyAlpha),t.pixelStorei(i.UNPACK_ALIGNMENT,R.unpackAlignment),t.pixelStorei(i.UNPACK_COLORSPACE_CONVERSION_WEBGL,Y);let ge=R.isCompressedTexture||R.image[0].isCompressedTexture,Re=R.image[0]&&R.image[0].isDataTexture,D=[];for(let ve=0;ve<6;ve++)!ge&&!Re?D[ve]=v(R.image[ve],!0,a.maxCubemapSize):D[ve]=Re?R.image[ve].image:R.image[ve],D[ve]=Ge(R,D[ve]);let Z=D[0],se=r.convert(R.format,R.colorSpace),de=r.convert(R.type),be=w(R.internalFormat,se,de,R.normalized,R.colorSpace),Me=R.isVideoTexture!==!0,Ne=me.__version===void 0||ae===!0,oe=ee.dataReady,Ze=y(R,Z);ze(i.TEXTURE_CUBE_MAP,R);let Ie;if(R.isDepthTexture){if(be=x(R.format===Hi,R.type),Ne)if(Me)t.texStorage2D(i.TEXTURE_CUBE_MAP,1,be,Z.width,Z.height);else for(let ve=0;ve<6;ve++)t.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+ve,0,be,Z.width,Z.height,0,se,de,null)}else if(ge){Me&&Ne&&t.texStorage2D(i.TEXTURE_CUBE_MAP,Ze,be,Z.width,Z.height);for(let ve=0;ve<6;ve++){Ie=D[ve].mipmaps;for(let Ke=0;Ke<Ie.length;Ke++){let It=Ie[Ke];R.format!==oi?se!==null?Me?oe&&t.compressedTexSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+ve,Ke,0,0,It.width,It.height,se,It.data):t.compressedTexImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+ve,Ke,be,It.width,It.height,0,It.data):Oe("WebGLRenderer: Attempt to load unsupported compressed texture format in .setTextureCube()"):Me?oe&&t.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+ve,Ke,0,0,It.width,It.height,se,de,It.data):t.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+ve,Ke,be,It.width,It.height,0,se,de,It.data)}}}else{if(Ie=R.mipmaps,Me&&Ne){Ie.length>0&&Ze++;let ve=We(D[0]);t.texStorage2D(i.TEXTURE_CUBE_MAP,Ze,be,ve.width,ve.height)}for(let ve=0;ve<6;ve++)if(Re){Me?oe&&t.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+ve,0,0,0,D[ve].width,D[ve].height,se,de,D[ve].data):t.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+ve,0,be,D[ve].width,D[ve].height,0,se,de,D[ve].data);for(let Ke=0;Ke<Ie.length;Ke++){let yn=Ie[Ke].image[ve].image;Me?oe&&t.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+ve,Ke+1,0,0,yn.width,yn.height,se,de,yn.data):t.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+ve,Ke+1,be,yn.width,yn.height,0,se,de,yn.data)}}else{Me?oe&&t.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+ve,0,0,0,se,de,D[ve]):t.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+ve,0,be,se,de,D[ve]);for(let Ke=0;Ke<Ie.length;Ke++){let It=Ie[Ke];Me?oe&&t.texSubImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+ve,Ke+1,0,0,se,de,It.image[ve]):t.texImage2D(i.TEXTURE_CUBE_MAP_POSITIVE_X+ve,Ke+1,be,se,de,It.image[ve])}}}M(R)&&R.mipmapsAutoUpdate===!0&&_(i.TEXTURE_CUBE_MAP),me.__version=ee.version,R.onUpdate&&R.onUpdate(R)}P.__version=R.version}function fe(P,R,j,ae,ee,me){let pe=r.convert(j.format,j.colorSpace),Q=r.convert(j.type),Y=w(j.internalFormat,pe,Q,j.normalized,j.colorSpace),ge=n.get(R),Re=n.get(j);if(Re.__renderTarget=R,!ge.__hasExternalTextures){let D=Math.max(1,R.width>>me),Z=Math.max(1,R.height>>me);ee===i.TEXTURE_3D||ee===i.TEXTURE_2D_ARRAY?t.texImage3D(ee,me,Y,D,Z,R.depth,0,pe,Q,null):t.texImage2D(ee,me,Y,D,Z,0,pe,Q,null)}t.bindFramebuffer(i.FRAMEBUFFER,P),ue(R)?o.framebufferTexture2DMultisampleEXT(i.FRAMEBUFFER,ae,ee,Re.__webglTexture,0,mt(R)):(ee===i.TEXTURE_2D||ee>=i.TEXTURE_CUBE_MAP_POSITIVE_X&&ee<=i.TEXTURE_CUBE_MAP_NEGATIVE_Z)&&i.framebufferTexture2D(i.FRAMEBUFFER,ae,ee,Re.__webglTexture,me),t.bindFramebuffer(i.FRAMEBUFFER,null)}function et(P,R,j){if(i.bindRenderbuffer(i.RENDERBUFFER,P),R.depthBuffer){let ae=R.depthTexture,ee=ae&&ae.isDepthTexture?ae.type:null,me=x(R.stencilBuffer,ee),pe=R.stencilBuffer?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT;ue(R)?o.renderbufferStorageMultisampleEXT(i.RENDERBUFFER,mt(R),me,R.width,R.height):j?i.renderbufferStorageMultisample(i.RENDERBUFFER,mt(R),me,R.width,R.height):i.renderbufferStorage(i.RENDERBUFFER,me,R.width,R.height),i.framebufferRenderbuffer(i.FRAMEBUFFER,pe,i.RENDERBUFFER,P)}else{let ae=R.textures;for(let ee=0;ee<ae.length;ee++){let me=ae[ee],pe=r.convert(me.format,me.colorSpace),Q=r.convert(me.type),Y=w(me.internalFormat,pe,Q,me.normalized,me.colorSpace);ue(R)?o.renderbufferStorageMultisampleEXT(i.RENDERBUFFER,mt(R),Y,R.width,R.height):j?i.renderbufferStorageMultisample(i.RENDERBUFFER,mt(R),Y,R.width,R.height):i.renderbufferStorage(i.RENDERBUFFER,Y,R.width,R.height)}}i.bindRenderbuffer(i.RENDERBUFFER,null)}function Rt(P,R,j){let ae=R.isWebGLCubeRenderTarget===!0;if(t.bindFramebuffer(i.FRAMEBUFFER,P),!(R.depthTexture&&R.depthTexture.isDepthTexture))throw new Error("THREE.WebGLTextures: renderTarget.depthTexture must be an instance of THREE.DepthTexture.");let ee=n.get(R.depthTexture);ee.__renderTarget=R;let me=ae?R.depthTexture.image[0]:R.depthTexture.image;(!ee.__webglTexture||me.width!==R.width||me.height!==R.height)&&(me.width=R.width,me.height=R.height,R.depthTexture.needsUpdate=!0),ae?le(R.depthTexture,0):ce(R.depthTexture,0);let pe=ee.__webglTexture,Q=mt(R),Y=ae?i.TEXTURE_CUBE_MAP_POSITIVE_X+j:i.TEXTURE_2D,ge=R.depthTexture.format===Hi?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT;if(R.depthTexture.format===Di)ue(R)?o.framebufferTexture2DMultisampleEXT(i.FRAMEBUFFER,ge,Y,pe,0,Q):i.framebufferTexture2D(i.FRAMEBUFFER,ge,Y,pe,0);else if(R.depthTexture.format===Hi)ue(R)?o.framebufferTexture2DMultisampleEXT(i.FRAMEBUFFER,ge,Y,pe,0,Q):i.framebufferTexture2D(i.FRAMEBUFFER,ge,Y,pe,0);else throw new Error("THREE.WebGLTextures: Unknown depthTexture format.")}function Ct(P){let R=n.get(P),j=P.isWebGLCubeRenderTarget===!0;if(R.__boundDepthTexture!==P.depthTexture){let ae=P.depthTexture;if(R.__depthDisposeCallback&&R.__depthDisposeCallback(),ae){let ee=()=>{delete R.__boundDepthTexture,delete R.__depthDisposeCallback,ae.removeEventListener("dispose",ee)};ae.addEventListener("dispose",ee),R.__depthDisposeCallback=ee}R.__boundDepthTexture=ae}if(P.depthTexture&&!R.__autoAllocateDepthBuffer)if(j)for(let ae=0;ae<6;ae++)Rt(R.__webglFramebuffer[ae],P,ae);else P.texture.mipmaps.length>0?Rt(R.__webglFramebuffer[0],P,0):Rt(R.__webglFramebuffer,P,0);else if(j){R.__webglDepthbuffer=[];for(let ae=0;ae<6;ae++)if(t.bindFramebuffer(i.FRAMEBUFFER,R.__webglFramebuffer[ae]),R.__webglDepthbuffer[ae]===void 0)R.__webglDepthbuffer[ae]=i.createRenderbuffer(),et(R.__webglDepthbuffer[ae],P,!1);else{let ee=P.stencilBuffer?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT,me=R.__webglDepthbuffer[ae];i.bindRenderbuffer(i.RENDERBUFFER,me),i.framebufferRenderbuffer(i.FRAMEBUFFER,ee,i.RENDERBUFFER,me)}}else if(P.texture.mipmaps.length>0?t.bindFramebuffer(i.FRAMEBUFFER,R.__webglFramebuffer[0]):t.bindFramebuffer(i.FRAMEBUFFER,R.__webglFramebuffer),R.__webglDepthbuffer===void 0)R.__webglDepthbuffer=i.createRenderbuffer(),et(R.__webglDepthbuffer,P,!1);else{let ee=P.stencilBuffer?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT,me=R.__webglDepthbuffer;i.bindRenderbuffer(i.RENDERBUFFER,me),i.framebufferRenderbuffer(i.FRAMEBUFFER,ee,i.RENDERBUFFER,me)}t.bindFramebuffer(i.FRAMEBUFFER,null)}function Gt(P,R,j){let ae=n.get(P);R!==void 0&&fe(ae.__webglFramebuffer,P,P.texture,i.COLOR_ATTACHMENT0,i.TEXTURE_2D,0),j!==void 0&&Ct(P)}function Xt(P){let R=P.texture,j=n.get(P),ae=n.get(R);P.addEventListener("dispose",k),A(P);let ee=P.textures,me=P.isWebGLCubeRenderTarget===!0,pe=ee.length>1;if(pe||(ae.__webglTexture===void 0&&(ae.__webglTexture=i.createTexture()),ae.__version=R.version,s.memory.textures++),me){j.__webglFramebuffer=[];for(let Q=0;Q<6;Q++)if(R.mipmaps.length>0){j.__webglFramebuffer[Q]=[];for(let Y=0;Y<R.mipmaps.length;Y++)j.__webglFramebuffer[Q][Y]=i.createFramebuffer()}else j.__webglFramebuffer[Q]=i.createFramebuffer()}else{if(R.mipmaps.length>0){j.__webglFramebuffer=[];for(let Q=0;Q<R.mipmaps.length;Q++)j.__webglFramebuffer[Q]=i.createFramebuffer()}else j.__webglFramebuffer=i.createFramebuffer();if(pe)for(let Q=0,Y=ee.length;Q<Y;Q++){let ge=n.get(ee[Q]);ge.__webglTexture===void 0&&(ge.__webglTexture=i.createTexture(),s.memory.textures++)}if(P.samples>0&&ue(P)===!1){j.__webglMultisampledFramebuffer=i.createFramebuffer(),j.__webglColorRenderbuffer=[],t.bindFramebuffer(i.FRAMEBUFFER,j.__webglMultisampledFramebuffer);for(let Q=0;Q<ee.length;Q++){let Y=ee[Q];j.__webglColorRenderbuffer[Q]=i.createRenderbuffer(),i.bindRenderbuffer(i.RENDERBUFFER,j.__webglColorRenderbuffer[Q]);let ge=r.convert(Y.format,Y.colorSpace),Re=r.convert(Y.type),D=w(Y.internalFormat,ge,Re,Y.normalized,Y.colorSpace,P.isXRRenderTarget===!0),Z=mt(P);i.renderbufferStorageMultisample(i.RENDERBUFFER,Z,D,P.width,P.height),i.framebufferRenderbuffer(i.FRAMEBUFFER,i.COLOR_ATTACHMENT0+Q,i.RENDERBUFFER,j.__webglColorRenderbuffer[Q])}i.bindRenderbuffer(i.RENDERBUFFER,null),P.depthBuffer&&(j.__webglDepthRenderbuffer=i.createRenderbuffer(),et(j.__webglDepthRenderbuffer,P,!0)),t.bindFramebuffer(i.FRAMEBUFFER,null)}}if(me){t.bindTexture(i.TEXTURE_CUBE_MAP,ae.__webglTexture),ze(i.TEXTURE_CUBE_MAP,R);for(let Q=0;Q<6;Q++)if(R.mipmaps.length>0)for(let Y=0;Y<R.mipmaps.length;Y++)fe(j.__webglFramebuffer[Q][Y],P,R,i.COLOR_ATTACHMENT0,i.TEXTURE_CUBE_MAP_POSITIVE_X+Q,Y);else fe(j.__webglFramebuffer[Q],P,R,i.COLOR_ATTACHMENT0,i.TEXTURE_CUBE_MAP_POSITIVE_X+Q,0);M(R)?_(i.TEXTURE_CUBE_MAP):R.mipmaps.length>0&&i.texParameteri(i.TEXTURE_CUBE_MAP,i.TEXTURE_MAX_LEVEL,R.mipmaps.length-1),t.unbindTexture()}else if(pe){for(let Q=0,Y=ee.length;Q<Y;Q++){let ge=ee[Q],Re=n.get(ge),D=i.TEXTURE_2D;(P.isWebGL3DRenderTarget||P.isWebGLArrayRenderTarget)&&(D=P.isWebGL3DRenderTarget?i.TEXTURE_3D:i.TEXTURE_2D_ARRAY),t.bindTexture(D,Re.__webglTexture),ze(D,ge),fe(j.__webglFramebuffer,P,ge,i.COLOR_ATTACHMENT0+Q,D,0),M(ge)&&_(D)}t.unbindTexture()}else{let Q=i.TEXTURE_2D;if((P.isWebGL3DRenderTarget||P.isWebGLArrayRenderTarget)&&(Q=P.isWebGL3DRenderTarget?i.TEXTURE_3D:i.TEXTURE_2D_ARRAY),t.bindTexture(Q,ae.__webglTexture),ze(Q,R),R.mipmaps.length>0)for(let Y=0;Y<R.mipmaps.length;Y++)fe(j.__webglFramebuffer[Y],P,R,i.COLOR_ATTACHMENT0,Q,Y);else fe(j.__webglFramebuffer,P,R,i.COLOR_ATTACHMENT0,Q,0);M(R)?_(Q):R.mipmaps.length>0&&i.texParameteri(Q,i.TEXTURE_MAX_LEVEL,R.mipmaps.length-1),t.unbindTexture()}P.depthBuffer&&Ct(P)}function B(P){let R=P.textures;for(let j=0,ae=R.length;j<ae;j++){let ee=R[j];if(M(ee)&&ee.mipmapsAutoUpdate===!0){let me=S(P),pe=n.get(ee).__webglTexture;t.bindTexture(me,pe),_(me),t.unbindTexture()}}}let Kt=[];function vt(P){if(P.samples>0){if(ue(P)===!1){let R=P.textures,j=P.width,ae=P.height,ee=i.COLOR_BUFFER_BIT,me=P.stencilBuffer?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT,pe=n.get(P),Q=R.length>1;if(Q)for(let ge=0;ge<R.length;ge++)t.bindFramebuffer(i.FRAMEBUFFER,pe.__webglMultisampledFramebuffer),i.framebufferRenderbuffer(i.FRAMEBUFFER,i.COLOR_ATTACHMENT0+ge,i.RENDERBUFFER,null),t.bindFramebuffer(i.FRAMEBUFFER,pe.__webglFramebuffer),i.framebufferTexture2D(i.DRAW_FRAMEBUFFER,i.COLOR_ATTACHMENT0+ge,i.TEXTURE_2D,null,0);t.bindFramebuffer(i.READ_FRAMEBUFFER,pe.__webglMultisampledFramebuffer),P.texture.mipmaps.length>0?t.bindFramebuffer(i.DRAW_FRAMEBUFFER,pe.__webglFramebuffer[0]):t.bindFramebuffer(i.DRAW_FRAMEBUFFER,pe.__webglFramebuffer);for(let ge=0;ge<R.length;ge++){if(P.resolveDepthBuffer&&(P.depthBuffer&&(ee|=i.DEPTH_BUFFER_BIT),P.stencilBuffer&&P.resolveStencilBuffer&&(ee|=i.STENCIL_BUFFER_BIT)),Q){i.framebufferRenderbuffer(i.READ_FRAMEBUFFER,i.COLOR_ATTACHMENT0,i.RENDERBUFFER,pe.__webglColorRenderbuffer[ge]);let Re=n.get(R[ge]).__webglTexture;i.framebufferTexture2D(i.DRAW_FRAMEBUFFER,i.COLOR_ATTACHMENT0,i.TEXTURE_2D,Re,0)}i.blitFramebuffer(0,0,j,ae,0,0,j,ae,ee,i.NEAREST),c===!0&&(Kt.length=0,Kt.push(i.COLOR_ATTACHMENT0+ge),P.depthBuffer&&P.storeMultisampledDepthBuffer===!1&&Kt.push(me),i.invalidateFramebuffer(i.READ_FRAMEBUFFER,Kt))}if(t.bindFramebuffer(i.READ_FRAMEBUFFER,null),t.bindFramebuffer(i.DRAW_FRAMEBUFFER,null),Q)for(let ge=0;ge<R.length;ge++){t.bindFramebuffer(i.FRAMEBUFFER,pe.__webglMultisampledFramebuffer),i.framebufferRenderbuffer(i.FRAMEBUFFER,i.COLOR_ATTACHMENT0+ge,i.RENDERBUFFER,pe.__webglColorRenderbuffer[ge]);let Re=n.get(R[ge]).__webglTexture;t.bindFramebuffer(i.FRAMEBUFFER,pe.__webglFramebuffer),i.framebufferTexture2D(i.DRAW_FRAMEBUFFER,i.COLOR_ATTACHMENT0+ge,i.TEXTURE_2D,Re,0)}t.bindFramebuffer(i.DRAW_FRAMEBUFFER,pe.__webglMultisampledFramebuffer)}else if(P.depthBuffer&&P.storeMultisampledDepthBuffer===!1&&c){let R=P.stencilBuffer?i.DEPTH_STENCIL_ATTACHMENT:i.DEPTH_ATTACHMENT;i.invalidateFramebuffer(i.DRAW_FRAMEBUFFER,[R])}}}function mt(P){return Math.min(a.maxSamples,P.samples)}function ue(P){let R=n.get(P);return P.samples>0&&e.has("WEBGL_multisampled_render_to_texture")===!0&&R.__useRenderToTexture!==!1}function Dt(P){let R=s.render.frame;d.get(P)!==R&&(d.set(P,R),P.update())}function Ge(P,R){let j=P.colorSpace,ae=P.format,ee=P.type;return P.isCompressedTexture===!0||P.isVideoTexture===!0||j!==Bn&&j!==xa&&(rt.getTransfer(j)===At?(ae!==oi||ee!==Pn)&&Oe("WebGLTextures: sRGB encoded textures have to use RGBAFormat and UnsignedByteType."):Je("WebGLTextures: Unsupported texture color space:",j)),R}function We(P){return typeof HTMLImageElement<"u"&&P instanceof HTMLImageElement?(l.width=P.naturalWidth||P.width,l.height=P.naturalHeight||P.height):typeof VideoFrame<"u"&&P instanceof VideoFrame?(l.width=P.displayWidth,l.height=P.displayHeight):(l.width=P.width,l.height=P.height),l}this.allocateTextureUnit=Le,this.resetTextureUnits=q,this.getTextureUnits=te,this.setTextureUnits=ie,this.setTexture2D=ce,this.setTexture2DArray=he,this.setTexture3D=Ee,this.setTextureCube=le,this.rebindTextures=Gt,this.setupRenderTarget=Xt,this.updateRenderTargetMipmap=B,this.updateMultisampleRenderTarget=vt,this.setupDepthRenderbuffer=Ct,this.setupFrameBufferTexture=fe,this.useMultisampledRTT=ue,this.dispose=F}function dy(i,e){function t(n,a=xa){let r,s=rt.getTransfer(a);if(n===Pn)return i.UNSIGNED_BYTE;if(n===Yc)return i.UNSIGNED_SHORT_4_4_4_4;if(n===Zc)return i.UNSIGNED_SHORT_5_5_5_1;if(n===rh)return i.UNSIGNED_INT_5_9_9_9_REV;if(n===sh)return i.UNSIGNED_INT_10F_11F_11F_REV;if(n===ih)return i.BYTE;if(n===ah)return i.SHORT;if(n===fs)return i.UNSIGNED_SHORT;if(n===Jc)return i.INT;if(n===jn)return i.UNSIGNED_INT;if(n===Wn)return i.FLOAT;if(n===wn)return i.HALF_FLOAT;if(n===oh)return i.ALPHA;if(n===ch)return i.RGB;if(n===oi)return i.RGBA;if(n===Di)return i.DEPTH_COMPONENT;if(n===Hi)return i.DEPTH_STENCIL;if(n===us)return i.RED;if(n===Qc)return i.RED_INTEGER;if(n===Gi)return i.RG;if(n===$c)return i.RG_INTEGER;if(n===el)return i.RGBA_INTEGER;if(n===yo||n===_o||n===Mo||n===wo)if(s===At)if(r=e.get("WEBGL_compressed_texture_s3tc_srgb"),r!==null){if(n===yo)return r.COMPRESSED_SRGB_S3TC_DXT1_EXT;if(n===_o)return r.COMPRESSED_SRGB_ALPHA_S3TC_DXT1_EXT;if(n===Mo)return r.COMPRESSED_SRGB_ALPHA_S3TC_DXT3_EXT;if(n===wo)return r.COMPRESSED_SRGB_ALPHA_S3TC_DXT5_EXT}else return null;else if(r=e.get("WEBGL_compressed_texture_s3tc"),r!==null){if(n===yo)return r.COMPRESSED_RGB_S3TC_DXT1_EXT;if(n===_o)return r.COMPRESSED_RGBA_S3TC_DXT1_EXT;if(n===Mo)return r.COMPRESSED_RGBA_S3TC_DXT3_EXT;if(n===wo)return r.COMPRESSED_RGBA_S3TC_DXT5_EXT}else return null;if(n===tl||n===nl||n===il||n===al)if(r=e.get("WEBGL_compressed_texture_pvrtc"),r!==null){if(n===tl)return r.COMPRESSED_RGB_PVRTC_4BPPV1_IMG;if(n===nl)return r.COMPRESSED_RGB_PVRTC_2BPPV1_IMG;if(n===il)return r.COMPRESSED_RGBA_PVRTC_4BPPV1_IMG;if(n===al)return r.COMPRESSED_RGBA_PVRTC_2BPPV1_IMG}else return null;if(n===rl||n===sl||n===ol||n===cl||n===ll||n===So||n===dl)if(r=e.get("WEBGL_compressed_texture_etc"),r!==null){if(n===rl||n===sl)return s===At?r.COMPRESSED_SRGB8_ETC2:r.COMPRESSED_RGB8_ETC2;if(n===ol)return s===At?r.COMPRESSED_SRGB8_ALPHA8_ETC2_EAC:r.COMPRESSED_RGBA8_ETC2_EAC;if(n===cl)return r.COMPRESSED_R11_EAC;if(n===ll)return r.COMPRESSED_SIGNED_R11_EAC;if(n===So)return r.COMPRESSED_RG11_EAC;if(n===dl)return r.COMPRESSED_SIGNED_RG11_EAC}else return null;if(n===hl||n===fl||n===ul||n===pl||n===ml||n===bl||n===gl||n===xl||n===vl||n===yl||n===_l||n===Ml||n===wl||n===Sl)if(r=e.get("WEBGL_compressed_texture_astc"),r!==null){if(n===hl)return s===At?r.COMPRESSED_SRGB8_ALPHA8_ASTC_4x4_KHR:r.COMPRESSED_RGBA_ASTC_4x4_KHR;if(n===fl)return s===At?r.COMPRESSED_SRGB8_ALPHA8_ASTC_5x4_KHR:r.COMPRESSED_RGBA_ASTC_5x4_KHR;if(n===ul)return s===At?r.COMPRESSED_SRGB8_ALPHA8_ASTC_5x5_KHR:r.COMPRESSED_RGBA_ASTC_5x5_KHR;if(n===pl)return s===At?r.COMPRESSED_SRGB8_ALPHA8_ASTC_6x5_KHR:r.COMPRESSED_RGBA_ASTC_6x5_KHR;if(n===ml)return s===At?r.COMPRESSED_SRGB8_ALPHA8_ASTC_6x6_KHR:r.COMPRESSED_RGBA_ASTC_6x6_KHR;if(n===bl)return s===At?r.COMPRESSED_SRGB8_ALPHA8_ASTC_8x5_KHR:r.COMPRESSED_RGBA_ASTC_8x5_KHR;if(n===gl)return s===At?r.COMPRESSED_SRGB8_ALPHA8_ASTC_8x6_KHR:r.COMPRESSED_RGBA_ASTC_8x6_KHR;if(n===xl)return s===At?r.COMPRESSED_SRGB8_ALPHA8_ASTC_8x8_KHR:r.COMPRESSED_RGBA_ASTC_8x8_KHR;if(n===vl)return s===At?r.COMPRESSED_SRGB8_ALPHA8_ASTC_10x5_KHR:r.COMPRESSED_RGBA_ASTC_10x5_KHR;if(n===yl)return s===At?r.COMPRESSED_SRGB8_ALPHA8_ASTC_10x6_KHR:r.COMPRESSED_RGBA_ASTC_10x6_KHR;if(n===_l)return s===At?r.COMPRESSED_SRGB8_ALPHA8_ASTC_10x8_KHR:r.COMPRESSED_RGBA_ASTC_10x8_KHR;if(n===Ml)return s===At?r.COMPRESSED_SRGB8_ALPHA8_ASTC_10x10_KHR:r.COMPRESSED_RGBA_ASTC_10x10_KHR;if(n===wl)return s===At?r.COMPRESSED_SRGB8_ALPHA8_ASTC_12x10_KHR:r.COMPRESSED_RGBA_ASTC_12x10_KHR;if(n===Sl)return s===At?r.COMPRESSED_SRGB8_ALPHA8_ASTC_12x12_KHR:r.COMPRESSED_RGBA_ASTC_12x12_KHR}else return null;if(n===Al||n===Tl||n===El)if(r=e.get("EXT_texture_compression_bptc"),r!==null){if(n===Al)return s===At?r.COMPRESSED_SRGB_ALPHA_BPTC_UNORM_EXT:r.COMPRESSED_RGBA_BPTC_UNORM_EXT;if(n===Tl)return r.COMPRESSED_RGB_BPTC_SIGNED_FLOAT_EXT;if(n===El)return r.COMPRESSED_RGB_BPTC_UNSIGNED_FLOAT_EXT}else return null;if(n===Rl||n===Cl||n===Ao||n===Il)if(r=e.get("EXT_texture_compression_rgtc"),r!==null){if(n===Rl)return r.COMPRESSED_RED_RGTC1_EXT;if(n===Cl)return r.COMPRESSED_SIGNED_RED_RGTC1_EXT;if(n===Ao)return r.COMPRESSED_RED_GREEN_RGTC2_EXT;if(n===Il)return r.COMPRESSED_SIGNED_RED_GREEN_RGTC2_EXT}else return null;return n===hr?i.UNSIGNED_INT_24_8:i[n]!==void 0?i[n]:null}return{convert:t}}var hy=`
void main() {

	gl_Position = vec4( position, 1.0 );

}`,fy=`
uniform sampler2DArray depthColor;
uniform float depthWidth;
uniform float depthHeight;

void main() {

	vec2 coord = vec2( gl_FragCoord.x / depthWidth, gl_FragCoord.y / depthHeight );

	if ( coord.x >= 1.0 ) {

		gl_FragDepth = texture( depthColor, vec3( coord.x - 1.0, coord.y, 1 ) ).r;

	} else {

		gl_FragDepth = texture( depthColor, vec3( coord.x, coord.y, 0 ) ).r;

	}

}`,kh=class{constructor(){this.texture=null,this.mesh=null,this.depthNear=0,this.depthFar=0}init(e,t){if(this.texture===null){let n=new oo(e.texture);(e.depthNear!==t.depthNear||e.depthFar!==t.depthFar)&&(this.depthNear=e.depthNear,this.depthFar=e.depthFar),this.texture=n}}getMesh(e){if(this.texture!==null&&this.mesh===null){let t=e.cameras[0].viewport,n=new Pt({vertexShader:hy,fragmentShader:fy,uniforms:{depthColor:{value:this.texture},depthWidth:{value:t.z},depthHeight:{value:t.w}}});this.mesh=new Tt(new Gn(20,20),n)}return this.mesh}reset(){this.texture=null,this.mesh=null}getDepthTexture(){return this.texture}},Ph=class extends Fi{constructor(e,t){super();let n=this,a=null,r=1,s=null,o="local-floor",c=1,l=null,d=null,f=null,h=null,p=null,b=null,g=typeof XRWebGLBinding<"u",u=new kh,m={},v=t.getContextAttributes(),M=null,_=null,S=[],w=[],x=new Be,y=null,A=null,T=new cn;T.viewport=new je;let I=new cn;I.viewport=new je;let k=[T,I],E=new qc,L=null,F=null;this.cameraAutoUpdate=!0,this.enabled=!1,this.isPresenting=!1,this.getController=function(K){let ce=S[K];return ce===void 0&&(ce=new $r,S[K]=ce),ce.getTargetRaySpace()},this.getControllerGrip=function(K){let ce=S[K];return ce===void 0&&(ce=new $r,S[K]=ce),ce.getGripSpace()},this.getHand=function(K){let ce=S[K];return ce===void 0&&(ce=new $r,S[K]=ce),ce.getHandSpace()};function z(K){let ce=w.indexOf(K.inputSource);if(ce===-1)return;let he=S[ce];he!==void 0&&(he.update(K.inputSource,K.frame,l||s),he.dispatchEvent({type:K.type,data:K.inputSource}))}function U(){a.removeEventListener("select",z),a.removeEventListener("selectstart",z),a.removeEventListener("selectend",z),a.removeEventListener("squeeze",z),a.removeEventListener("squeezestart",z),a.removeEventListener("squeezeend",z),a.removeEventListener("end",U),a.removeEventListener("inputsourceschange",V);for(let K=0;K<S.length;K++){let ce=w[K];ce!==null&&(w[K]=null,S[K].disconnect(ce))}L=null,F=null,u.reset();for(let K in m)delete m[K];if(e.setRenderTarget(M),p=null,h=null,f=null,a=null,_=null,Le.stop(),n.isPresenting=!1,e.setPixelRatio(y),e.setSize(x.width,x.height,!1),A!==null){let K=A.camera;K.fov=A.fov,K.zoom=A.zoom,K.updateProjectionMatrix(),A=null}n.dispatchEvent({type:"sessionend"})}this.setFramebufferScaleFactor=function(K){r=K,n.isPresenting===!0&&Oe("WebXRManager: Cannot change framebuffer scale while presenting.")},this.setReferenceSpaceType=function(K){o=K,n.isPresenting===!0&&Oe("WebXRManager: Cannot change reference space type while presenting.")},this.getReferenceSpace=function(){return l||s},this.setReferenceSpace=function(K){l=K},this.getBaseLayer=function(){return h!==null?h:p},this.getBinding=function(){return f===null&&g&&(f=new XRWebGLBinding(a,t)),f},this.getFrame=function(){return b},this.getSession=function(){return a},this.setSession=async function(K){if(a=K,a!==null){if(M=e.getRenderTarget(),a.addEventListener("select",z),a.addEventListener("selectstart",z),a.addEventListener("selectend",z),a.addEventListener("squeeze",z),a.addEventListener("squeezestart",z),a.addEventListener("squeezeend",z),a.addEventListener("end",U),a.addEventListener("inputsourceschange",V),v.xrCompatible!==!0&&await t.makeXRCompatible(),y=e.getPixelRatio(),e.getSize(x),g&&"createProjectionLayer"in XRWebGLBinding.prototype){let he=null,Ee=null,le=null;v.depth&&(le=v.stencil?t.DEPTH24_STENCIL8:t.DEPTH_COMPONENT24,he=v.stencil?Hi:Di,Ee=v.stencil?hr:jn);let Te={colorFormat:t.RGBA8,depthFormat:le,scaleFactor:r};f=this.getBinding(),h=f.createProjectionLayer(Te),a.updateRenderState({layers:[h]}),e.setPixelRatio(1),e.setSize(h.textureWidth,h.textureHeight,!1),_=new dn(h.textureWidth,h.textureHeight,{format:oi,type:Pn,depthTexture:new $n(h.textureWidth,h.textureHeight,Ee,void 0,void 0,void 0,void 0,void 0,void 0,he),stencilBuffer:v.stencil,colorSpace:e.outputColorSpace,samples:v.antialias?4:0,resolveDepthBuffer:h.ignoreDepthValues===!1,resolveStencilBuffer:h.ignoreDepthValues===!1,storeMultisampledDepthBuffer:h.ignoreDepthValues===!1,storeMultisampledStencilBuffer:h.ignoreDepthValues===!1})}else{let he={antialias:v.antialias,alpha:!0,depth:v.depth,stencil:v.stencil,framebufferScaleFactor:r};p=new XRWebGLLayer(a,t,he),a.updateRenderState({baseLayer:p}),e.setPixelRatio(1),e.setSize(p.framebufferWidth,p.framebufferHeight,!1),_=new dn(p.framebufferWidth,p.framebufferHeight,{format:oi,type:Pn,colorSpace:e.outputColorSpace,stencilBuffer:v.stencil,resolveDepthBuffer:p.ignoreDepthValues===!1,resolveStencilBuffer:p.ignoreDepthValues===!1,storeMultisampledDepthBuffer:p.ignoreDepthValues===!1,storeMultisampledStencilBuffer:p.ignoreDepthValues===!1})}_.isXRRenderTarget=!0,this.setFoveation(c),l=null,s=await a.requestReferenceSpace(o),Le.setContext(a),Le.start(),n.isPresenting=!0,n.dispatchEvent({type:"sessionstart"})}},this.getEnvironmentBlendMode=function(){if(a!==null)return a.environmentBlendMode},this.getDepthTexture=function(){return u.getDepthTexture()};function V(K){for(let ce=0;ce<K.removed.length;ce++){let he=K.removed[ce],Ee=w.indexOf(he);Ee>=0&&(w[Ee]=null,S[Ee].disconnect(he))}for(let ce=0;ce<K.added.length;ce++){let he=K.added[ce],Ee=w.indexOf(he);if(Ee===-1){for(let Te=0;Te<S.length;Te++)if(Te>=w.length){w.push(he),Ee=Te;break}else if(w[Te]===null){w[Te]=he,Ee=Te;break}if(Ee===-1)break}let le=S[Ee];le&&le.connect(he)}}function G(K,ce){ce===null?K.matrixWorld.copy(K.matrix):K.matrixWorld.multiplyMatrices(ce.matrixWorld,K.matrix),K.matrixWorldInverse.copy(K.matrixWorld).invert()}this.updateCamera=function(K){if(a===null)return;let ce=K.near,he=K.far;u.texture!==null&&(u.depthNear>0&&(ce=u.depthNear),u.depthFar>0&&(he=u.depthFar)),E.near=I.near=T.near=ce,E.far=I.far=T.far=he,(L!==E.near||F!==E.far)&&(a.updateRenderState({depthNear:E.near,depthFar:E.far}),L=E.near,F=E.far),E.layers.mask=K.layers.mask|6,T.layers.mask=E.layers.mask&-5,I.layers.mask=E.layers.mask&-3;let Ee=K.parent,le=E.cameras;G(E,Ee);for(let Te=0;Te<le.length;Te++)G(le[Te],Ee);E.projectionMatrix.copy(T.projectionMatrix),E.projectionMatrixInverse.copy(T.projectionMatrixInverse),A===null&&K.isPerspectiveCamera&&(A={camera:K,fov:K.fov,zoom:K.zoom}),q(K,E,Ee)};function q(K,ce,he){he===null?K.matrix.copy(ce.matrixWorld):(K.matrix.copy(he.matrixWorld),K.matrix.invert(),K.matrix.multiply(ce.matrixWorld)),K.matrix.decompose(K.position,K.quaternion,K.scale),K.updateMatrixWorld(!0),K.projectionMatrix.copy(ce.projectionMatrix),K.projectionMatrixInverse.copy(ce.projectionMatrixInverse),K.isPerspectiveCamera&&(K.fov=er*2*Math.atan(1/K.projectionMatrix.elements[5]),K.zoom=1)}this.getCamera=function(){return E},this.getFoveation=function(){if(!(h===null&&p===null))return c},this.setFoveation=function(K){c=K,h!==null&&(h.fixedFoveation=K),p!==null&&p.fixedFoveation!==void 0&&(p.fixedFoveation=K)},this.hasDepthSensing=function(){return u.texture!==null},this.getDepthSensingMesh=function(){return u.getMesh(E)},this.getCameraTexture=function(K){return m[K]};let te=null;function ie(K,ce){if(d=ce.getViewerPose(l||s),b=ce,d!==null){let he=d.views;p!==null&&(e.setRenderTargetFramebuffer(_,p.framebuffer),e.setRenderTarget(_));let Ee=!1;he.length!==E.cameras.length&&(E.cameras.length=0,Ee=!0);for(let re=0;re<he.length;re++){let ze=he[re],it=null;if(p!==null)it=p.getViewport(ze);else{let nt=f.getViewSubImage(h,ze);it=nt.viewport,re===0&&(e.setRenderTargetTextures(_,nt.colorTexture,nt.depthStencilTexture),e.setRenderTarget(_))}let Fe=k[re];Fe===void 0&&(Fe=new cn,Fe.layers.enable(re),Fe.viewport=new je,k[re]=Fe),Fe.matrix.fromArray(ze.transform.matrix),Fe.matrix.decompose(Fe.position,Fe.quaternion,Fe.scale),Fe.projectionMatrix.fromArray(ze.projectionMatrix),Fe.projectionMatrixInverse.copy(Fe.projectionMatrix).invert(),Fe.viewport.set(it.x,it.y,it.width,it.height),re===0&&(E.matrix.copy(Fe.matrix),E.matrix.decompose(E.position,E.quaternion,E.scale)),Ee===!0&&E.cameras.push(Fe)}let le=a.enabledFeatures;if(le&&le.includes("depth-sensing")&&a.depthUsage=="gpu-optimized"&&g){f=n.getBinding();let re=f.getDepthInformation(he[0]);re&&re.isValid&&re.texture&&u.init(re,a.renderState)}if(le&&le.includes("camera-access")&&g){e.state.unbindTexture(),f=n.getBinding();for(let re=0;re<he.length;re++){let ze=he[re].camera;if(ze){let it=m[ze];it||(it=new oo,m[ze]=it);let Fe=f.getCameraImage(ze);it.sourceTexture=Fe}}}}for(let he=0;he<S.length;he++){let Ee=w[he],le=S[he];Ee!==null&&le!==void 0&&le.update(Ee,ce,l||s)}te&&te(K,ce),ce.detectedPlanes&&n.dispatchEvent({type:"planesdetected",data:ce}),b=null}let Le=new Hp;Le.setAnimationLoop(ie),this.setAnimationLoop=function(K){te=K},this.dispose=function(){}}},uy=new Ue,Zp=new Xe;Zp.set(-1,0,0,0,1,0,0,0,1);function py(i,e){function t(u,m){u.matrixAutoUpdate===!0&&u.updateMatrix(),m.value.copy(u.matrix)}function n(u,m){m.color.getRGB(u.fogColor.value,xh(i)),m.isFog?(u.fogNear.value=m.near,u.fogFar.value=m.far):m.isFogExp2&&(u.fogDensity.value=m.density)}function a(u,m,v,M,_){m.isNodeMaterial?m.uniformsNeedUpdate=!1:m.isMeshBasicMaterial?r(u,m):m.isMeshLambertMaterial?(r(u,m),m.envMap&&(u.envMapIntensity.value=m.envMapIntensity)):m.isMeshToonMaterial?(r(u,m),f(u,m)):m.isMeshPhongMaterial?(r(u,m),d(u,m),m.envMap&&(u.envMapIntensity.value=m.envMapIntensity)):m.isMeshStandardMaterial?(r(u,m),h(u,m),m.isMeshPhysicalMaterial&&p(u,m,_)):m.isMeshMatcapMaterial?(r(u,m),b(u,m)):m.isMeshDepthMaterial?r(u,m):m.isMeshDistanceMaterial?(r(u,m),g(u,m)):m.isMeshNormalMaterial?r(u,m):m.isLineBasicMaterial?(s(u,m),m.isLineDashedMaterial&&o(u,m)):m.isPointsMaterial?c(u,m,v,M):m.isSpriteMaterial?l(u,m):m.isShadowMaterial?(u.color.value.copy(m.color),u.opacity.value=m.opacity):m.isShaderMaterial&&(m.uniformsNeedUpdate=!1)}function r(u,m){u.opacity.value=m.opacity,m.color&&u.diffuse.value.copy(m.color),m.emissive&&u.emissive.value.copy(m.emissive).multiplyScalar(m.emissiveIntensity),m.map&&(u.map.value=m.map,t(m.map,u.mapTransform)),m.alphaMap&&(u.alphaMap.value=m.alphaMap,t(m.alphaMap,u.alphaMapTransform)),m.bumpMap&&(u.bumpMap.value=m.bumpMap,t(m.bumpMap,u.bumpMapTransform),u.bumpScale.value=m.bumpScale,m.side===Mn&&(u.bumpScale.value*=-1)),m.normalMap&&(u.normalMap.value=m.normalMap,t(m.normalMap,u.normalMapTransform),u.normalScale.value.copy(m.normalScale),m.side===Mn&&u.normalScale.value.negate()),m.displacementMap&&(u.displacementMap.value=m.displacementMap,t(m.displacementMap,u.displacementMapTransform),u.displacementScale.value=m.displacementScale,u.displacementBias.value=m.displacementBias),m.emissiveMap&&(u.emissiveMap.value=m.emissiveMap,t(m.emissiveMap,u.emissiveMapTransform)),m.specularMap&&(u.specularMap.value=m.specularMap,t(m.specularMap,u.specularMapTransform)),m.alphaTest>0&&(u.alphaTest.value=m.alphaTest);let v=e.get(m),M=v.envMap,_=v.envMapRotation;M&&(u.envMap.value=M,u.envMapRotation.value.setFromMatrix4(uy.makeRotationFromEuler(_)).transpose(),M.isCubeTexture&&M.isRenderTargetTexture===!1&&u.envMapRotation.value.premultiply(Zp),u.reflectivity.value=m.reflectivity,u.ior.value=m.ior,u.refractionRatio.value=m.refractionRatio),m.lightMap&&(u.lightMap.value=m.lightMap,u.lightMapIntensity.value=m.lightMapIntensity,t(m.lightMap,u.lightMapTransform)),m.aoMap&&(u.aoMap.value=m.aoMap,u.aoMapIntensity.value=m.aoMapIntensity,t(m.aoMap,u.aoMapTransform))}function s(u,m){u.diffuse.value.copy(m.color),u.opacity.value=m.opacity,m.map&&(u.map.value=m.map,t(m.map,u.mapTransform))}function o(u,m){u.dashSize.value=m.dashSize,u.totalSize.value=m.dashSize+m.gapSize,u.scale.value=m.scale}function c(u,m,v,M){u.diffuse.value.copy(m.color),u.opacity.value=m.opacity,u.size.value=m.size*v,u.scale.value=M*.5,m.map&&(u.map.value=m.map,t(m.map,u.uvTransform)),m.alphaMap&&(u.alphaMap.value=m.alphaMap,t(m.alphaMap,u.alphaMapTransform)),m.alphaTest>0&&(u.alphaTest.value=m.alphaTest)}function l(u,m){u.diffuse.value.copy(m.color),u.opacity.value=m.opacity,u.rotation.value=m.rotation,m.map&&(u.map.value=m.map,t(m.map,u.mapTransform)),m.alphaMap&&(u.alphaMap.value=m.alphaMap,t(m.alphaMap,u.alphaMapTransform)),m.alphaTest>0&&(u.alphaTest.value=m.alphaTest)}function d(u,m){u.specular.value.copy(m.specular),u.shininess.value=Math.max(m.shininess,1e-4)}function f(u,m){m.gradientMap&&(u.gradientMap.value=m.gradientMap)}function h(u,m){u.metalness.value=m.metalness,m.metalnessMap&&(u.metalnessMap.value=m.metalnessMap,t(m.metalnessMap,u.metalnessMapTransform)),u.roughness.value=m.roughness,m.roughnessMap&&(u.roughnessMap.value=m.roughnessMap,t(m.roughnessMap,u.roughnessMapTransform)),m.envMap&&(u.envMapIntensity.value=m.envMapIntensity)}function p(u,m,v){u.ior.value=m.ior,m.diffuseRoughness>0&&(u.diffuseRoughness.value=m.diffuseRoughness,m.diffuseRoughnessMap&&(u.diffuseRoughnessMap.value=m.diffuseRoughnessMap,t(m.diffuseRoughnessMap,u.diffuseRoughnessMapTransform))),m.sheen>0&&(u.sheenColor.value.copy(m.sheenColor).multiplyScalar(m.sheen),u.sheenRoughness.value=m.sheenRoughness,m.sheenColorMap&&(u.sheenColorMap.value=m.sheenColorMap,t(m.sheenColorMap,u.sheenColorMapTransform)),m.sheenRoughnessMap&&(u.sheenRoughnessMap.value=m.sheenRoughnessMap,t(m.sheenRoughnessMap,u.sheenRoughnessMapTransform))),m.clearcoat>0&&(u.clearcoat.value=m.clearcoat,u.clearcoatRoughness.value=m.clearcoatRoughness,m.clearcoatMap&&(u.clearcoatMap.value=m.clearcoatMap,t(m.clearcoatMap,u.clearcoatMapTransform)),m.clearcoatRoughnessMap&&(u.clearcoatRoughnessMap.value=m.clearcoatRoughnessMap,t(m.clearcoatRoughnessMap,u.clearcoatRoughnessMapTransform)),m.clearcoatNormalMap&&(u.clearcoatNormalMap.value=m.clearcoatNormalMap,t(m.clearcoatNormalMap,u.clearcoatNormalMapTransform),u.clearcoatNormalScale.value.copy(m.clearcoatNormalScale),m.side===Mn&&u.clearcoatNormalScale.value.negate())),m.dispersion>0&&(u.dispersion.value=m.dispersion),m.retroreflectivity>0&&(u.retroreflectivity.value=m.retroreflectivity),m.iridescence>0&&(u.iridescence.value=m.iridescence,u.iridescenceIOR.value=m.iridescenceIOR,u.iridescenceThicknessMinimum.value=m.iridescenceThicknessMinimum,u.iridescenceThicknessMaximum.value=m.iridescenceThicknessMaximum,m.iridescenceMap&&(u.iridescenceMap.value=m.iridescenceMap,t(m.iridescenceMap,u.iridescenceMapTransform)),m.iridescenceThicknessMap&&(u.iridescenceThicknessMap.value=m.iridescenceThicknessMap,t(m.iridescenceThicknessMap,u.iridescenceThicknessMapTransform))),m.transmission>0&&(u.transmission.value=m.transmission,u.transmissionSamplerMap.value=v.texture,u.transmissionSamplerSize.value.set(v.width,v.height),m.transmissionMap&&(u.transmissionMap.value=m.transmissionMap,t(m.transmissionMap,u.transmissionMapTransform)),u.thickness.value=m.thickness,m.thicknessMap&&(u.thicknessMap.value=m.thicknessMap,t(m.thicknessMap,u.thicknessMapTransform)),u.attenuationDistance.value=m.attenuationDistance,u.attenuationColor.value.copy(m.attenuationColor)),m.anisotropy>0&&(u.anisotropyVector.value.set(m.anisotropy*Math.cos(m.anisotropyRotation),m.anisotropy*Math.sin(m.anisotropyRotation)),m.anisotropyMap&&(u.anisotropyMap.value=m.anisotropyMap,t(m.anisotropyMap,u.anisotropyMapTransform))),u.specularIntensity.value=m.specularIntensity,u.specularColor.value.copy(m.specularColor),m.specularColorMap&&(u.specularColorMap.value=m.specularColorMap,t(m.specularColorMap,u.specularColorMapTransform)),m.specularIntensityMap&&(u.specularIntensityMap.value=m.specularIntensityMap,t(m.specularIntensityMap,u.specularIntensityMapTransform))}function b(u,m){m.matcap&&(u.matcap.value=m.matcap)}function g(u,m){let v=e.get(m).light;u.referencePosition.value.setFromMatrixPosition(v.matrixWorld),u.nearDistance.value=v.shadow.camera.near,u.farDistance.value=v.shadow.camera.far}return{refreshFogUniforms:n,refreshMaterialUniforms:a}}function my(i,e,t,n){let a={},r={};function s(v,M){let _=M.program;n.uniformBlockBinding(v,_,a[v.id])}function o(v,M){let _=a[v.id];_===void 0&&(b(v),_=c(v),a[v.id]=_,v.addEventListener("dispose",u));let S=M.program;n.updateUBOMapping(v,S);let w=e.render.frame;r[v.id]!==w&&(l(v),r[v.id]=w)}function c(v){let M=i.createBuffer(),_=v.__size,S=v.usage;return i.bindBuffer(i.UNIFORM_BUFFER,M),i.bufferData(i.UNIFORM_BUFFER,_,S),i.bindBuffer(i.UNIFORM_BUFFER,null),M}function l(v){let M=a[v.id],_=v.uniforms,S=v.__cache;i.bindBuffer(i.UNIFORM_BUFFER,M);for(let w=0,x=_.length;w<x;w++){let y=_[w];if(Array.isArray(y))for(let A=0,T=y.length;A<T;A++)d(y[A],w,A,S);else d(y,w,0,S)}i.bindBuffer(i.UNIFORM_BUFFER,null)}function d(v,M,_,S){if(h(v,M,_,S)===!0){let w=v.__offset,x=v.value;if(Array.isArray(x)){let y=0;for(let A=0;A<x.length;A++){let T=x[A],I=g(T,!0);f(T,v.__data,y),y+=I.storage/Float32Array.BYTES_PER_ELEMENT}}else f(x,v.__data,0);i.bufferSubData(i.UNIFORM_BUFFER,w,v.__data)}}function f(v,M,_){typeof v=="number"||typeof v=="boolean"?M[_]=v:v.isMatrix3?(M[_]=v.elements[0],M[_+1]=v.elements[1],M[_+2]=v.elements[2],M[_+3]=0,M[_+4]=v.elements[3],M[_+5]=v.elements[4],M[_+6]=v.elements[5],M[_+7]=0,M[_+8]=v.elements[6],M[_+9]=v.elements[7],M[_+10]=v.elements[8],M[_+11]=0):ArrayBuffer.isView(v)?M.set(v.subarray(0,M.length-_),_):v.toArray(M,_)}function h(v,M,_,S){let w=v.value,x=M+"_"+_;if(Array.isArray(w)){S[x]===void 0&&(S[x]=[]);let y=S[x],A=!1;for(let T=0;T<w.length;T++)p(w[T],y,T)===!0&&(A=!0);return A}return p(w,S,x)}function p(v,M,_){if(M[_]===void 0)return typeof v=="number"||typeof v=="boolean"?M[_]=v:ArrayBuffer.isView(v)?M[_]=v.slice():M[_]=v.clone(),!0;{let S=M[_];if(typeof v=="number"||typeof v=="boolean"){if(S!==v)return M[_]=v,!0}else{if(ArrayBuffer.isView(v))return!0;if(S.equals(v)===!1)return S.copy(v),!0}}return!1}function b(v){let M=v.uniforms,_=0,S=16;for(let x=0,y=M.length;x<y;x++){let A=Array.isArray(M[x])?M[x]:[M[x]];for(let T=0,I=A.length;T<I;T++){let k=A[T],E=Array.isArray(k.value)?k.value:[k.value],L=Array.isArray(M[x])||Array.isArray(k.value),F=_;for(let U=0,V=E.length;U<V;U++){let G=E[U],q=g(G,L),te=_%S,ie=te%q.boundary,Le=te+ie;_+=ie,Le!==0&&S-Le<q.storage&&(_+=S-Le),U===0&&(F=_),_+=q.storage}let z=k.type==="int"?Int32Array:k.type==="uint"?Uint32Array:Float32Array;k.__data=new z((_-F)/Float32Array.BYTES_PER_ELEMENT),k.__offset=F}}let w=_%S;return w>0&&(_+=S-w),v.__size=_,v.__cache={},this}function g(v,M){let _={boundary:0,storage:0};return typeof v=="number"||typeof v=="boolean"?(_.boundary=4,_.storage=4):v.isVector2?(_.boundary=8,_.storage=8):v.isVector3||v.isColor?(_.boundary=16,_.storage=12):v.isVector4?(_.boundary=16,_.storage=16):v.isMatrix3?(_.boundary=16,_.storage=48):v.isMatrix4?(_.boundary=16,_.storage=64):v.isTexture?Oe("WebGLRenderer: Texture samplers can not be part of an uniforms group."):ArrayBuffer.isView(v)?(_.boundary=16,_.storage=v.byteLength):Oe("WebGLRenderer: Unsupported uniform value type.",v),M===!0&&(_.boundary=16,_.storage=Math.ceil(_.storage/16)*16),_}function u(v){let M=v.target;M.removeEventListener("dispose",u),i.deleteBuffer(a[M.id]),delete a[M.id],delete r[M.id]}function m(){for(let v in a)i.deleteBuffer(a[v]);a={},r={}}return{bind:s,update:o,dispose:m}}var by=new Uint16Array([12469,15057,12620,14925,13266,14620,13807,14376,14323,13990,14545,13625,14713,13328,14840,12882,14931,12528,14996,12233,15039,11829,15066,11525,15080,11295,15085,10976,15082,10705,15073,10495,13880,14564,13898,14542,13977,14430,14158,14124,14393,13732,14556,13410,14702,12996,14814,12596,14891,12291,14937,11834,14957,11489,14958,11194,14943,10803,14921,10506,14893,10278,14858,9960,14484,14039,14487,14025,14499,13941,14524,13740,14574,13468,14654,13106,14743,12678,14818,12344,14867,11893,14889,11509,14893,11180,14881,10751,14852,10428,14812,10128,14765,9754,14712,9466,14764,13480,14764,13475,14766,13440,14766,13347,14769,13070,14786,12713,14816,12387,14844,11957,14860,11549,14868,11215,14855,10751,14825,10403,14782,10044,14729,9651,14666,9352,14599,9029,14967,12835,14966,12831,14963,12804,14954,12723,14936,12564,14917,12347,14900,11958,14886,11569,14878,11247,14859,10765,14828,10401,14784,10011,14727,9600,14660,9289,14586,8893,14508,8533,15111,12234,15110,12234,15104,12216,15092,12156,15067,12010,15028,11776,14981,11500,14942,11205,14902,10752,14861,10393,14812,9991,14752,9570,14682,9252,14603,8808,14519,8445,14431,8145,15209,11449,15208,11451,15202,11451,15190,11438,15163,11384,15117,11274,15055,10979,14994,10648,14932,10343,14871,9936,14803,9532,14729,9218,14645,8742,14556,8381,14461,8020,14365,7603,15273,10603,15272,10607,15267,10619,15256,10631,15231,10614,15182,10535,15118,10389,15042,10167,14963,9787,14883,9447,14800,9115,14710,8665,14615,8318,14514,7911,14411,7507,14279,7198,15314,9675,15313,9683,15309,9712,15298,9759,15277,9797,15229,9773,15166,9668,15084,9487,14995,9274,14898,8910,14800,8539,14697,8234,14590,7790,14479,7409,14367,7067,14178,6621,15337,8619,15337,8631,15333,8677,15325,8769,15305,8871,15264,8940,15202,8909,15119,8775,15022,8565,14916,8328,14804,8009,14688,7614,14569,7287,14448,6888,14321,6483,14088,6171,15350,7402,15350,7419,15347,7480,15340,7613,15322,7804,15287,7973,15229,8057,15148,8012,15046,7846,14933,7611,14810,7357,14682,7069,14552,6656,14421,6316,14251,5948,14007,5528,15356,5942,15356,5977,15353,6119,15348,6294,15332,6551,15302,6824,15249,7044,15171,7122,15070,7050,14949,6861,14818,6611,14679,6349,14538,6067,14398,5651,14189,5311,13935,4958,15359,4123,15359,4153,15356,4296,15353,4646,15338,5160,15311,5508,15263,5829,15188,6042,15088,6094,14966,6001,14826,5796,14678,5543,14527,5287,14377,4985,14133,4586,13869,4257,15360,1563,15360,1642,15358,2076,15354,2636,15341,3350,15317,4019,15273,4429,15203,4732,15105,4911,14981,4932,14836,4818,14679,4621,14517,4386,14359,4156,14083,3795,13808,3437,15360,122,15360,137,15358,285,15355,636,15344,1274,15322,2177,15281,2765,15215,3223,15120,3451,14995,3569,14846,3567,14681,3466,14511,3305,14344,3121,14037,2800,13753,2467,15360,0,15360,1,15359,21,15355,89,15346,253,15325,479,15287,796,15225,1148,15133,1492,15008,1749,14856,1882,14685,1886,14506,1783,14324,1608,13996,1398,13702,1183]),Wi=null;function gy(){return Wi===null&&(Wi=new is(by,16,16,Gi,wn),Wi.name="DFG_LUT",Wi.minFilter=Vt,Wi.magFilter=Vt,Wi.wrapS=ii,Wi.wrapT=ii,Wi.generateMipmaps=!1,Wi.needsUpdate=!0),Wi}var Ol=class{constructor(e={}){let{canvas:t=up(),context:n=null,depth:a=!0,stencil:r=!1,alpha:s=!1,antialias:o=!1,premultipliedAlpha:c=!0,preserveDrawingBuffer:l=!1,powerPreference:d="default",failIfMajorPerformanceCaveat:f=!1,reversedDepthBuffer:h=!1,outputBufferType:p=Pn}=e;this.isWebGLRenderer=!0;let b;if(n!==null){if(typeof WebGLRenderingContext<"u"&&n instanceof WebGLRenderingContext)throw new Error("THREE.WebGLRenderer: WebGL 1 is not supported since r163.");b=n.getContextAttributes().alpha}else b=s;let g=p,u=new Set([el,$c,Qc]),m=new Set([Pn,jn,fs,hr,Yc,Zc]),v=new Uint32Array(4),M=new Int32Array(4),_={textures:[],min:[],max:[],resolution:[],intensity:[]},S=null,w=null,x=[],y=[],A=null;this.domElement=t,this.debug={checkShaderErrors:!0,diagnostics:{keywords:!1},onShaderError:null},this.autoClear=!0,this.autoClearColor=!0,this.autoClearDepth=!0,this.autoClearStencil=!0,this.sortObjects=!0,this.clippingPlanes=[],this.localClippingEnabled=!1,this.toneMapping=zi,this.toneMappingExposure=1,this.transmissionResolutionScale=1;let T=this,I=!1,k=null,E=null,L=null,F=null;this._outputColorSpace=kt;let z=0,U=0,V=null,G=-1,q=null,te=new je,ie=new je,Le=null,K=new Pe(0),ce=0,he=t.width,Ee=t.height,le=1,Te=null,ht=null,re=new je(0,0,he,Ee),ze=new je(0,0,he,Ee),it=!1,Fe=new Pa,nt=new Dc,Ce=!1,He=!1,fe=new Ue,et=new N,Rt=new je,Ct={background:null,fog:null,environment:null,overrideMaterial:null,isScene:!0},Gt=!1;function Xt(){return V===null?le:1}let B=n;function Kt(C,O){return t.getContext(C,O)}let vt,mt,ue,Dt,Ge,We,P,R,j,ae,ee,me,pe,Q,Y,ge,Re,D,Z,se,de,be,Me;try{let C={alpha:!0,depth:a,stencil:r,antialias:o,premultipliedAlpha:c,preserveDrawingBuffer:l,powerPreference:d,failIfMajorPerformanceCaveat:f};if("setAttribute"in t&&t.setAttribute("data-engine",`three.js r${"188"}`),t.addEventListener("webglcontextlost",Ze,!1),t.addEventListener("webglcontextrestored",Ie,!1),t.addEventListener("webglcontextcreationerror",ve,!1),B===null){let O="webgl2";if(B=Kt(O,C),B===null)throw Kt(O)?new Error("THREE.WebGLRenderer: Error creating WebGL context with your selected attributes."):new Error("THREE.WebGLRenderer: Error creating WebGL context.")}Ne()}catch(C){throw t.removeEventListener("webglcontextlost",Ze,!1),t.removeEventListener("webglcontextrestored",Ie,!1),t.removeEventListener("webglcontextcreationerror",ve,!1),Je("WebGLRenderer: "+C.message),C}function Ne(){vt=new R3(B),vt.init(),de=new dy(B,vt),mt=new g3(B,vt,e,de),ue=new cy(B,vt),mt.reversedDepthBuffer&&h&&ue.buffers.depth.setReversed(!0),E=B.createFramebuffer(),L=B.createFramebuffer(),F=B.createFramebuffer(),Dt=new k3(B),Ge=new K2,We=new ly(B,vt,ue,Ge,mt,de,Dt),P=new E3(T),R=new I1(B),be=new m3(B,R),j=new C3(B,R,Dt,be),ae=new L3(B,j,R,be,Dt),D=new P3(B,mt,We),Y=new x3(Ge),ee=new X2(T,P,vt,mt,be,Y),me=new py(T,Ge),pe=new Y2,Q=new ny(vt),Re=new p3(T,P,ue,ae,b,c),ge=new oy(T,ae,mt),Me=new my(B,Dt,mt,ue),Z=new b3(B,vt,Dt),se=new I3(B,vt,Dt),Dt.programs=ee.programs,T.capabilities=mt,T.extensions=vt,T.properties=Ge,T.renderLists=pe,T.shadowMap=ge,T.state=ue,T.info=Dt}g!==Pn&&(A=new F3(g,t.width,t.height,o,a,r));let oe=new Ph(T,B);this.xr=oe,this.getContext=function(){return B},this.getContextAttributes=function(){return B.getContextAttributes()},this.forceContextLoss=function(){let C=vt.get("WEBGL_lose_context");C&&C.loseContext()},this.forceContextRestore=function(){let C=vt.get("WEBGL_lose_context");C&&C.restoreContext()},this.getPixelRatio=function(){return le},this.setPixelRatio=function(C){C===void 0||C===le||(le=C,this.setSize(he,Ee,!1))},this.getSize=function(C){return C.set(he,Ee)},this.setSize=function(C,O,J=!0){if(oe.isPresenting){Oe("WebGLRenderer: Can't change size while VR device is presenting.");return}he=C,Ee=O,t.width=Math.floor(C*le),t.height=Math.floor(O*le),J===!0&&(t.style.width=C+"px",t.style.height=O+"px"),A!==null&&A.setSize(t.width,t.height),this.setViewport(0,0,C,O)},this.getDrawingBufferSize=function(C){return C.set(he*le,Ee*le).floor()},this.setDrawingBufferSize=function(C,O,J){he=C,Ee=O,le=J,t.width=Math.floor(C*J),t.height=Math.floor(O*J),A!==null&&A.setSize(t.width,t.height),this.setViewport(0,0,C,O)},this.setEffects=function(C){if(g===Pn){Je("WebGLRenderer: setEffects() requires outputBufferType set to HalfFloatType or FloatType.");return}if(C){for(let O=0;O<C.length;O++)if(C[O].isOutputPass===!0){Oe("WebGLRenderer: OutputPass is not needed in setEffects(). Tone mapping and color space conversion are applied automatically.");break}}A.setEffects(C||[])},this.getCurrentViewport=function(C){return C.copy(te)},this.getViewport=function(C){return C.copy(re)},this.setViewport=function(C,O,J,W){C.isVector4?re.set(C.x,C.y,C.z,C.w):re.set(C,O,J,W),ue.viewport(te.copy(re).multiplyScalar(Xt()).round())},this.getScissor=function(C){return C.copy(ze)},this.setScissor=function(C,O,J,W){C.isVector4?ze.set(C.x,C.y,C.z,C.w):ze.set(C,O,J,W),ue.scissor(ie.copy(ze).multiplyScalar(Xt()).round())},this.getScissorTest=function(){return it},this.setScissorTest=function(C){ue.setScissorTest(it=C)},this.setOpaqueSort=function(C){Te=C},this.setTransparentSort=function(C){ht=C},this.getClearColor=function(C){return C.copy(Re.getClearColor())},this.setClearColor=function(){Re.setClearColor(...arguments)},this.getClearAlpha=function(){return Re.getClearAlpha()},this.setClearAlpha=function(){Re.setClearAlpha(...arguments)},this.clear=function(C=!0,O=!0,J=!0){let W=0;if(C){let X=!1;if(V!==null){let ye=V.texture.format;X=u.has(ye)}if(X){let ye=V.texture.type,Ae=m.has(ye),xe=Re.getClearColor(),we=Re.getClearAlpha(),Ve=xe.r,Ye=xe.g,ft=xe.b;Ae?(v[0]=Ve,v[1]=Ye,v[2]=ft,v[3]=we,B.clearBufferuiv(B.COLOR,0,v)):(M[0]=Ve,M[1]=Ye,M[2]=ft,M[3]=we,B.clearBufferiv(B.COLOR,0,M))}else W|=B.COLOR_BUFFER_BIT}O&&(W|=B.DEPTH_BUFFER_BIT,this.state.buffers.depth.setMask(!0)),J&&(W|=B.STENCIL_BUFFER_BIT,this.state.buffers.stencil.setMask(4294967295)),W!==0&&B.clear(W)},this.clearColor=function(){this.clear(!0,!1,!1)},this.clearDepth=function(){this.clear(!1,!0,!1)},this.clearStencil=function(){this.clear(!1,!1,!0)},this.setNodesHandler=function(C){C.setRenderer(this),k=C},this.dispose=function(){t.removeEventListener("webglcontextlost",Ze,!1),t.removeEventListener("webglcontextrestored",Ie,!1),t.removeEventListener("webglcontextcreationerror",ve,!1),A!==null&&A.dispose(),Re.dispose(),pe.dispose(),Q.dispose(),We.dispose(),Ge.dispose(),P.dispose(),ae.dispose(),j.dispose(),be.dispose(),Me.dispose(),ee.dispose(),oe.dispose(),oe.removeEventListener("sessionstart",jo),oe.removeEventListener("sessionend",Ir),$.stop()};function Ze(C){C.preventDefault(),Ys("WebGLRenderer: Context Lost."),I=!0}function Ie(){Ys("WebGLRenderer: Context Restored."),I=!1;let C=Dt.autoReset,O=ge.enabled,J=ge.autoUpdate,W=ge.needsUpdate,X=ge.type;Ne(),Dt.autoReset=C,ge.enabled=O,ge.autoUpdate=J,ge.needsUpdate=W,ge.type=X}function ve(C){Je("WebGLRenderer: A WebGL context could not be created. Reason: ",C.statusMessage)}function Ke(C){let O=C.target;O.removeEventListener("dispose",Ke),It(O)}function It(C){yn(C),Ge.remove(C)}function yn(C){let O=Ge.get(C).programs;O!==void 0&&(O.forEach(function(J){ee.releaseProgram(J)}),(C.isShaderMaterial||C.isNodeMaterial)&&ee.releaseShaderCache(C))}this.renderBufferDirect=function(C,O,J,W,X,ye){O===null&&(O=Ct);let Ae=X.isMesh&&X.matrixWorld.determinantAffine()<0,xe=Wt(C,O,J,W,X);ue.setMaterial(W,Ae);let we=J.index,Ve=1;if(W.wireframe===!0){if(we=j.getWireframeAttribute(J),we===void 0)return;Ve=2}let Ye=J.drawRange,ft=J.attributes.position,De=Ye.start*Ve,ct=(Ye.start+Ye.count)*Ve;ye!==null&&(De=Math.max(De,ye.start*Ve),ct=Math.min(ct,(ye.start+ye.count)*Ve)),we!==null?(De=Math.max(De,0),ct=Math.min(ct,we.count)):ft!=null&&(De=Math.max(De,0),ct=Math.min(ct,ft.count));let Yt=ct-De;if(Yt<0||Yt===1/0)return;be.setup(X,W,xe,J,we);let Bt,Ft=Z;if(we!==null&&(Bt=R.get(we),Ft=se,Ft.setIndex(Bt)),X.isMesh)W.wireframe===!0?(ue.setLineWidth(W.wireframeLinewidth*Xt()),Ft.setMode(B.LINES)):Ft.setMode(B.TRIANGLES);else if(X.isLine){let Rn=W.linewidth;Rn===void 0&&(Rn=1),ue.setLineWidth(Rn*Xt()),X.isLineSegments?Ft.setMode(B.LINES):X.isLineLoop?Ft.setMode(B.LINE_LOOP):Ft.setMode(B.LINE_STRIP)}else X.isPoints?Ft.setMode(B.POINTS):X.isSprite&&Ft.setMode(B.TRIANGLES);if(X.isBatchedMesh)if(vt.get("WEBGL_multi_draw"))Ft.renderMultiDraw(X._multiDrawStarts,X._multiDrawCounts,X._multiDrawCount);else{let Rn=X._multiDrawStarts,ke=X._multiDrawCounts,Un=X._multiDrawCount,wt=we?R.get(we).bytesPerElement:1,Wa=Ge.get(W).currentProgram.getUniforms();for(let Cn=0;Cn<Un;Cn++)Wa.setValue(B,"_gl_DrawID",Cn),Ft.render(Rn[Cn]/wt,ke[Cn])}else if(X.isInstancedMesh)Ft.renderInstances(De,Yt,X.count);else if(J.isInstancedBufferGeometry){let Rn=J._maxInstanceCount!==void 0?J._maxInstanceCount:1/0,ke=Math.min(J.instanceCount,Rn);Ft.renderInstances(De,Yt,ke)}else Ft.render(De,Yt)};function Rr(C,O,J,W){k!==null&&C.isNodeMaterial&&k.setObject(W,C),Ce===!0&&Y.setState(C,J,!1),C.transparent===!0&&C.side===yt&&C.forceSinglePass===!1?(C.side=Mn,C.needsUpdate=!0,$e(C,O,W),C.side=Bi,C.needsUpdate=!0,$e(C,O,W),C.side=yt):$e(C,O,W)}this.compile=function(C,O,J=null){J===null&&(J=C),k!==null&&k.renderStart(C,O,J),w=Q.get(J),w.init(O),y.push(w),J.traverseVisible(function(X){X.isLight&&X.layers.test(O.layers)&&(w.pushLight(X),X.castShadow&&w.pushShadow(X))}),C!==J&&C.traverseVisible(function(X){X.isLight&&X.layers.test(O.layers)&&(w.pushLight(X),X.castShadow&&w.pushShadow(X))}),w.setupLights(),k!==null&&k.updateLights(w.state.lightsArray),He=this.localClippingEnabled,Ce=Y.init(this.clippingPlanes,He),Ce===!0&&Y.setGlobalState(this.clippingPlanes,O),k!==null&&ge.render(w.state.shadowsArray,J,O);let W=new Set;return C.traverse(function(X){if(!(X.isMesh||X.isPoints||X.isLine||X.isSprite))return;let ye=X.material;if(ye)if(Array.isArray(ye))for(let Ae=0;Ae<ye.length;Ae++){let xe=ye[Ae];Rr(xe,J,O,X),W.add(xe)}else Rr(ye,J,O,X),W.add(ye)}),w=y.pop(),k!==null&&k.renderEnd(),W},this.compileAsync=function(C,O,J=null){let W=this.compile(C,O,J);return new Promise(X=>{function ye(){if(W.forEach(function(Ae){let we=Ge.get(Ae).currentProgram;(we===void 0||we.isReady())&&W.delete(Ae)}),W.size===0){X(C);return}setTimeout(ye,10)}vt.get("KHR_parallel_shader_compile")!==null?ye():setTimeout(ye,10)})};let Cr=null;function Vo(C){Cr&&Cr(C)}function jo(){$.stop()}function Ir(){$.start()}let $=new Hp;$.setAnimationLoop(Vo),typeof self<"u"&&$.setContext(self),this.setAnimationLoop=function(C){Cr=C,oe.setAnimationLoop(C),C===null?$.stop():$.start()},oe.addEventListener("sessionstart",jo),oe.addEventListener("sessionend",Ir),this.render=function(C,O){if(O!==void 0&&O.isCamera!==!0){Je("WebGLRenderer.render: camera is not an instance of THREE.Camera.");return}if(I===!0)return;k!==null&&k.renderStart(C,O);let J=oe.enabled===!0&&oe.isPresenting===!0,W=A!==null&&(V===null||J)&&A.begin(T,V);if(C.matrixWorldAutoUpdate===!0&&C.updateMatrixWorld(),O.parent===null&&O.matrixWorldAutoUpdate===!0&&O.updateMatrixWorld(),oe.enabled===!0&&oe.isPresenting===!0&&(A===null||A.isCompositing()===!1)&&(oe.cameraAutoUpdate===!0&&oe.updateCamera(O),O=oe.getCamera()),C.isScene===!0&&C.onBeforeRender(T,C,O,V),w=Q.get(C,y.length),w.init(O),w.state.textureUnits=We.getTextureUnits(),y.push(w),fe.multiplyMatrices(O.projectionMatrix,O.matrixWorldInverse),O.isArrayCamera?nt.setFromArrayCamera(O):Fe.setFromProjectionMatrix(fe,ai,O.reversedDepth),He=this.localClippingEnabled,Ce=Y.init(this.clippingPlanes,He),S=pe.get(C,x.length),S.init(),x.push(S),this.info.render.frame++,oe.enabled===!0&&oe.isPresenting===!0){let Ae=T.xr.getDepthSensingMesh();Ae!==null&&ne(Ae,O,-1/0,T.sortObjects)}ne(C,O,0,T.sortObjects),S.finish(),k!==null&&k.updateLights(w.state.lightsArray),T.sortObjects===!0&&S.sort(Te,ht),Gt=oe.enabled===!1||oe.isPresenting===!1||oe.hasDepthSensing()===!1,Gt&&Re.addToRenderList(S,C),this.info.autoReset===!0&&this.info.reset(),Ce===!0&&Y.beginShadows();let X=w.state.shadowsArray;if(ge.render(X,C,O),Ce===!0&&Y.endShadows(),(W&&A.hasRenderPass())===!1){let Ae=S.opaque,xe=S.transmissive;if(w.setupLights(),O.isArrayCamera){let we=O.cameras;if(xe.length>0)for(let Ve=0,Ye=we.length;Ve<Ye;Ve++){let ft=we[Ve];dt(Ae,xe,C,ft)}Gt&&Re.render(C);for(let Ve=0,Ye=we.length;Ve<Ye;Ve++){let ft=we[Ve];qe(S,C,ft,ft.viewport)}}else xe.length>0&&dt(Ae,xe,C,O),Gt&&Re.render(C),qe(S,C,O)}V!==null&&U===0&&(We.updateMultisampleRenderTarget(V),We.updateRenderTargetMipmap(V)),W&&A.end(T),C.isScene===!0&&C.onAfterRender(T,C,O),be.resetDefaultState(),G=-1,q=null,y.pop(),y.length>0?(w=y[y.length-1],We.setTextureUnits(w.state.textureUnits),Ce===!0&&Y.setGlobalState(T.clippingPlanes,w.state.camera)):w=null,x.pop(),x.length>0?S=x[x.length-1]:S=null,k!==null&&k.renderEnd()};function ne(C,O,J,W){if(C.visible===!1)return;if(C.layers.test(O.layers)){if(C.isGroup)J=C.renderOrder;else if(C.isLOD)C.autoUpdate===!0&&C.update(O);else if(C.isLight)w.pushLight(C),C.castShadow&&w.pushShadow(C);else if(C.isSprite){let Ae=O.isArrayCamera?nt:Fe;if(!C.frustumCulled||C.intersectsFrustum(Ae)){W&&Rt.setFromMatrixPosition(C.matrixWorld).applyMatrix4(fe);let xe=ae.update(C),we=C.material;we.visible&&S.push(C,xe,we,J,Rt.z,null,O)}}else if(C.isMesh||C.isLine||C.isPoints){let Ae=O.isArrayCamera?nt:Fe;if(!C.frustumCulled||C.intersectsFrustum(Ae)){let xe=ae.update(C),we=C.material;if(W&&(C.boundingSphere!==void 0?(C.boundingSphere===null&&C.computeBoundingSphere(),Rt.copy(C.boundingSphere.center)):(xe.boundingSphere===null&&xe.computeBoundingSphere(),Rt.copy(xe.boundingSphere.center)),Rt.applyMatrix4(C.matrixWorld).applyMatrix4(fe)),Array.isArray(we)){let Ve=xe.groups;for(let Ye=0,ft=Ve.length;Ye<ft;Ye++){let De=Ve[Ye],ct=we[De.materialIndex];ct&&ct.visible&&S.push(C,xe,ct,J,Rt.z,De,O)}}else we.visible&&S.push(C,xe,we,J,Rt.z,null,O)}}}let ye=C.children;for(let Ae=0,xe=ye.length;Ae<xe;Ae++)ne(ye[Ae],O,J,W)}function qe(C,O,J,W){let{opaque:X,transmissive:ye,transparent:Ae}=C;w.setupLightsView(J),Ce===!0&&Y.setGlobalState(T.clippingPlanes,J),W&&ue.viewport(te.copy(W)),X.length>0&&nn(X,O,J),ye.length>0&&nn(ye,O,J),Ae.length>0&&nn(Ae,O,J),ue.buffers.depth.setTest(!0),ue.buffers.depth.setMask(!0),ue.buffers.color.setMask(!0),ue.setPolygonOffset(!1)}function dt(C,O,J,W){if((J.isScene===!0?J.overrideMaterial:null)!==null)return;if(w.state.transmissionRenderTarget[W.id]===void 0){let De=vt.has("EXT_color_buffer_half_float")||vt.has("EXT_color_buffer_float");w.state.transmissionRenderTarget[W.id]=new dn(1,1,{generateMipmaps:!0,type:De?wn:Pn,minFilter:si,samples:Math.max(4,mt.samples),stencilBuffer:r,resolveDepthBuffer:!1,resolveStencilBuffer:!1,storeMultisampledDepthBuffer:!1,storeMultisampledStencilBuffer:!1,colorSpace:rt.workingColorSpace})}let ye=w.state.transmissionRenderTarget[W.id],Ae=W.viewport||te;ye.setSize(Ae.z*T.transmissionResolutionScale,Ae.w*T.transmissionResolutionScale);let xe=T.getRenderTarget(),we=T.getActiveCubeFace(),Ve=T.getActiveMipmapLevel();T.setRenderTarget(ye),T.getClearColor(K),ce=T.getClearAlpha(),ce<1&&T.setClearColor(16777215,.5),T.clear(),Gt&&Re.render(J);let Ye=T.toneMapping;T.toneMapping=zi;let ft=W.viewport;if(W.viewport!==void 0&&(W.viewport=void 0),w.setupLightsView(W),Ce===!0&&Y.setGlobalState(T.clippingPlanes,W),nn(C,J,W),We.updateMultisampleRenderTarget(ye),We.updateRenderTargetMipmap(ye),vt.has("WEBGL_multisampled_render_to_texture")===!1){let De=!1;for(let ct=0,Yt=O.length;ct<Yt;ct++){let Bt=O[ct],{object:Ft,geometry:Rn,material:ke,group:Un}=Bt;if(ke.side===yt&&Ft.layers.test(W.layers)){let wt=ke.side;ke.side=Mn,ke.needsUpdate=!0,ti(Ft,J,W,Rn,ke,Un),ke.side=wt,ke.needsUpdate=!0,De=!0}}De===!0&&(We.updateMultisampleRenderTarget(ye),We.updateRenderTargetMipmap(ye))}T.setRenderTarget(xe,we,Ve),T.setClearColor(K,ce),ft!==void 0&&(W.viewport=ft),T.toneMapping=Ye}function nn(C,O,J){let W=O.isScene===!0?O.overrideMaterial:null;for(let X=0,ye=C.length;X<ye;X++){let Ae=C[X],{object:xe,geometry:we,group:Ve}=Ae,Ye=Ae.material;Ye.allowOverride===!0&&W!==null&&(Ye=W),xe.layers.test(J.layers)&&ti(xe,O,J,we,Ye,Ve)}}function ti(C,O,J,W,X,ye){k!==null&&X.isNodeMaterial&&k.setObject(C,X),C.onBeforeRender(T,O,J,W,X,ye),C.modelViewMatrix.multiplyMatrices(J.matrixWorldInverse,C.matrixWorld),C.normalMatrix.getNormalMatrix(C.modelViewMatrix),X.onBeforeRender(T,O,J,W,C,ye),X.transparent===!0&&X.side===yt&&X.forceSinglePass===!1?(X.side=Mn,X.needsUpdate=!0,T.renderBufferDirect(J,O,W,X,C,ye),X.side=Bi,X.needsUpdate=!0,T.renderBufferDirect(J,O,W,X,C,ye),X.side=yt):T.renderBufferDirect(J,O,W,X,C,ye),C.onAfterRender(T,O,J,W,X,ye)}function at(C){let O=0;for(let J of C)J.texture!==null&&O++;return O}function $e(C,O,J){O.isScene!==!0&&(O=Ct);let W=Ge.get(C),X=w.state.lights,ye=w.state.shadowsArray,Ae=X.state.version,xe=ee.getParameters(C,X.state,ye,O,J,w.state.lightProbeGridArray),we=ee.getProgramCacheKey(xe),Ve=W.programs;W.environment=C.isMeshStandardMaterial||C.isMeshLambertMaterial||C.isMeshPhongMaterial?O.environment:null,W.fog=O.fog;let Ye=C.isMeshStandardMaterial||C.isMeshLambertMaterial&&!C.envMap||C.isMeshPhongMaterial&&!C.envMap;W.envMap=P.get(C.envMap||W.environment,Ye),W.envMapRotation=W.environment!==null&&C.envMap===null?O.environmentRotation:C.envMapRotation,Ve===void 0&&(C.addEventListener("dispose",Ke),Ve=new Map,W.programs=Ve,W.programVariants=new Map);let ft=Ve.get(we);if(ft!==void 0){if(W.currentProgram===ft&&W.lightsStateVersion===Ae)return Ci(C,xe),ft}else xe.uniforms=ee.getUniforms(C),k!==null&&C.isNodeMaterial&&k.build(C,J,xe),C.onBeforeCompile(xe,T),ft=ee.acquireProgram(xe,we),Ve.set(we,ft),W.uniforms=xe.uniforms;let De=W.uniforms;return(!C.isShaderMaterial&&!C.isRawShaderMaterial||C.clipping===!0)&&(De.clippingPlanes=Y.uniform),Ci(C,xe),W.needsLights=kr(C),W.lightsStateVersion=Ae,W.needsLights&&(De.ambientLightColor.value=X.state.ambient,De.sunLights.value=X.state.sun,De.sunLightShadows.value=X.state.sunShadow,De.directionalLights.value=X.state.directional,De.directionalLightShadows.value=X.state.directionalShadow,De.spotLights.value=X.state.spot,De.spotLightShadows.value=X.state.spotShadow,De.rectAreaLights.value=X.state.rectArea,De.ltc_1.value=X.state.rectAreaLTC1,De.ltc_2.value=X.state.rectAreaLTC2,De.pointLights.value=X.state.point,De.pointLightShadows.value=X.state.pointShadow,De.hemisphereLights.value=X.state.hemi,De.sunShadowMatrix.value=X.state.sunShadowMatrix,De.sunShadowCascade.value=X.state.sunShadowCascade,De.directionalShadowMatrix.value=X.state.directionalShadowMatrix,De.spotLightMatrix.value=X.state.spotLightMatrix,De.spotLightMap.value=X.state.spotLightMap,De.pointShadowMatrix.value=X.state.pointShadowMatrix),W.numLightProbeGrids=at(w.state.lightProbeGridArray),W.currentProgram=ft,W.uniformsList=null,ft}function Jt(C,O,J,W,X){let ye=Ge.get(C),Ae=ye.currentProgram.id+","+W+","+X,xe=ye.programVariants.get(Ae);return xe===void 0?(xe=$e(C,O,J),ye.programVariants.set(Ae,xe)):(ye.currentProgram=xe,ye.uniformsList=null,ye.outputColorSpace=W,ye.toneMapping=X),xe}function Qi(C){if(C.uniformsList===null){let O=C.currentProgram.getUniforms();C.uniformsList=ms.seqWithValue(O.seq,C.uniforms)}return C.uniformsList}function Ci(C,O){let J=Ge.get(C);J.outputColorSpace=O.outputColorSpace,J.batching=O.batching,J.batchingColor=O.batchingColor,J.instancing=O.instancing,J.instancingColor=O.instancingColor,J.instancingMorph=O.instancingMorph,J.skinning=O.skinning,J.morphTargets=O.morphTargets,J.morphNormals=O.morphNormals,J.morphColors=O.morphColors,J.morphTargetsCount=O.morphTargetsCount,J.numClippingPlanes=O.numClippingPlanes,J.numIntersection=O.numClipIntersection,J.vertexAlphas=O.vertexAlphas,J.vertexTangents=O.vertexTangents,J.toneMapping=O.toneMapping}function Wt(C,O,J,W,X){O.isScene!==!0&&(O=Ct),We.resetTextureUnits();let ye=O.fog,Ae=W.isMeshStandardMaterial||W.isMeshLambertMaterial||W.isMeshPhongMaterial?O.environment:null,xe=V===null?T.outputColorSpace:V.isXRRenderTarget===!0?V.texture.colorSpace:rt.workingColorSpace,we=W.isMeshStandardMaterial||W.isMeshLambertMaterial&&!W.envMap||W.isMeshPhongMaterial&&!W.envMap,Ve=P.get(W.envMap||Ae,we),Ye=W.vertexColors===!0&&!!J.attributes.color&&J.attributes.color.itemSize===4,ft=!!J.attributes.tangent&&(!!W.normalMap||W.anisotropy>0),De=!!J.morphAttributes.position,ct=!!J.morphAttributes.normal,Yt=!!J.morphAttributes.color,Bt=zi;W.toneMapped&&(V===null||V.isXRRenderTarget===!0)&&(Bt=T.toneMapping);let Ft=J.morphAttributes.position||J.morphAttributes.normal||J.morphAttributes.color,Rn=Ft!==void 0?Ft.length:0,ke=Ge.get(W),Un=w.state.lights;if(Ce===!0&&(He===!0||C!==q)){let Ht=C===q&&W.id===G;Y.setState(W,C,Ht)}let wt=!1,Wa=!1;W.version===ke.__version?ke.needsLights&&ke.lightsStateVersion!==Un.state.version||X.isBatchedMesh&&ke.batching===!1||!X.isBatchedMesh&&ke.batching===!0||X.isBatchedMesh&&ke.batchingColor===!0&&X._colorsTexture===null||X.isBatchedMesh&&ke.batchingColor===!1&&X._colorsTexture!==null||X.isInstancedMesh&&ke.instancing===!1||!X.isInstancedMesh&&ke.instancing===!0||X.isSkinnedMesh&&ke.skinning===!1||!X.isSkinnedMesh&&ke.skinning===!0||X.isInstancedMesh&&ke.instancingColor===!0&&X.instanceColor===null||X.isInstancedMesh&&ke.instancingColor===!1&&X.instanceColor!==null||X.isInstancedMesh&&ke.instancingMorph===!0&&X.morphTexture===null||X.isInstancedMesh&&ke.instancingMorph===!1&&X.morphTexture!==null||ke.envMap!==Ve||W.fog===!0&&ke.fog!==ye||ke.numClippingPlanes!==void 0&&(ke.numClippingPlanes!==Y.numPlanes||ke.numIntersection!==Y.numIntersection)||ke.vertexAlphas!==Ye||ke.vertexTangents!==ft||ke.morphTargets!==De||ke.morphNormals!==ct||ke.morphColors!==Yt||ke.morphTargetsCount!==Rn||ke.numLightProbeGrids!==at(w.state.lightProbeGridArray)?wt=!0:(ke.outputColorSpace!==xe||ke.toneMapping!==Bt)&&(Wa=!0):(wt=!0,ke.__version=W.version);let Cn=ke.currentProgram;(wt===!0||Wa===!0)&&(Cn=Wa===!0?Jt(W,O,X,xe,Bt):$e(W,O,X),k&&W.isNodeMaterial&&k.onUpdateProgram(W,Cn,ke));let Wo=!1,Ta=!1,qa=!1,gt=Cn.getUniforms(),mn=ke.uniforms;if(ue.useProgram(Cn.program)&&(Wo=!0,Ta=!0,qa=!0),W.id!==G&&(G=W.id,Ta=!0),Wo||q!==C){ue.buffers.depth.getReversed()&&C.reversedDepth!==!0&&(C._reversedDepth=!0,C.updateProjectionMatrix()),gt.setValue(B,"projectionMatrix",C.projectionMatrix),gt.setValue(B,"viewMatrix",C.matrixWorldInverse);let on=gt.map.cameraPosition;on!==void 0&&on.setValue(B,et.setFromMatrixPosition(C.matrixWorld)),mt.logarithmicDepthBuffer&&gt.setValue(B,"logDepthBufFC",2/(Math.log(C.far+1)/Math.LN2)),(W.isMeshPhongMaterial||W.isMeshToonMaterial||W.isMeshLambertMaterial||W.isMeshBasicMaterial||W.isMeshStandardMaterial||W.isShaderMaterial)&&gt.setValue(B,"isOrthographic",C.isOrthographicCamera===!0),q!==C&&(q=C,Ta=!0,qa=!0)}if(ke.needsLights&&(Un.state.sunShadowMap.length>0&&gt.setValue(B,"sunShadowMap",Un.state.sunShadowMap,We),Un.state.directionalShadowMap.length>0&&gt.setValue(B,"directionalShadowMap",Un.state.directionalShadowMap,We),Un.state.spotShadowMap.length>0&&gt.setValue(B,"spotShadowMap",Un.state.spotShadowMap,We),Un.state.pointShadowMap.length>0&&gt.setValue(B,"pointShadowMap",Un.state.pointShadowMap,We)),X.isSkinnedMesh){gt.setOptional(B,X,"bindMatrix"),gt.setOptional(B,X,"bindMatrixInverse");let Ht=X.skeleton;Ht&&(Ht.boneTexture===null&&Ht.computeBoneTexture(),gt.setValue(B,"boneTexture",Ht.boneTexture,We))}X.isBatchedMesh&&(gt.setOptional(B,X,"batchingTexture"),gt.setValue(B,"batchingTexture",X._matricesTexture,We),gt.setOptional(B,X,"batchingIdTexture"),gt.setValue(B,"batchingIdTexture",X._indirectTexture,We),gt.setOptional(B,X,"batchingColorTexture"),X._colorsTexture!==null&&gt.setValue(B,"batchingColorTexture",X._colorsTexture,We));let mi=J.morphAttributes;if((mi.position!==void 0||mi.normal!==void 0||mi.color!==void 0)&&D.update(X,J,Cn),(Ta||ke.receiveShadow!==X.receiveShadow)&&(ke.receiveShadow=X.receiveShadow,gt.setValue(B,"receiveShadow",X.receiveShadow)),(W.isMeshStandardMaterial||W.isMeshLambertMaterial||W.isMeshPhongMaterial)&&W.envMap===null&&O.environment!==null&&(mn.envMapIntensity.value=O.environmentIntensity),mn.dfgLUT!==void 0&&(mn.dfgLUT.value=gy()),Ta){if(gt.setValue(B,"toneMappingExposure",T.toneMappingExposure),ke.needsLights&&Aa(mn,qa),ye&&W.fog===!0&&me.refreshFogUniforms(mn,ye),me.refreshMaterialUniforms(mn,W,le,Ee,w.state.transmissionRenderTarget[C.id]),ke.needsLights&&ke.numLightProbeGrids>0){let Ht=_,on=0;for(let Ii of w.state.lightProbeGridArray)Ii.texture!==null&&(Ht.textures[on]=Ii.texture,Ht.min[on]=Ii.boundingBox.min,Ht.max[on]=Ii.boundingBox.max,Ht.resolution[on]=Ii.resolution,Ht.intensity[on]=Ii.intensity,on++);for(let Ii in Ht)Ht[Ii].length=on;mn.probesSH.value=Ht.textures,mn.probesMin.value=Ht.min,mn.probesMax.value=Ht.max,mn.probesResolution.value=Ht.resolution,mn.probesIntensity.value=Ht.intensity}ms.upload(B,Qi(ke),mn,We)}if(W.isShaderMaterial&&W.uniformsNeedUpdate===!0&&(ms.upload(B,Qi(ke),mn,We),W.uniformsNeedUpdate=!1),W.isSpriteMaterial&&gt.setValue(B,"center",X.center),gt.setValue(B,"modelViewMatrix",X.modelViewMatrix),gt.setValue(B,"normalMatrix",X.normalMatrix),gt.setValue(B,"modelMatrix",X.matrixWorld),W.uniformsGroups!==void 0){let Ht=W.uniformsGroups;for(let on=0,Ii=Ht.length;on<Ii;on++){let Wf=Ht[on];Me.update(Wf,Cn),Me.bind(Wf,Cn)}}return Cn}function Aa(C,O){C.ambientLightColor.needsUpdate=O,C.sunLights.needsUpdate=O,C.sunLightShadows.needsUpdate=O,C.directionalLights.needsUpdate=O,C.directionalLightShadows.needsUpdate=O,C.pointLights.needsUpdate=O,C.pointLightShadows.needsUpdate=O,C.spotLights.needsUpdate=O,C.spotLightShadows.needsUpdate=O,C.rectAreaLights.needsUpdate=O,C.hemisphereLights.needsUpdate=O}function kr(C){return C.isMeshLambertMaterial||C.isMeshToonMaterial||C.isMeshPhongMaterial||C.isMeshStandardMaterial||C.isShadowMaterial||C.isShaderMaterial&&C.lights===!0}this.getActiveCubeFace=function(){return z},this.getActiveMipmapLevel=function(){return U},this.getRenderTarget=function(){return V},this.setRenderTargetTextures=function(C,O,J){let W=Ge.get(C);W.__autoAllocateDepthBuffer=C.resolveDepthBuffer===!1,W.__autoAllocateDepthBuffer===!1&&(W.__useRenderToTexture=!1),Ge.get(C.texture).__webglTexture=O,Ge.get(C.depthTexture).__webglTexture=W.__autoAllocateDepthBuffer?void 0:J,W.__hasExternalTextures=!0},this.setRenderTargetFramebuffer=function(C,O){let J=Ge.get(C);J.__webglFramebuffer=O,J.__useDefaultFramebuffer=O===void 0},this.setRenderTarget=function(C,O=0,J=0){V=C,z=O,U=J;let W=null,X=!1,ye=!1;if(C){let xe=Ge.get(C);if(xe.__useDefaultFramebuffer!==void 0){ue.bindFramebuffer(B.FRAMEBUFFER,xe.__webglFramebuffer),te.copy(C.viewport),ie.copy(C.scissor),Le=C.scissorTest,ue.viewport(te),ue.scissor(ie),ue.setScissorTest(Le),G=-1;return}else if(xe.__webglFramebuffer===void 0)We.setupRenderTarget(C);else if(xe.__hasExternalTextures)We.rebindTextures(C,Ge.get(C.texture).__webglTexture,Ge.get(C.depthTexture).__webglTexture);else if(C.depthBuffer){let Ye=C.depthTexture;if(xe.__boundDepthTexture!==Ye){if(Ye!==null&&Ge.has(Ye)&&(C.width!==Ye.image.width||C.height!==Ye.image.height))throw new Error("THREE.WebGLRenderer: Attached DepthTexture is initialized to the incorrect size.");We.setupDepthRenderbuffer(C)}}let we=C.texture;(we.isData3DTexture||we.isDataArrayTexture||we.isCompressedArrayTexture)&&(ye=!0);let Ve=Ge.get(C).__webglFramebuffer;C.isWebGLCubeRenderTarget?(Array.isArray(Ve[O])?W=Ve[O][J]:W=Ve[O],X=!0):C.samples>0&&We.useMultisampledRTT(C)===!1?W=Ge.get(C).__webglMultisampledFramebuffer:Array.isArray(Ve)?W=Ve[J]:W=Ve,te.copy(C.viewport),ie.copy(C.scissor),Le=C.scissorTest}else te.copy(re).multiplyScalar(le).round(),ie.copy(ze).multiplyScalar(le).round(),Le=it;if(J!==0&&(W=E),ue.bindFramebuffer(B.FRAMEBUFFER,W)&&ue.drawBuffers(C,W),ue.viewport(te),ue.scissor(ie),ue.setScissorTest(Le),X){let xe=Ge.get(C.texture);B.framebufferTexture2D(B.FRAMEBUFFER,B.COLOR_ATTACHMENT0,B.TEXTURE_CUBE_MAP_POSITIVE_X+O,xe.__webglTexture,J)}else if(ye){let xe=O;for(let we=0;we<C.textures.length;we++){let Ve=Ge.get(C.textures[we]);B.framebufferTextureLayer(B.FRAMEBUFFER,B.COLOR_ATTACHMENT0+we,Ve.__webglTexture,J,xe)}}else if(C!==null&&J!==0){let xe=Ge.get(C.texture);B.framebufferTexture2D(B.FRAMEBUFFER,B.COLOR_ATTACHMENT0,B.TEXTURE_2D,xe.__webglTexture,J)}G=-1};function Ns(C){let O=Ge.get(C);return(O.__readFormat!==C.format||O.__readType!==C.type)&&(O.__readFormat=C.format,O.__readType=C.type,O.__formatReadable=mt.textureFormatReadable(C.format),O.__typeReadable=mt.textureTypeReadable(C.type)),O}this.readRenderTargetPixels=function(C,O,J,W,X,ye,Ae,xe=0){if(!(C&&C.isWebGLRenderTarget)){Je("WebGLRenderer.readRenderTargetPixels: renderTarget is not THREE.WebGLRenderTarget.");return}let we=Ge.get(C).__webglFramebuffer;if(C.isWebGLCubeRenderTarget&&Ae!==void 0&&(we=we[Ae]),Array.isArray(we)&&(we=we[0]),we){let Ve=ue.getBoundFramebuffer(B.READ_FRAMEBUFFER);ue.bindFramebuffer(B.READ_FRAMEBUFFER,we);try{let Ye=C.textures[xe],ft=Ye.format,De=Ye.type;C.textures.length>1&&B.readBuffer(B.COLOR_ATTACHMENT0+xe);let ct=Ns(Ye);if(ct.__formatReadable===!1){Je("WebGLRenderer.readRenderTargetPixels: renderTarget is not in RGBA or implementation defined format.");return}if(ct.__typeReadable===!1){Je("WebGLRenderer.readRenderTargetPixels: renderTarget is not in UnsignedByteType or implementation defined type.");return}O>=0&&O<=C.width-W&&J>=0&&J<=C.height-X&&B.readPixels(O,J,W,X,de.convert(ft),de.convert(De),ye)}finally{ue.bindFramebuffer(B.READ_FRAMEBUFFER,Ve)}}},this.readRenderTargetPixelsAsync=async function(C,O,J,W,X,ye,Ae,xe=0){if(!(C&&C.isWebGLRenderTarget))throw new Error("THREE.WebGLRenderer.readRenderTargetPixels: renderTarget is not THREE.WebGLRenderTarget.");let we=Ge.get(C).__webglFramebuffer;if(C.isWebGLCubeRenderTarget&&Ae!==void 0&&(we=we[Ae]),Array.isArray(we)&&(we=we[0]),we)if(O>=0&&O<=C.width-W&&J>=0&&J<=C.height-X){let Ve=ue.getBoundFramebuffer(B.READ_FRAMEBUFFER);ue.bindFramebuffer(B.READ_FRAMEBUFFER,we);let Ye=C.textures[xe],ft=Ye.format,De=Ye.type;C.textures.length>1&&B.readBuffer(B.COLOR_ATTACHMENT0+xe);let ct=Ns(Ye);if(ct.__formatReadable===!1)throw new Error("THREE.WebGLRenderer.readRenderTargetPixelsAsync: renderTarget is not in RGBA or implementation defined format.");if(ct.__typeReadable===!1)throw new Error("THREE.WebGLRenderer.readRenderTargetPixelsAsync: renderTarget is not in UnsignedByteType or implementation defined type.");let Yt=B.createBuffer();B.bindBuffer(B.PIXEL_PACK_BUFFER,Yt),B.bufferData(B.PIXEL_PACK_BUFFER,ye.byteLength,B.STREAM_READ),B.readPixels(O,J,W,X,de.convert(ft),de.convert(De),0),B.bindBuffer(B.PIXEL_PACK_BUFFER,null),ue.bindFramebuffer(B.READ_FRAMEBUFFER,Ve);let Bt=B.fenceSync(B.SYNC_GPU_COMMANDS_COMPLETE,0);return B.flush(),await mp(B,Bt,4),B.bindBuffer(B.PIXEL_PACK_BUFFER,Yt),B.getBufferSubData(B.PIXEL_PACK_BUFFER,0,ye),B.bindBuffer(B.PIXEL_PACK_BUFFER,null),B.deleteBuffer(Yt),B.deleteSync(Bt),ye}else throw new Error("THREE.WebGLRenderer.readRenderTargetPixelsAsync: requested read bounds are out of range.")},this.copyFramebufferToTexture=function(C,O=null,J=0){let W=Math.pow(2,-J),X=Math.floor(C.image.width*W),ye=Math.floor(C.image.height*W),Ae=O!==null?O.x:0,xe=O!==null?O.y:0;We.setTexture2D(C,0),ue.activeTexture(B.TEXTURE0),B.copyTexSubImage2D(B.TEXTURE_2D,J,0,0,Ae,xe,X,ye),ue.unbindTexture()},this.copyTextureToTexture=function(C,O,J=null,W=null,X=0,ye=0){let Ae,xe,we,Ve,Ye,ft,De,ct,Yt,Bt=C.isCompressedTexture?C.mipmaps[ye]:C.image;if(J!==null)Ae=J.max.x-J.min.x,xe=J.max.y-J.min.y,we=J.isBox3?J.max.z-J.min.z:1,Ve=J.min.x,Ye=J.min.y,ft=J.isBox3?J.min.z:0;else{let gt=Math.pow(2,-X);Ae=Math.floor(C.width*gt),xe=Math.floor(C.height*gt),C.isDataArrayTexture?we=Bt.depth:C.isData3DTexture?we=Math.floor(Bt.depth*gt):we=1,Ve=0,Ye=0,ft=0}W!==null?(De=W.x,ct=W.y,Yt=W.z):(De=0,ct=0,Yt=0);let Ft=de.convert(O.format),Rn=de.convert(O.type),ke;O.isData3DTexture?(We.setTexture3D(O,0),ke=B.TEXTURE_3D):O.isDataArrayTexture||O.isCompressedArrayTexture?(We.setTexture2DArray(O,0),ke=B.TEXTURE_2D_ARRAY):(We.setTexture2D(O,0),ke=B.TEXTURE_2D),ue.activeTexture(B.TEXTURE0),ue.pixelStorei(B.UNPACK_FLIP_Y_WEBGL,O.flipY),ue.pixelStorei(B.UNPACK_PREMULTIPLY_ALPHA_WEBGL,O.premultiplyAlpha),ue.pixelStorei(B.UNPACK_ALIGNMENT,O.unpackAlignment);let Un=ue.getParameter(B.UNPACK_ROW_LENGTH),wt=ue.getParameter(B.UNPACK_IMAGE_HEIGHT),Wa=ue.getParameter(B.UNPACK_SKIP_PIXELS),Cn=ue.getParameter(B.UNPACK_SKIP_ROWS),Wo=ue.getParameter(B.UNPACK_SKIP_IMAGES);ue.pixelStorei(B.UNPACK_ROW_LENGTH,Bt.width),ue.pixelStorei(B.UNPACK_IMAGE_HEIGHT,Bt.height),ue.pixelStorei(B.UNPACK_SKIP_PIXELS,Ve),ue.pixelStorei(B.UNPACK_SKIP_ROWS,Ye),ue.pixelStorei(B.UNPACK_SKIP_IMAGES,ft);let Ta=C.isDataArrayTexture||C.isData3DTexture,qa=O.isDataArrayTexture||O.isData3DTexture;if(C.isDepthTexture){let gt=Ge.get(C),mn=Ge.get(O),mi=Ge.get(gt.__renderTarget),Ht=Ge.get(mn.__renderTarget);ue.bindFramebuffer(B.READ_FRAMEBUFFER,mi.__webglFramebuffer),ue.bindFramebuffer(B.DRAW_FRAMEBUFFER,Ht.__webglFramebuffer);for(let on=0;on<we;on++)Ta&&(B.framebufferTextureLayer(B.READ_FRAMEBUFFER,B.COLOR_ATTACHMENT0,Ge.get(C).__webglTexture,X,ft+on),B.framebufferTextureLayer(B.DRAW_FRAMEBUFFER,B.COLOR_ATTACHMENT0,Ge.get(O).__webglTexture,ye,Yt+on)),B.blitFramebuffer(Ve,Ye,Ve+Ae,Ye+xe,De,ct,De+Ae,ct+xe,B.DEPTH_BUFFER_BIT,B.NEAREST);ue.bindFramebuffer(B.READ_FRAMEBUFFER,null),ue.bindFramebuffer(B.DRAW_FRAMEBUFFER,null)}else if(X!==0||C.isRenderTargetTexture||Ge.has(C)){let gt=Ge.get(C),mn=Ge.get(O);ue.bindFramebuffer(B.READ_FRAMEBUFFER,L),ue.bindFramebuffer(B.DRAW_FRAMEBUFFER,F);for(let mi=0;mi<we;mi++)Ta?B.framebufferTextureLayer(B.READ_FRAMEBUFFER,B.COLOR_ATTACHMENT0,gt.__webglTexture,X,ft+mi):B.framebufferTexture2D(B.READ_FRAMEBUFFER,B.COLOR_ATTACHMENT0,B.TEXTURE_2D,gt.__webglTexture,X),qa?B.framebufferTextureLayer(B.DRAW_FRAMEBUFFER,B.COLOR_ATTACHMENT0,mn.__webglTexture,ye,Yt+mi):B.framebufferTexture2D(B.DRAW_FRAMEBUFFER,B.COLOR_ATTACHMENT0,B.TEXTURE_2D,mn.__webglTexture,ye),X!==0?B.blitFramebuffer(Ve,Ye,Ve+Ae,Ye+xe,De,ct,De+Ae,ct+xe,B.COLOR_BUFFER_BIT,B.NEAREST):qa?B.copyTexSubImage3D(ke,ye,De,ct,Yt+mi,Ve,Ye,Ae,xe):B.copyTexSubImage2D(ke,ye,De,ct,Ve,Ye,Ae,xe);ue.bindFramebuffer(B.READ_FRAMEBUFFER,null),ue.bindFramebuffer(B.DRAW_FRAMEBUFFER,null)}else qa?C.isDataTexture||C.isData3DTexture?B.texSubImage3D(ke,ye,De,ct,Yt,Ae,xe,we,Ft,Rn,Bt.data):O.isCompressedArrayTexture?B.compressedTexSubImage3D(ke,ye,De,ct,Yt,Bt.width,Bt.height,we,Ft,Bt.data):B.texSubImage3D(ke,ye,De,ct,Yt,Ae,xe,we,Ft,Rn,Bt):C.isDataTexture?B.texSubImage2D(B.TEXTURE_2D,ye,De,ct,Ae,xe,Ft,Rn,Bt.data):C.isCompressedTexture?B.compressedTexSubImage2D(B.TEXTURE_2D,ye,De,ct,Bt.width,Bt.height,Ft,Bt.data):B.texSubImage2D(B.TEXTURE_2D,ye,De,ct,Ae,xe,Ft,Rn,Bt);ue.pixelStorei(B.UNPACK_ROW_LENGTH,Un),ue.pixelStorei(B.UNPACK_IMAGE_HEIGHT,wt),ue.pixelStorei(B.UNPACK_SKIP_PIXELS,Wa),ue.pixelStorei(B.UNPACK_SKIP_ROWS,Cn),ue.pixelStorei(B.UNPACK_SKIP_IMAGES,Wo),ye===0&&O.generateMipmaps===!0&&O.mipmapsAutoUpdate===!0&&B.generateMipmap(ke),ue.unbindTexture()},this.initRenderTarget=function(C){Ge.get(C).__webglFramebuffer===void 0&&We.setupRenderTarget(C)},this.initTexture=function(C){C.isCubeTexture?We.setTextureCube(C,0):C.isData3DTexture?We.setTexture3D(C,0):C.isDataArrayTexture||C.isCompressedArrayTexture?We.setTexture2DArray(C,0):We.setTexture2D(C,0),ue.unbindTexture()},this.resetState=function(){z=0,U=0,V=null,ue.reset(),be.reset()},typeof __THREE_DEVTOOLS__<"u"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("observe",{detail:this}))}get coordinateSystem(){return ai}get outputColorSpace(){return this._outputColorSpace}set outputColorSpace(e){this._outputColorSpace=e;let t=this.getContext();t.drawingBufferColorSpace=rt._getDrawingBufferColorSpace(e),t.unpackColorSpace=rt._getUnpackColorSpace()}};var Qp=["Automatic","Off","Low beam","High beam"],pr=["Auto lights","Lights off","Low beam","High beam"];function $p(i,e,t){return e>=0?+(e>0):i>=8?+(t>.08):Math.min(1,.255+t*1.4)}function em(i,e,t,n,a,r,s,o){let c=e===2?n:0,l=e===0?0:n>0?.48:1,d=n*(.35+.63*t),h=a>.013?7.45+2.68*t:0,p=n*(.52+.714*t),b=p+h;o("Headlamps",n*(3.86+2.4*t)+(i===9||i===10?c*3.93:0)),o("Full beam",c*(5.02+3.39*t)),o("Position",d*1.65),o("Daylight",l*3.47),o("Fog lamp",s&&!c?3.12*n:0),o("Rear guides",p*2.11),o("Brake",h),o("Dual",b),o("Reverse",r?3.72+1.64*t:0),o("Plate lamp",d*1.156),o("Tail and brake",i===10?b:i===8||i===11?p:i===13?p*2.42:0)}var Lh=[[4,1030,7740,.35,.06,1.2,1],[4,920,6960,.38,.03,.82,1],[4,950,8460,.32,.09,1.35,1],[8,900,7680,.57,.64,1.07,0],[8,1120,9060,.49,.5,1.3,0],[6,860,7680,.35,.21,1.18,0],[6,725,5100,.59,.17,.8,0],[8,1020,8220,.54,.57,1.16,0],[4,850,6650,.34,.055,.98,1],[6,875,6850,.4,.17,1.16,1],[6,760,6200,.52,.08,1.09,0],[8,815,6500,.56,.65,1.17,0],[8,790,7350,.47,.55,1.33,0],[8,760,7050,.49,.5,1.03,1],[6,680,5100,.6,.07,.71,1]],va=(i,e=1)=>Math.max(0,Math.min(e,i));function xy(i,e,t){let[n,,,a,r]=Lh[e],s=new Float32Array(59),o=new Float32Array(59),c=n===8?[1,-1,-1,1,-1,1,1,-1]:[1,-1,1,-1,1,-1];for(let l=1;l<s.length;l++){let d=l/n;for(let f=0;f<n;f++){let h=.016*Math.sin((f+1)*5.02+e*1.3),p=2*Math.PI*d*(f+h+c[f]*r*.124*t),b=1+.058*Math.cos(f*2.37+e*.35)+c[f]*r*.41*t,g=1/(1+(d*a)**2),u=b*g*(.55+.45*Math.sin(d*.68+.9)**2);s[l]+=u*Math.cos(p),o[l]-=u*Math.sin(p)}}return i.createPeriodicWave(s,o)}function vy(i){let e=i.createBuffer(1,i.sampleRate*2,i.sampleRate),t=e.getChannelData(0),n=157865;for(let a=0;a<t.length;a++)n=Math.imul(n,1664525)+1013904223>>>0,t[a]=n/2147483648-1;return e}function tm(i=new AudioContext({latencyHint:"interactive"})){let e=i.createGain(),t=i.createDynamicsCompressor();e.gain.value=0,t.threshold.value=-10,t.knee.value=8,t.ratio.value=6,t.attack.value=.004,t.release.value=.15,e.connect(t).connect(i.destination);let n=vy(i),a=new Map;function r(x,y,A=!1){let T=A?i.createBufferSource():i.createOscillator();A&&(T.buffer=n,T.loop=!0);let I=i.createGain(),k=i.createBiquadFilter(),E=i.createStereoPanner();return I.gain.value=0,k.type=x,k.Q.value=y,T.connect(k).connect(I).connect(E).connect(e),A?T.start(0,(s+=.173)%1.9):T.start(),{src:T,gain:I.gain,pan:E.pan,cut:k.frequency}}let s=0,o=Array.from({length:8},()=>({...r("lowpass",.72),id:-1,last:null})),c={...r("bandpass",1.09),id:-1},l=r("bandpass",.7,!0),d=r("lowpass",.6,!0),f=r("bandpass",3,!0),h=[r("bandpass",4,!0),r("bandpass",4.6,!0)],p=[r("bandpass",.71,!0),r("bandpass",.69,!0)],b=r("lowpass",.98,!0),g=r("bandpass",.79,!0),u=(x,y,A=.036)=>x.setTargetAtTime(y,i.currentTime,A);function m(x,y,A=1){if(x.id===y)return;x.id=y;let T=y*2+(A===1?0:1);a.has(T)||a.set(T,xy(i,y,A)),x.src.setPeriodicWave(a.get(T))}let v=0,M=0,_=i.currentTime;function S(){u(e.gain,0,.018);for(let x of o)x.last=null}function w(x,y,A,T,I,k,E,L){if(!x){S();return}let F=i.currentTime,z=F-_;_=F;let U=T[0],V=I[0],G=A[0],q=Lh[G],te=Math.abs(U[2]),ie=va(te/69,1.35),Le=va(te/24),K=L===4?-1:1;u(e.gain,y.volume*.009,.043);let ce=q[1];for(let re=0;re<8;re++){let ze=o[re],it=A[re],Fe=T[re],nt=I[re],Ce=Lh[it];if(!Ce||Fe[16]){u(ze.gain,0);continue}let He=Fe[0]-U[0];He-=Math.round(He/4259)*4259;let fe=Fe[1]-U[1],et=Math.hypot(He,fe,2.6);if(re&&(et>98||y.rivals===0)){u(ze.gain,0),ze.last=null;continue}m(ze,it);let Rt=ze.last!=null&&z>.001&&z<.12?(et-ze.last)/z:0,Ct=346/(346+Math.max(-74,Math.min(74,Rt)));ze.last=et;let Gt=it<8?Fe[17]*Ce[2]:k[re][0],Xt=Math.max(Ce[1],Gt)*(1+.004*Math.sin((6.2+re*.2)*F+.75*re)),B=nt[4]>.02?.46:1,Kt=nt[0]*B,vt=.52+.48*Kt,mt=re?va(1.19-et/120):1,ue=re?Math.min(.48,2.9/et)*y.rivals*.01:1,Dt=Xt/120;u(ze.src.frequency,Dt*Ct,.021),u(ze.cut,(180+Xt*.101+Kt*1150)*mt+(L===2?0:70)),u(ze.gain,.36*ue*B*vt*mt*(re?1:y.motor/100)),u(ze.pan,re?Math.max(-.95,Math.min(.95,fe/et*K)):0),re||(ce=Xt)}m(c,G,-1);let he=V[0],Ee=he*va((ce-q[1])/3e3),le=y.motor/100;u(c.src.frequency,ce/120,.023),u(c.cut,490+ce*.173),u(c.gain,le*(.021+.24*he)*q[5]*(L===2?1.12:1)),u(l.cut,230+630*ie),u(l.gain,.172*ie*ie),u(d.cut,171+427*ie),u(d.gain,.107*Le),u(f.cut,1700+3200*Ee),u(f.gain,le*q[6]*Ee*.058);let Te=E[0],ht=0;for(let re=0;re<2;re++){let ze=0,it=0,Fe=0;for(let He=re;He<4;He+=2){let fe=He*16,et=va(Te[fe+8]/2800),Rt=Math.hypot(Te[fe+4],.7*Te[fe+5]);ze+=va((Rt-.063)*5)*et,Fe+=Te[fe+12],it+=Math.min(1,(Te[fe+14]===3?.7:0)+.12*Math.abs(Te[fe+1]))*et,(Te[fe+14]===1||Te[fe+14]===2)&&(ht+=et*.25)}let nt=re?.69:-.69,Ce=y.tyres*.01;u(h[re].pan,nt),u(p[re].pan,nt),u(h[re].cut,1110+160*Fe-117*ze+50*Math.sin(32*F+re)),u(h[re].gain,Ce*ze*.151*va(te*.22),.045),u(p[re].cut,92+te*1.82),u(p[re].gain,Ce*it*.29*Le,.011)}u(g.gain,y.tyres*.00139*ht*Le),u(g.cut,810+te*13),v*=Math.exp(-va(z)*21),V[4]>M&&he>.6&&te>8&&(v=G===14?.034:.116),M=V[4],u(b.cut,330+ce*.055),u(b.gain,(v+va(V[3])*he*.072)*le,.012)}return{ctx:i,update:w,mute:S}}var Dn=N,{clamp:Mi,damp:nm,smoothstep:yy,lerp:_y,degToRad:My,radToDeg:wy}=_t,im=new Dn(0,1,0),Hl=new Dn,Ba=new Dn,xs=new Dn,ya=new Dn,Io=new Dn,ci=new Dn,wi=new Dn,Dh=new Dn,ko=new Dn,Gl=new Dn,Sy=[1.06,1.52,1.29,1.38,1.12,1.04,1.35,1.08,1.01,1.01,1.12,1.08,1.01,.99,1.16],Fh=[2.35,2.02,2.21,2.3,2.31,2.24,2.32,2.43,2.04,2.05,2.12,2.31,2.17,2.25,2.44],Po=["Chase","Close","Bonnet","Bumper","Front","Aerial","Driver"],_a=class{constructor(){this.y=0,this.v=0}update(e,t,n,a){if(a)return this.y=e,this.v=0,e;let r=Math.exp(-t*n),s=this.y-e,o=this.v+t*s;return this.y=e+(s+o*n)*r,this.v=(this.v-t*o*n)*r,this.y}};function am(i){let e=new Dn,t=new Dn,n=!0,a=-1,r=!1,s=1,o=0,c=new Dn,l=new Dn,d=new Dn,f=new _a,h=new _a,p=new _a,b=new _a,g=new _a,u=new _a,m=new _a;function v(M,_,S,w,x,y,A,T=!1,I=0,k=null){let E=Math.abs(_[2]),L=yy(E,13,76),F=_[3],z=_[5],U=x===1,V=x===6,G=x===2||x===3||V,q=x===4,te=Mi(y||0,0,.115);ya.copy(S.at(_[1],.01));let ie=n||x!==a||r!==T||ya.distanceToSquared(d)>484;n=!1,a=x,r=T,d.copy(ya);let Le=_[4],K=Math.cos(Le),ce=Math.sin(Le);Ba.copy(S.f).multiplyScalar(K).addScaledVector(S.r,ce).normalize(),xs.copy(S.r).multiplyScalar(K).addScaledVector(S.f,-ce).normalize();let he=f.update(Mi(_[7]/10,-1.36,1.1),9.7,te,ie),Ee=h.update(Mi(_[8]/10,-1.45,1.45),10,te,ie),le=p.update(Mi(z,-1,1),13,te,ie),Te=b.update(Mi(_[10],-.071,.071),11,te,ie),ht=g.update(Mi(_[11],-.05,.05),15,te,ie),re=A.motion/100,ze=A.damping/100,it=Mi(Math.atan2(F,Math.max(E,5)),-.5,.5);Hl.copy(Ba).addScaledVector(xs,it*.41).normalize(),ie||G||Hl.dot(c)<.3?c.copy(Hl):c.lerp(Hl,1-Math.exp(-te*_y(23,6,ze))).normalize(),ie?l.copy(S.u):l.lerp(S.u,1-Math.exp(-te*(G?19:10))).normalize(),o=ie?I:nm(o,I,11,te),G?wi.copy(Ba):wi.copy(c),T?wi.negate():!G&&Math.abs(o)>.001&&wi.applyAxisAngle(S.u,-o),Dh.copy(wi).negate(),ko.copy(im).lerp(l,A.bank/100).normalize();let Fe=A.fov+(A.dynamic?L*10.5:0);if(V&&!T){let He=k?.seat;if(He){let et=k.body.matrixWorld;ci.copy(He.point).applyMatrix4(et),t.set(0,0,-1).transformDirection(et),e.set(0,1,0).transformDirection(et)}else ci.copy(ya).addScaledVector(S.u,1.15),t.copy(Ba),e.copy(S.u);ci.addScaledVector(xs,-.016*Ee*re).addScaledVector(Ba,-.019*he*re).addScaledVector(e,(A.seatHeight||0)*.01),He?.interior&&ci.addScaledVector(Ba,(A.seatDepth||0)*.01),wi.copy(t).lerp(Ba,.45*(1-re)).normalize(),wi.applyAxisAngle(e,-Mi(o,-1,1)*(He?.interior?1.22:.61)),ko.lerp(e,.86).normalize();let fe=He?.interior?w===13?.071:w===12?.098:.121:.071;Io.copy(ci).addScaledVector(wi,18).addScaledVector(e,-18*fe-re*.17*he),Fe=A.fov+4+(A.dynamic?L*4.5:0)}else if(G&&!T){let He=x===2,fe=He?Sy[w]-.64*ht+.51*Te:.475,et=He?Math.min(Fh[w]-.45,w===3?1.64:1.12):Fh[w]+.38;ci.copy(ya).addScaledVector(Ba,et).addScaledVector(S.u,fe+.025*re),Io.copy(ci).addScaledVector(wi,19).addScaledVector(S.u,-.67+re*(Te*6.2-.14*he)),ko.lerp(S.u,He?.69:.44).addScaledVector(xs,-re*.23*_[9]).normalize(),Fe+=He?4:7}else if(x===5&&!T)ci.copy(ya).addScaledVector(Dh,13.65).addScaledVector(im,16.4),Io.copy(ya).addScaledVector(wi,8.1),Fe-=9;else{let He=q&&!T?-1:1,fe=U?.776:1,et=A.distance/100*fe,Rt=(6.73+(Fh[w]-2.25)*.66+L*.68+.31*he*re)*et,Ct=w===2?.6:w===1?.34:w===3?.13:0,Gt=(U?1.93:2.5)+Ct+.13*L+A.lift/100-.09*he*re;Gl.copy(Dh).multiplyScalar(He*Rt).addScaledVector(xs,-re*.22*Ee);let Xt=_[0]+Gl.dot(S.f)/Math.max(.62,1-_[1]*S.k),B=_[1]+Gl.dot(S.r),Kt=i.rail(Xt,B)-.42,vt=Math.abs(B-_[1]),mt=vt>.05&&Kt>1&&Math.abs(B)>Kt?Mi((Kt-Math.sign(B)*_[1])/vt,.44,1):1;s=ie?mt:Math.min(mt,nm(s,mt,4.5,te)),ci.copy(ya).addScaledVector(Gl,s).addScaledVector(ko,Gt+.66*(1-s));let ue=i.level(Xt,B),Dt=u.update(Mi(ue+1.14-ci.y,0,2.1),18,te,ie);ci.y+=Dt;let Ge=q||T?1.42:3.15+2.75*L;Io.copy(ya).addScaledVector(wi,He*Ge).addScaledVector(xs,T?0:re*(.15*Ee+.77*le)).addScaledVector(S.u,.945+Ct*.4+re*(.042*he-.32*ht+.58*Te)),Fe+=6*(1-s)}M.position.copy(ci),M.up.copy(ko),M.lookAt(Io);let nt=m.update(Fe,7,te,ie),Ce=wy(2*Math.atan(Math.tan(My(42)/2)/M.aspect));M.fov=Mi(Math.max(Ce,nt),36,104)}return{pose:v,reset(){n=!0}}}var Ut=i=>document.getElementById(i),om="apex-setup-4",Ay=()=>{try{return JSON.parse(localStorage.getItem(om))||{}}catch{return{}}},rm=(i,e,t)=>Math.max(e,Math.min(i,t)),mr=(i,e,t=0,n)=>({title:i,items:e,def:t,desc:n}),rn=(i,e,t,n,a=1,r="%",s)=>({title:i,def:e,min:t,max:n,step:a,unit:r,desc:s}),li=(i,e,t)=>({title:i,def:e,desc:t}),Nh={laps:rn("Race distance",1,1,72,1," laps","One to 72 laps. The grid starts behind the timing line."),strength:mr("Opponent pace",["Rookie","Club","Pro","Expert"],1,"Changing the pace affects your opponents only."),time:mr("Time of day",["Midday","Sunset","Night","Dawn"],0,"Press T to cycle. Sunset gives warm golden-hour light. The sky viewer opens with N from the grid."),lamps:mr("Headlights",Qp,0,"Press L to switch. Automatic uses low beam at sunset, night and dawn."),fog:li("Front fog lamps",!1,"With low beam on the 944, 930, 1977 Vantage and BMW."),hints:li("Brake hints",!0,"Shows a suggested entry speed. Steering stays manual."),imperial:li("Show mph",!1),map:li("Track map",!0),splits:li("Live splits",!0),telemetry:li("Wheel telemetry",!1,"Tyre load, temperature, pedals and intervention lights.")},cm={steering:rn("Steering sensitivity",100,50,160,5,"%","Set the amount of lock available at speed."),response:rn("Steering response",100,50,180,5,"%","Higher values turn the wheels faster."),speedFilter:rn("Speed sensitivity",100,0,150,5,"%","At zero you get full steering lock at all speeds."),touch:mr("Touch steering",["Slide","Arrows"],0,"On a touchscreen, drag horizontally or hold the arrows."),dead:rn("Stick dead zone",10,0,35),brakes:rn("Brake pressure",100,50,125,5),bias:rn("Brake bias",0,-10,10,1," pts","Positive values move braking effort to the front."),abs:li("ABS",!0,"Reduces pressure as a wheel approaches lock-up."),tc:li("Traction control",!0,"Limits wheelspin under power."),esp:li("Stability control",!0,"Individual brake intervention during a slide.")},lm={angle:mr("Starting camera",Po,0,"Driver looks out from the seat or the character\u2019s eyes. Use C to cycle."),seatHeight:rn("Driver eye height",0,-4,4,1," cm","Adjust the Driver view above or below its neutral height."),seatDepth:rn("Driver seat position",0,-3,7,1," cm","Move the road-car camera forward to see more of the windscreen."),fov:rn("Vertical field of view",55,40,82,1,"\xB0"),distance:rn("Follow distance",100,78,145,1,"%"),lift:rn("Camera height",0,-62,105,1," cm"),damping:rn("Follow smoothing",58,0,100,1,"%"),bank:rn("Follow track banking",54,0,100,1,"%","Zero keeps the horizon level on banked corners."),motion:rn("Body motion",47,0,100,1,"%","Movement under braking, load transfer and bumps."),dynamic:li("Widen view at speed",!0)},Uh={quality:mr("Graphics",["Adaptive","Fine","Fast"],0,"Adaptive changes the render scale and effects to protect frame rate."),render:rn("Maximum render scale",100,50,125,5),rate:mr("Target frame rate",["30","45","60"],2),fps:li("Frame counter",!1),audio:li("Engine and tyres",!1),volume:rn("Master volume",44,0,100),motor:rn("Your engine",96,0,100),tyres:rn("Tyres and suspension",90,0,100),rivals:rn("Other engines",61,0,100)},sm=[Nh,cm,lm,Uh],Ty=["Race","Driving","Camera","Display & audio"],dm=[.79,.92,1,1.025];function hm(i,e){let t=Ut("settings"),n=Ut("prefBody"),a=Ut("prefTabs"),r={...Nh,...cm,...lm,...Uh},s={},o=new Map,c=0,l=Ay();for(let[g,u]of Object.entries(r)){let m=l[g];s[g]=u.def,g!=="audio"&&(typeof u.def=="boolean"?typeof m=="boolean":Number.isInteger(m)&&(u.items?u.items[m]!==void 0:m>=u.min&&m<=u.max))&&(s[g]=m)}function d(){let g=s;i.controls(g.steering/100,g.response/100,g.speedFilter/100,g.brakes/100,g.bias/100,+g.abs+2*g.tc+4*g.esp)}function f(){let g=s.laps,u=g===1?"1 lap":g+" laps";Ut("lapText").textContent=u,Ut("laps").textContent=String(g).padStart(2,"0"),Ut("lapMinus").disabled=g<=1,Ut("lapPlus").disabled=g>=72,Ut("level").textContent=Nh.strength.items[s.strength],Ut("km").textContent=(4.259*g).toFixed(3)+" km",Ut("steerPad").hidden=s.touch!==0;for(let m of["ArrowLeft","ArrowRight"])document.querySelector('[data-k="'+m+'"]').hidden=s.touch===0;Ut("speedUnit").textContent=s.imperial?"mph":"km/h",Ut("map").hidden=!s.map,Ut("carTelemetry").hidden=!s.telemetry,Ut("fps").hidden=!s.fps,Ut("graphics").textContent=["Adaptive","Fine","Fast"][s.quality],Ut("graphics").title="Graphics \xB7 "+Uh.quality.items[s.quality]+" (G)";for(let[m,v]of o)v(s[m])}function h(g,u,m=!0){let v=r[g];if(v){v.items?u=rm(Math.round(u),0,v.items.length-1):v.min!=null?u=rm(Math.round(u),v.min,v.max):u=!!u,s[g]=u,d();try{localStorage.setItem(om,JSON.stringify(s)),Ut("settingsSaved").textContent="Saved on this device"}catch{Ut("settingsSaved").textContent="For this session"}m&&e.changed(g,u),f()}}function p(g){c=g,[...a.children].forEach((u,m)=>u.setAttribute("aria-pressed",String(g===m))),o.clear(),n.replaceChildren();for(let[u,m]of Object.entries(sm[g])){let v="opt-"+u,M=document.createElement("div"),_=e.racing()&&["laps","strength"].includes(u);M.className="setting"+(_?" locked":"");let S=document.createElement("label");if(S.htmlFor=v,S.append(m.title),M.append(S),m.desc||_){let x=document.createElement("small");x.textContent=_?"Change on the starting grid":m.desc,S.append(x)}let w;if(m.items)w=document.createElement("select"),m.items.forEach((x,y)=>w.add(new Option(x,y))),w.onchange=()=>h(u,+w.value),o.set(u,x=>w.value=x),M.append(w);else if(m.min!=null){w=document.createElement("input"),w.type="range",Object.assign(w,{min:m.min,max:m.max,step:m.step});let x=document.createElement("div");x.className="slider";let y=document.createElement("output");y.htmlFor.add(v),x.append(w,y),M.append(x),w.oninput=()=>h(u,+w.value),o.set(u,A=>{w.value=A,y.textContent=A===1&&u==="laps"?"1 lap":(m.min<0&&A>0?"+":"")+A+m.unit,w.style.setProperty("--fraction",(A-m.min)/(m.max-m.min)*100+"%")})}else w=document.createElement("input"),w.type="checkbox",w.setAttribute("role","switch"),w.onchange=()=>h(u,w.checked),M.append(w),o.set(u,x=>w.checked=x);w.id=v,w.disabled=_,n.append(M)}n.scrollTop=0,f()}Ty.forEach((g,u)=>{let m=document.createElement("button");m.textContent=g,m.onclick=()=>p(u),a.append(m)});function b(g=c){t.open||(e.before(),t.showModal()),p(g)}return Ut("prefs").onclick=Ut("pausePrefs").onclick=()=>b(),Ut("level").onclick=()=>b(0),Ut("lapPlus").onclick=()=>h("laps",s.laps+1),Ut("lapMinus").onclick=()=>h("laps",s.laps-1),Ut("laps").onclick=()=>b(0),Ut("closePrefs").onclick=()=>t.close(),Ut("resetPage").onclick=()=>{for(let[g,u]of Object.entries(sm[c]))Ut("opt-"+g).disabled||h(g,u.def)},t.onclose=()=>{e.after()},t.onclick=g=>{let u=t.getBoundingClientRect();g.target===t&&(g.clientX<u.left||g.clientY<u.top||g.clientX>u.right||g.clientY>u.bottom)&&t.close()},d(),f(),{prefs:s,set:h,show:b,update:f,get open(){return t.open}}}var un=i=>document.getElementById(i),Si=i=>{let e=Math.round(i*1e3);return Math.floor(e/6e4)+":"+String(Math.floor(e/1e3)%60).padStart(2,"0")+"."+String(e%1e3).padStart(3,"0")};function fm(i,e,t,n){let a=(m,v)=>Array.from({length:8},(M,_)=>new Float32Array(i.memory.buffer,i[m]()+4*v*_,v)),r=a("patch_data",64),s=a("score_data",8),o=a("timing",4),c=["FL","FR","RL","RR"].map(m=>{let v=document.createElement("div");return v.title=m,un("tyres").append(v),v}),l=0,d=0,f=-1,h=m=>String(m).padStart(2,"0");function p(m){un("cameraName").textContent=m,un("cameraName").style.opacity=1,l=performance.now()+1450}let b=(m,v,M)=>{un(m).classList.toggle("on",M),un(m).classList.toggle("off",!v)};function g(m,v,M,_,S,w){let x=e[0],y=t[0],A=r[0],T=s[0],I=o[0],k=m.imperial?2.236936:3.6,E=m.imperial?" mph":" km/h",L=T[0],F=Math.min(m.laps,L+1);un("lapNow").textContent="Lap "+h(F)+" / "+h(m.laps),un("speed").textContent=Math.round(Math.hypot(x[2],x[3])*k),un("gear").textContent=x[15]===-1?"R":x[15];let z=m.hints&&!_&&x[2]>i.advisory()+2;if(un("mode").style.color=z?"#ffa168":"white",un("mode").textContent=_?"Auto on":z?"Brake \xB7 "+Math.round(i.advisory()*k)+E:"Manual",un("drive").setAttribute("aria-pressed",String(_)),l&&performance.now()>l&&(un("cameraName").style.opacity=0,l=0),un("splits").hidden=!m.splits,m.splits){let q=M-T[1];L&&f!==L&&p("Lap "+L+"  \xB7  "+Si(T[2])),un("lastTime").textContent="Lap    "+Si(Math.max(0,q)),un("bestTime").textContent=T[3]?"Best   "+Si(T[3]):"",un("sectorTime").textContent=I[1]?"S2   "+Si(I[1]):I[0]?"S1   "+Si(I[0]):I[3]?"Trap   "+Math.round(I[3]*k/3.6)+E:""}if(f=L,!m.telemetry)return;un("gasBar").style.width=100*Math.min(1,_?y[0]:w)+"%",un("brakeBar").style.width=100*x[14]+"%";let U=!1,V=!1;for(let q=0;q<4;q++)U||=A[q*16+10]>.015,V||=A[q*16+11]>.01;b("absLamp",_||m.abs,U),b("tcLamp",_||m.tc,V);let G=i.stability_brake(0)>.002;b("scLamp",_||m.esp,G),!(performance.now()<d&&S!==0)&&(d=performance.now()+120,c.forEach((q,te)=>{let ie=Math.round(y[20+te]),Le=A[te*16+8]/1e3;q.style.setProperty("--c",ie<48?"#6bbfff":ie>108?"#ff7547":"#85e0a1"),q.textContent=q.title+"   "+ie+`\xB0
`+Le.toFixed(1)+" kN"}))}function u(m,v,M){let _=un("standings");_.replaceChildren(),_.hidden=!1;let S=m.map((w,x)=>({i:x,id:w,rank:i.rank_of(x)})).sort((w,x)=>w.rank-x.rank);for(let{id:w,i:x,rank:y}of S){let A=document.createElement("div");A.className="resultRow"+(x===0?" current":"");let T=[y,n[w][0],e[x][16]?Si(e[x][16]):"Lap "+Math.min(v,s[x][0]+1)];for(let I of T){let k=document.createElement("span");k.textContent=I,A.append(k)}_.append(A)}return M&&s[0][3]?"Best lap "+Si(s[0][3])+"  \xB7  "+v+(v===1?" lap":" laps"):""}return{patches:r,score:s,sectors:o,update:g,announce:p,board:u}}function um(i,e,t){let n;try{n=Array.from(navigator.getGamepads?.()||[]).find(c=>c?.connected&&c.mapping==="standard")}catch{}if(!n)return e.fill(!1),null;let a=n.buttons,r=n.axes[0]||0,s=i.dead/100,o=Math.sign(r)*Math.max(0,Math.abs(r)-s)/(1-s);for(let[c,l]of[[9,"pause"],[3,"camera"],[2,"recover"],[8,"auto"]])a[c]?.pressed&&!e[c]&&t(l),e[c]=!!a[c]?.pressed;return{steer:o,gas:a[7]?.value||0,stop:a[6]?.value||0,boost:+!!a[0]?.pressed,hand:!!a[1]?.pressed,reverse:!!a[4]?.pressed,back:!!a[5]?.pressed,look:Math.abs(n.axes[2])>.14?n.axes[2]*2.5:0}}var Ey=`
 uniform samplerCube circuitProbe;
 uniform vec4 probePoint;
 uniform mat3 enclosure;
 uniform vec3 limits;
 uniform vec3 mirrorGain;

 vec3 trackReflection(vec3 dir, vec3 sky, float rough){
   if(probePoint.w<.001||rough>.82)return sky;
   vec3 v=cameraPosition-vViewPosition*mat3(viewMatrix)-probePoint.xyz;
   vec3 a=v*enclosure;
   float reflectWeight=(1.-smoothstep(7.,58.,length(v)))*probePoint.w;
   if(reflectWeight<.001)return sky;
   vec3 d=dir*enclosure;
   // The floor is the actual banked road plane. A wider virtual box represents
   // the surrounding spectator side and pit structures. Clamp for distant rivals.
   vec3 q=clamp(a,vec3(-limits.x*.8,-.906,-12.),vec3(limits.y*.8,3.7,12.));
   vec3 signD=step(vec3(.0),d);
   vec3 extent=mix(vec3(-limits.x,-1.16,-limits.z),vec3(limits.y,15.,limits.z),signD);
   vec3 hit=(extent-q)/(d+mix(vec3(-.000001),vec3(.000001),signD));
   float dist=min(hit.x,min(hit.y,hit.z));
   vec3 coord=enclosure*(q+d*dist);
   float width=clamp(rough*.84+rough*rough*.46,.0,1.);
   float lod=clamp(6.879*width+.24,0.,7.);
   vec3 sceneColor=textureLod(circuitProbe,coord,lod).rgb*mirrorGain;
   float mixRatio=reflectWeight*(1.-smoothstep(.24,.82,rough))*.951;
   return mix(sky,min(sceneColor,vec3(8.)),mixRatio);
 }
`,Ry=Ey+Qe.envmap_physical_pars_fragment.replace("return envMapColor.rgb * envMapIntensity;","return trackReflection(reflectVec,envMapColor.rgb*envMapIntensity,roughness);");function pm(i,e,t){let n=()=>new ur(192,{type:i.extensions.has("EXT_color_buffer_float")?wn:Pn,generateMipmaps:!0,minFilter:si,magFilter:Vt}),a=[n(),n()],r=new Na(.085,1780,a[0]);r.coordinateSystem=i.coordinateSystem,r.updateCoordinateSystem();let s=new je,o=new Xe,c=new N,l=new N,d=new N,f=new N(1e4,1e4,1e4),h=new Xe,p=new N,b={circuitProbe:{value:a[0].texture},probePoint:{value:s},enclosure:{value:o},limits:{value:c},mirrorGain:{value:l}},g=new Ue,u=[];t.traverse(I=>{I.isMesh&&(I.name==="Mown verge"||I.name==="Dune grass"||I.name.startsWith("Kerbs "))&&u.push(I)});let m=new WeakSet;function v(I){I.traverse(k=>{let E=k.material;if(!E?.isMeshStandardMaterial||m.has(E)||(m.add(E),E.name==="Gaze"||E.name==="Moulded sidewall"||E.emissiveMap))return;let L=E.customProgramCacheKey(),F=E.onBeforeCompile.bind(E);E.customProgramCacheKey=()=>L+"Mirror",E.onBeforeCompile=(z,U)=>{F(z,U),Object.assign(z.uniforms,b),z.fragmentShader=z.fragmentShader.replace("#include <envmap_physical_pars_fragment>",Ry)}})}let M=[0,1,4,5,2,3],_=[],S=-1,w=-1,x=0,y=0,A=!1;function T(I,k,E,L,F,z,U){if(!L){s.w=0,S=-1,w=-1;return}x++;let V=F===w&&z===A,G=!V;if(G&&(S=-1,w=F,A=z),S<0){let K=f.distanceToSquared(k);if(V&&K<(z?.364:49)||!z&&V&&x<8)return;x=0,S=0,d.copy(k).addScaledVector(I.u,1.16),h.setFromMatrix4(g.makeBasis(I.r,I.u,I.f)),p.set(Math.max(7,12.86+E),Math.max(7,10.97-E),26),r.position.copy(d),r.updateMatrixWorld(!0),f.copy(k)}let q=i.getRenderTarget(),te=i.shadowMap.autoUpdate,ie=a[1-y];i.shadowMap.autoUpdate=!1,G&&(i.shadowMap.needsUpdate=!0);let Le=G||z?6:1;for(let K of u)K.visible&&(K.visible=!1,_.push(K));for(let K of U)K?.root.visible&&(K.root.visible=!1,_.push(K.root));try{for(let K=0;K<Le&&S<6;K++){let ce=M[S++];ie.texture.generateMipmaps=S===6,i.setRenderTarget(ie,ce),i.render(e,r.children[ce])}}finally{for(let K of _)K.visible=!0;_.length=0,i.setRenderTarget(q),i.shadowMap.autoUpdate=te}S>=6&&(y=1-y,b.circuitProbe.value=a[y].texture,o.copy(h),c.copy(p),s.set(d.x,d.y,d.z,1),l.setScalar([1.53,1.29,1.87,1.44][F]),S=-1)}return{update:T,install:v}}var mm=`
 #if defined(USE_SHADOWMAP) && (NUM_DIR_LIGHT_SHADOWS > 0)
   varying vec3 wideCoord;
 #endif
`,Cy=mm+`
#if defined(USE_SHADOWMAP) && (NUM_DIR_LIGHT_SHADOWS > 0)
 uniform sampler2D terrainDepth;
 uniform vec2 wideStep;
 float staticSun(vec4 nearCoord,float primary){
   vec2 q=abs(nearCoord.xy-.5);
   float frac=smoothstep(.412,.497,max(q.x,q.y));
   if(frac<=.001)return primary;
   vec3 p=wideCoord;
   float fade=1.-smoothstep(.396,.499,max(abs(p.x-.5),abs(p.y-.5)));
   if(fade<=.002)return primary;
   vec2 cell=p.xy/wideStep-.5;
   vec2 f=fract(cell);
   vec2 a=(floor(cell)+.5)*wideStep;
   float d=p.z-.000094;
   float aa=step(d,texture2D(terrainDepth,a).r);
   float ba=step(d,texture2D(terrainDepth,a+vec2(wideStep.x,0.)).r);
   float ab=step(d,texture2D(terrainDepth,a+vec2(0.,wideStep.y)).r);
   float bb=step(d,texture2D(terrainDepth,a+wideStep).r);
   float value=mix(mix(aa,ba,f.x),mix(ab,bb,f.x),f.y);
   return mix(primary,.086+.914*value,frac*fade);
 }
#endif
`;function bm(i,e,t){let n=Math.min(2048,i.capabilities.maxTextureSize),a=new dn(n,n,{minFilter:bt,magFilter:bt,format:us,depthTexture:new $n(n,n,jn)}),r=new oa,s=new _i(-174,174,174,-174,2,1260),o=new ss({side:yt,colorWrite:!1}),c=new Ue,l={terrainDepth:{value:a.depthTexture},wideMatrix:{value:c},wideStep:{value:new Be(1/n,1/n)}},d=new WeakSet,f=Qe.lights_fragment_begin.replace(/getShadow\( directionalShadowMap.+? \)/g,M=>"staticSun(vDirectionalShadowCoord[ i ], "+M+")");function h(M){M.traverse(_=>{let S=_.material;if(!S?.isMeshStandardMaterial||d.has(S))return;d.add(S);let w=S.onBeforeCompile.bind(S),x=S.customProgramCacheKey();S.customProgramCacheKey=()=>x+"wide",S.onBeforeCompile=(y,A)=>{w(y,A),Object.assign(y.uniforms,l),y.vertexShader=mm+`uniform mat4 wideMatrix;
`+y.vertexShader.replace("#include <shadowmap_vertex>",`
        #include <shadowmap_vertex>
        #if defined(USE_SHADOWMAP) && (NUM_DIR_LIGHT_SHADOWS > 0)
        wideCoord=(wideMatrix*vec4(worldPosition.xyz+shadowWorldNormal*.106,1.)).xyz*.5+.5;
        #endif`),y.fragmentShader=Cy+y.fragmentShader.replace("#include <lights_fragment_begin>",f)}})}e.updateMatrixWorld(!0),e.traverse(M=>{if(!M.isMesh||!M.castShadow&&!M.name.startsWith("Dunes ")||M.material?.transparent||M.geometry.isInstancedBufferGeometry)return;let _=new Tt(M.geometry,o);_.matrixAutoUpdate=!1,_.matrix.copy(M.matrixWorld),r.add(_)}),h(e);let p=-1,b=new N,g=new N,u=new N,m=new N;function v(M,_,S){if(!S||p===_&&b.distanceToSquared(M)<3400)return;p=_,b.copy(M),g.copy(t.ray),u.set(g.z,0,-g.x).normalize(),m.crossVectors(g,u).normalize();let w=Math.min(174,174*Math.abs(g.y)+32);s.top=w,s.bottom=-w,s.updateProjectionMatrix();for(let[A,T]of[[u,348/n],[m,w*2/n]]){let I=b.dot(A);b.addScaledVector(A,Math.round(I/T)*T-I)}s.position.copy(b).addScaledVector(g,632),s.lookAt(b),s.updateMatrixWorld(!0),c.multiplyMatrices(s.projectionMatrix,s.matrixWorldInverse);let x=i.getRenderTarget(),y=i.shadowMap.enabled;i.shadowMap.enabled=!1,i.setRenderTarget(a),i.render(r,s),i.setRenderTarget(x),i.shadowMap.enabled=y}return{install:h,update:v}}var gm=`
uniform sampler2D eyeDepth;
uniform vec2 pixel;
uniform mat4 undo;
float depthAt(vec2 uv){
 float depth=texture2D(eyeDepth,uv).x;
 return 1./max(0.0001,(2.*depth-1.)*undo[2].w+undo[3].w);
}
`,Iy=gm+`
varying vec2 tex;
vec3 readPoint(vec2 uv){
 return vec3((uv*2.-1.)*vec2(undo[0].x,undo[1].y)+undo[3].xy,-1.)*depthAt(uv);
}
vec3 along(vec2 uv,vec2 delta,vec3 pos){
 vec3 a=pos-readPoint(uv-delta);
 vec3 b=readPoint(uv+delta)-pos;
 return abs(a.z)<abs(b.z)?a:b;
}
void main(){
 vec2 uv=(floor(tex/pixel)+.5)*pixel;
 vec3 p=readPoint(uv);
 float depth=-p.z;
 float value=0.;
 if(depth<130.){
   vec3 dx=along(uv,vec2(pixel.x,0.),p);
   vec3 dy=along(uv,vec2(0.,pixel.y),p);
   vec3 n=normalize(cross(dx,dy));
   // A short spiral covers both panel seams and the larger cues where
   // people, buildings and cars contact the surface. No temporal noise.
   float rot=6.2831853*fract(52.982*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))));
   vec2 v=vec2(cos(rot),sin(rot));
   float scale=1./(2.*depth*pixel.y*undo[1].y);
   float extent=clamp(.105+depth*.16,.135,3.2);
   float radius=clamp(extent*scale,5.,54.);
   float bias=depth*.00024;
   for(int i=0;i<15;i++){
     float t=(float(i)+.5)/15.;
     vec2 q=uv+floor(v*(2.+t*t*radius)+.5)*pixel;
     vec3 d=readPoint(q)-p;
     float dd=dot(d,d);
     float line=max(0.,(dot(n,d)-bias)*inversesqrt(max(.00000001,dd))-.076);
     value+=line*max(0.,1.-dd/(extent*extent));
     v=mat2(-.73736887,.67549029,-.67549029,-.73736887)*v;
   }
   value*=.16*(1.-smoothstep(74.,130.,depth));
 }
 gl_FragColor=vec4(clamp(value,0.,.86),depth,0.,1.);
}
`,xm=gm+`
 uniform sampler2D occlusion;
 uniform vec2 stepHalf;
 float bounceLoss(vec2 p){
   float total=0.,den=.038;
   float d=depthAt(p);
   if(d>=130.)return 1.;
   vec2 origin=floor(p/stepHalf)+.5;
   for(int i=-1;i<=1;i++){
     for(int j=-1;j<=1;j++){
       vec2 q=(origin+vec2(float(i),float(j)))*stepHalf;
       vec2 m=texture2D(occlusion,q).rg;
       float distance=(d-m.y)/(.014*d+.009);
       vec2 u=(q-p)/stepHalf;
       float w=1./(1.+1.31*dot(u,u)+distance*distance);
       total+=m.x*w;
       den+=w;
     }
   }
   return max(.29,1.-total/den*.92);
 }
`;function vm(i,e){i.depthTexture=new $n(1,1,jn);let t=new dn(1,1,{type:wn,format:Gi,depthBuffer:!1,stencilBuffer:!1,minFilter:bt,magFilter:bt}),n={eyeDepth:{value:i.depthTexture},occlusion:{value:t.texture},pixel:{value:new Be},stepHalf:{value:new Be},undo:{value:new Ue}},a=e(Iy,n);return{uniforms:n,draw(r,s){let o=Math.ceil(i.width*.5),c=Math.ceil(i.height*.5);t.setSize(o,c),n.undo.value.copy(s.projectionMatrixInverse),n.pixel.value.set(1/i.width,1/i.height),n.stepHalf.value.set(1/o,1/c),r(a,t)}}}var ky=`
varying vec2 tex;
void main(){
 tex=uv;
 gl_Position=vec4(position.xy,0.,1.);
}`,Py=`
varying vec2 tex;
uniform sampler2D src;
uniform vec2 stepUV;
uniform float knee;
vec3 exposure(vec2 coord){
 vec3 c=texture2D(src,coord).rgb;
 if(knee>0.){
  float peak=max(max(c.x,c.y),c.z);
  float excess=clamp(peak-knee+.58,0.,1.16);
  c*=max(peak-knee,excess*excess*.431)/max(peak,.00001);
  c=min(c,vec3(12.));
 }
 return c;
}
void main(){
 vec2 d=stepUV*.636;
 vec3 c=exposure(tex)*4.;
 c+=exposure(tex+d)+exposure(tex-d)+exposure(tex+vec2(d.x,-d.y))+exposure(tex+vec2(-d.x,d.y));
 gl_FragColor=vec4(c*.125,1.);
}`,Ly=`
varying vec2 tex;
uniform sampler2D src;
uniform vec2 stepUV;
void main(){
 vec3 c=texture2D(src,tex).rgb*.227027;
 c+=(texture2D(src,tex+stepUV*1.384615).rgb+texture2D(src,tex-stepUV*1.384615).rgb)*.3162162;
 c+=(texture2D(src,tex+stepUV*3.230769).rgb+texture2D(src,tex-stepUV*3.230769).rgb)*.07027027;
 gl_FragColor=vec4(c,1.);
}`,Dy=xm+`
varying vec2 tex;
uniform sampler2D sceneBuffer,band0,band1,band2,band3,band4;
uniform float spread;
uniform float grade;
uniform vec2 stepUV;
void main(){
 vec3 c=texture2D(sceneBuffer,tex).rgb;
 float shade=bounceLoss(tex);
 c*=mix(vec3(shade),vec3(1.),smoothstep(vec3(1.12),vec3(4.22),c));
 vec3 bounce=texture2D(band0,tex).rgb*.34+texture2D(band1,tex).rgb*.294;
 bounce+=texture2D(band2,tex).rgb*.217+texture2D(band3,tex).rgb*.205+texture2D(band4,tex).rgb*.16;
 c+=bounce*spread;
 vec2 m=(tex-.5)*vec2(1.24,1.);
 float v=dot(m,m);
 c*=1.-smoothstep(.06,.87,v)*.254;
 gl_FragColor=vec4(c,1.);
 #include <tonemapping_fragment>
 // Preserve saturated tail light and nitrous colours at the top of the curve.
 vec3 sr=gl_FragColor.rgb;
 float lum=dot(sr,vec3(.21,.72,.07));
 gl_FragColor.rgb=max(vec3(0.),mix(vec3(lum),sr,1.07+.057*grade));
 #include <colorspace_fragment>
 float jitter=fract(52.982*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))));
 gl_FragColor.rgb+=(jitter-.5)/255.;
}`,Lo=Be,ym=()=>({value:null});function Do(i,e){return new Pt({vertexShader:ky,fragmentShader:i,uniforms:e,depthTest:!1,depthWrite:!1})}var _m=()=>({source:{value:null},live:{value:0}});function Mm(i,e){let t=i.extensions.has("EXT_color_buffer_float"),n=new oa,a=new Tt(new Gn(2,2)),r=new _i,s=(M=!1)=>new dn(1,1,{type:wn,depthBuffer:M,stencilBuffer:!1,minFilter:Vt,magFilter:Vt,samples:M&&i.capabilities.maxSamples>=4?4:0}),o=s(!0),c=Array.from({length:5},()=>[s(),s()]);a.frustumCulled=!1,n.add(a);let l=Do(Py,{src:ym(),stepUV:{value:new Lo},knee:{value:0}}),d=Do(Ly,{src:ym(),stepUV:{value:new Lo}}),f=s(),h=Do(`
  varying vec2 tex;
  uniform sampler2D src;
  uniform vec2 aspect;
  void main(){
    vec2 q=(tex-.5)*aspect+.5;
    vec3 c=texture2D(src,q).rgb;
    gl_FragColor=vec4(c/(vec3(.84)+c*.67),1.);
  }
 `,{src:{value:o.texture},aspect:{value:new Lo}});f.setSize(384,216);let p=vm(o,Do),b=Do(Dy,{...p.uniforms,sceneBuffer:{value:o.texture},grade:{value:0},spread:{value:.51},stepUV:{value:new Lo},...Object.fromEntries(c.map(([M],_)=>["band"+_,{value:M.texture}]))}),g=0,u=0;function m(M,_){a.material=M,i.setRenderTarget(_),i.render(n,r)}let v=new Lo;return(M,_,S,w,x=!1)=>{if((!x||!w||!t)&&(e.live.value=0),!t||!w){i.setRenderTarget(null),i.render(M,_);return}i.getDrawingBufferSize(v),(g!==v.x||u!==v.y)&&(g=v.x,u=v.y,o.setSize(g,u),b.uniforms.stepUV.value.set(1/g,1/u),c.forEach((A,T)=>A.forEach(I=>I.setSize(Math.max(1,g>>T+1),Math.max(1,u>>T+1))))),i.setRenderTarget(o),i.render(M,_),p.draw(m,_);let y=o;for(let[A,T]of c)l.uniforms.src.value=y.texture,l.uniforms.knee.value=y===o?1.41-.766*S:-1,l.uniforms.stepUV.value.set(1/y.width,1/y.height),m(l,A),d.uniforms.src.value=A.texture,d.uniforms.stepUV.value.set(1/A.width,0),m(d,T),d.uniforms.src.value=T.texture,d.uniforms.stepUV.value.set(0,1/A.height),m(d,A),y=A;if(b.uniforms.grade.value=S,b.uniforms.spread.value=.185+.34*S,x){let A=g/u*9/16;h.uniforms.aspect.value.set(Math.min(1,1/A),Math.min(1,A)),m(h,f),e.source.value=f.texture,e.live.value=1}m(b,null)}}var Fy=`
varying vec3 contactP;
uniform mat4 carSpace[8];
uniform vec4 circuits[8];
uniform vec4 accents[8];
uniform vec4 bulbs[8];
uniform vec4 axles[8],ends[8],ports[8];
uniform int carCount;
float pulse(vec2 a){return exp(-dot(a,a));}
vec4 footprint(){
 vec3 scatter=vec3(0.);
 float shade=1.;
 for(int j=0;j<8;++j){
    if(j>=carCount)break;
    vec3 local=(carSpace[j]*vec4(contactP,1.)).xyz;
    if(local.z<-(bulbs[j].w>1.5?64.:32.) || local.z>6. || abs(local.y)>3.1 || abs(local.x)>9.7)continue;
    vec4 lamp=circuits[j];
    vec2 port=vec2(abs(local.x),local.z);
    vec2 t=abs(port);
    vec4 edges=ends[j];
    if(t.y<5.4 && t.x<5.7){
      vec4 wheel=axles[j];
      float halfLength=.5*(wheel.y-wheel.w);
      float zBody=port.y-.5*(wheel.y+wheel.w);
      float width=(wheel.x+wheel.z)*.5;
      vec2 footprintUV=vec2(t.x,abs(zBody));
      vec2 chassis=max(footprintUV-vec2(width-.29,halfLength-.052),0.);
      float occlusion=.67*pulse(chassis*vec2(1.64,1.39))+.236*pulse(t*vec2(.72,.36));
      occlusion+=.69*pulse((port-wheel.xy)*vec2(4.87,3.57));
      occlusion+=.69*pulse((port-wheel.zw)*vec2(4.87,3.57));
      shade*=max(.065,1.-occlusion);
      if(lamp.x>.0){
        vec2 ledge=max(footprintUV-vec2(width-.175,halfLength+.179),0.);
        float rim=pulse(ledge*vec2(1.16,1.36));
        float tube=pulse(vec2((t.x-width-.13)*3.09,max(abs(zBody)-halfLength+.54,0.)*2.33));
        float bumper=pulse(vec2(max(t.x-.52,0.)*2.12,(local.z-edges.w-.095)*3.31));
        bumper+=pulse(vec2(max(t.x-.467,0.)*2.24,(local.z-edges.y+.141)*3.48));
        float overhang=clamp(.167+shade*1.24,.29,1.);
        scatter+=accents[j].rgb*(.331*rim+.59*tube+.485*bumper)*lamp.x*overhang;
      }
      if(lamp.z>.01)scatter+=vec3(.65,.013,.003)*lamp.z*pulse((port-vec2(edges.z,edges.w+.37))*vec2(1.96,1.62));
      if(ports[j].w>.5){
        vec2 q=port-vec2(edges.z,edges.w+.62);
        scatter+=bulbs[j].rgb*(.115*pulse(q*vec2(1.72,.97)));
      }
      if(lamp.w>.01){
        bool side=accents[j].w>0.;
        vec4 source=ports[j];
        vec2 box=vec2(source.z>.5?local.x:t.x,local.z);
        vec2 spot=(box-source.xy)*(side?vec2(1.63,1.81):vec2(2.04,1.42));
        vec3 plasma=mix(accents[j].rgb,vec3(1.,.27,.018),float(side));
        scatter+=plasma*pulse(spot)*lamp.w*(.5+.23*source.z+.11*float(side));
      }
    }
    float z=edges.y-local.z;
    if(lamp.y>.001 && z>0.){
       // A soft asymmetric dipped pattern for right-hand traffic. Both
       // patches are evaluated in chassis space on the banked road surface.
       float wide=step(1.5,bulbs[j].w);
       float right=smoothstep(-1.5,1.5,local.x);
       float reach=mix(18.+10.*right,57.,wide);
       float spread=.279+mix(.181,.106,wide)*z;
       float x=(t.x-edges.x-z*.038)/spread;
       float cone=exp(-x*x*.938)*smoothstep(.25,2.9,z)*exp(-z*mix(.098,.056,wide));
       float fade=1.-smoothstep(.61*reach,reach,z);
       float close=pulse(vec2(t.x*.74,(z-1.9)*.72))*.11;
       if(bulbs[j].w<.5)close+=.176*pulse(vec2((t.x-.96)*.55,(z-3.32)*.49));
       scatter+=bulbs[j].rgb*lamp.y*(cone*(.37+.123*wide)*fade+close);
    }
 }
 return vec4(scatter,shade);
}
`;function wm(i){let e=Array.from({length:8},()=>new Ue),t=()=>Array.from({length:8},()=>new je),n=t(),a=t(),r=t(),s=t(),o=t(),c=t(),l={value:0},d=new Set;return i.traverse(f=>{let h=f.material;if(!h?.isMeshStandardMaterial||!h.userData.road||d.has(h))return;d.add(h);let p=h.onBeforeCompile.bind(h),b=h.customProgramCacheKey();h.customProgramCacheKey=()=>b+"-contact",h.onBeforeCompile=(g,u)=>{p(g,u),Object.assign(g.uniforms,{carSpace:{value:e},circuits:{value:n},accents:{value:a},bulbs:{value:r},axles:{value:s},ends:{value:o},ports:{value:c},carCount:l}),g.vertexShader=`varying vec3 contactP;
`+g.vertexShader.replace("#include <project_vertex>",`#include <project_vertex>
contactP=(modelMatrix*vec4(transformed,1.)).xyz;`),g.fragmentShader=Fy+g.fragmentShader.replace("#include <opaque_fragment>",`
        vec4 localLight=footprint();
        outgoingLight=outgoingLight*localLight.a+localLight.rgb*clamp(diffuseColor.rgb*4.53+.26,vec3(.295),vec3(1.25));
        #include <opaque_fragment>`)}}),(f,h)=>{l.value=f.length,f.forEach((p,b)=>{let{trim:g,amp:u,lampColor:m,rig:v}=p.driver,[M,_]=p.wheels,S=M.wh.position,w=_.wh.position;s[b].set(Math.abs(w.x),w.z,Math.abs(S.x),S.z);let x=v.lamps[0],y=v.stops[0],A=v.jets[0],T=x?Math.abs(x[0]):.62,I=x?x[2]:S.z-.792,k=y?Math.abs(y[0]):.66,E=y?y[2]:w.z+.781;if(o[b].set(T,I,k,E),A){let L=v.jets.length===1,F=p.id===3?.316:0,z=p.id===3?-.171:.52;c[b].set(L?A[0]:Math.abs(A[0])+F,A[2]+z,+L,0)}c[b].w=+p.driver.reverse,e[b].copy(p.root.matrixWorld).invert(),n[b].copy(u),n[b].x*=.25+.79*h,n[b].y*=.25+.88*h,n[b].z*=.41+.51*h,a[b].set(g.r,g.g,g.b,p.id===3?1:0),r[b].set(m.r,m.g,m.b,p.driver.full?2:p.driver.fog?0:1)})}}var Vl={items:[{t:-55.74,sign:1,id:1,type:"LED",xyz:[393.5381,5.0332,850.9003],r:[.91976,.392481],look:[.851275,.52472],h:0},{t:243.8,sign:-1,id:2,type:"LED",xyz:[490.8464,7.2435,566.8608],r:[.936767,.349954],look:[.994112,.108353],h:0},{t:471,sign:-1,id:3,type:"LED",xyz:[562.6424,4.7507,674.0822],r:[-.894124,-.447819],look:[-.984842,-.173456],h:0},{t:615.8,sign:-1,id:4,type:"LED",xyz:[534.9678,5.0073,810.0717],r:[-1,229e-6],look:[-.977895,.209099],h:0},{t:693.3,sign:-1,id:5,type:"LED",xyz:[483.4958,6.6462,883.2386],r:[-.262433,-.96495],look:[-.814746,-.579818],h:0},{t:937.3,sign:1,id:6,type:"LED",xyz:[543.9577,9.893,929.0475],r:[.289743,.957104],look:[.075003,.997183],h:0},{t:1144,sign:-1,id:7,type:"LED",xyz:[746.7035,3.9506,918.2398],r:[-.185083,.982723],look:[7e-6,1],h:0},{t:1468,sign:-1,id:8,type:"LED",xyz:[1052.4714,11.1645,849.6719],r:[-.053684,.998558],look:[.169781,.985482],h:0},{t:1678,sign:-1,id:9,type:"LED",xyz:[1251.7314,11.1634,952.548],r:[-.999329,.036639],look:[-.606257,.795269],h:0},{t:1867,sign:-1,id:10,type:"LED",xyz:[1138.5675,6.2466,1125.6962],r:[-.884309,-.466903],look:[-.928553,-.371199],h:0},{t:2128,sign:-1,id:11,type:"LED",xyz:[918.2124,4.0918,1209.0449],r:[.536634,-.843815],look:[-.008049,-.999968],h:0},{t:2379.6,sign:1,id:12,type:"LED",xyz:[1038.7623,4.1356,1077.9179],r:[.324476,.945894],look:[.036525,.999333],h:0},{t:2627.7,sign:1,id:13,type:"LED",xyz:[939.1745,4.9965,946.5725],r:[.152978,-.98823],look:[.291617,-.956535],h:0},{t:2984,sign:-1,id:14,type:"LED",xyz:[600.1562,4.3434,1048.4908],r:[-.43937,-.898306],look:[-.630145,-.776478],h:0},{t:3214,sign:1,id:15,type:"LED",xyz:[453.5582,2.9381,1104.1272],r:[-.98796,.154712],look:[-.997017,-.077183],h:0},{t:3382,sign:-1,id:16,type:"LED",xyz:[501.9383,3.3925,1266.5288],r:[-.986523,.16362],look:[-.925086,.379758],h:0},{t:3623.5,sign:-1,id:17,type:"LED",xyz:[323.2048,8.2038,1363.2992],r:[.433894,-.900964],look:[-.01335,-.999911],h:0},{t:3826,sign:-1,id:18,type:"LED",xyz:[233.8626,9.3621,1191.1767],r:[.962917,.269796],look:[.998788,-.049217],h:0},{t:-66,sign:1,id:"0",type:"post",xyz:[391.0238,4.9901,860.9774],r:[.920724,.390213],look:[.833439,.552611],h:0},{t:262.5,sign:-1,id:"1",type:"post",xyz:[496.226,7.7356,547.5296],r:[.936433,.350847],look:[.997762,.066866],h:0},{t:378.6,sign:-1,id:"1.4",type:"post",xyz:[610.9517,9.0557,589.2619],r:[-.961945,-.273241],look:[-.75791,.652359],h:0},{t:492.1,sign:1,id:"1.6",type:"post",xyz:[533.0584,4.644,685.1058],r:[-.93656,-.350508],look:[-.821628,-.570025],h:0},{t:627.2,sign:-1,id:"2",type:"post",xyz:[536.1273,5.7754,823.2655],r:[-.99827,-.058798],look:[-.971967,.235115],h:0},{t:720,sign:-1,id:"3",type:"post",xyz:[457.1214,5.6727,889.7833],r:[-.17377,-.984786],look:[-.671947,-.740599],h:0},{t:861.8,sign:1,id:"3.4",type:"post",xyz:[472.43,7.5508,952.6947],r:[.237526,.971381],look:[-.269183,.963089],h:0},{t:985.8,sign:-1,id:"4",type:"post",xyz:[587.2375,11.8016,895.3573],r:[.09931,.995057],look:[.453771,.891118],h:0},{t:1282.3,sign:1,id:"6",type:"post",xyz:[894.5359,5.0567,934.3776],r:[.024043,.999711],look:[-.163636,.986521],h:0},{t:1494.4,sign:-1,id:"7",type:"post",xyz:[1078.8553,11.1833,849.4308],r:[-.062516,.998044],look:[.198135,.980175],h:0},{t:1655,sign:-1,id:"7.4",type:"post",xyz:[1245.9481,12.0476,921.1408],r:[-.847067,.531487],look:[-.397072,.917787],h:0},{t:1842.8,sign:-1,id:"8",type:"post",xyz:[1155.0488,8.0549,1109.6562],r:[-.635036,-.772483],look:[-.952776,-.303675],h:0},{t:1958.8,sign:-1,id:"8.2",type:"post",xyz:[1100.3716,5.1936,1209.765],r:[-.936073,-.351806],look:[-.978627,-.205645],h:0},{t:2166.7,sign:-1,id:"9",type:"post",xyz:[882.7871,4.2877,1184.1355],r:[.703812,-.710387],look:[.148971,-.988842],h:0},{t:2382.4,sign:-1,id:"9.5",type:"post",xyz:[1030.7007,3.3468,1048.7739],r:[.390057,.920791],look:[.610726,.791842],h:0},{t:2427.9,sign:1,id:"10",type:"post",xyz:[1096.0016,7.0073,1056.8736],r:[.410738,.911753],look:[.158347,.987384],h:0},{t:2465.5,sign:1,id:"10.2",type:"post",xyz:[1115.0045,5.3143,998.4953],r:[.887515,-.460778],look:[.736544,.67639],h:0},{t:2589.3,sign:1,id:"10.4",type:"post",xyz:[978.5958,5.1932,943.5605],r:[-.062814,-.998025],look:[.427078,-.904215],h:0},{t:2983.8,sign:1,id:"10.7",type:"post",xyz:[589.3146,4.7232,1025.5047],r:[-.469973,-.882681],look:[-.163375,-.986564],h:0},{t:3030.3,sign:-1,id:"11",type:"post",xyz:[559.4312,4.1464,1070.7638],r:[-.424166,-.905585],look:[-.694274,-.719711],h:0},{t:3138.7,sign:1,id:"12",type:"post",xyz:[456.4292,3.7743,1020.8829],r:[-.736559,-.676374],look:[.074759,-.997202],h:0},{t:3423.3,sign:-1,id:"13",type:"post",xyz:[509.9927,4.7816,1309.0953],r:[-.959904,.280329],look:[-.91926,.39365],h:0},{t:3590.1,sign:-1,id:"14",type:"post",xyz:[356.2127,8.1417,1382.3053],r:[.490849,-.871245],look:[-.369226,-.92934],h:0},{t:3755,sign:-1,id:"14.3",type:"post",xyz:[231.9113,9.9541,1265.5668],r:[.965265,-.261272],look:[.828213,-.560414],h:0},{t:3858.1,sign:-1,id:"14.5",type:"post",xyz:[244.1314,9.0501,1159.7156],r:[.920083,.391723],look:[.99094,.134308],h:0},{t:58,sign:-1,id:200,type:"board",xyz:[420.3406,5.2026,738.6889],r:[.917944,.39671],look:[.987783,.155834],h:0},{t:108,sign:-1,id:150,type:"board",xyz:[440.1327,5.1826,692.7738],r:[.919841,.392291],look:[.9871,.160107],h:0},{t:158,sign:-1,id:100,type:"board",xyz:[459.5878,5.3583,646.7185],r:[.926158,.377135],look:[.987552,.157296],h:0},{t:208,sign:-1,id:50,type:"board",xyz:[478.0291,6.3399,600.2312],r:[.931711,.3632],look:[.991083,.133248],h:0},{t:506,sign:-1,id:100,type:"board",xyz:[549.3112,4.2127,705.982],r:[-.932082,-.362246],look:[-.991527,-.129899],h:0},{t:556,sign:-1,id:50,type:"board",xyz:[537.3821,3.9848,751.8208],r:[-.99023,-.139441],look:[-.999995,-.003272],h:0},{t:674,sign:1,id:50,type:"board",xyz:[487.7345,5.6096,842.6085],r:[-.300835,-.953676],look:[-.531083,-.84732],h:0},{t:1387,sign:-1,id:150,type:"board",xyz:[969.3106,10.0572,849.5097],r:[.141625,.98992],look:[.488121,.872776],h:0},{t:1437,sign:-1,id:100,type:"board",xyz:[1021.2673,10.9005,848.1111],r:[-.04388,.999037],look:[.229347,.973345],h:0},{t:1487,sign:-1,id:50,type:"board",xyz:[1071.3894,11.2129,850.6133],r:[-.048916,.998803],look:[.166488,.986043],h:0},{t:1828,sign:-1,id:100,type:"board",xyz:[1164.5086,7.7681,1097.9105],r:[-.757084,-.653317],look:[-.958057,-.286579],h:0},{t:1878,sign:-1,id:50,type:"board",xyz:[1134.0938,6.0473,1135.3741],r:[-.91896,-.394351],look:[-.943402,-.331651],h:0},{t:2066,sign:-1,id:100,type:"board",xyz:[980.5762,4.6388,1239.5931],r:[.477877,-.878427],look:[-.337557,-.941305],h:0},{t:2116,sign:-1,id:50,type:"board",xyz:[929.6687,4.1543,1216.0019],r:[.488042,-.87282],look:[-.06802,-.997684],h:0},{t:2316,sign:1,id:100,type:"board",xyz:[974.788,3.687,1094.3258],r:[.137719,.990471],look:[-.065873,.997828],h:0},{t:2366,sign:1,id:50,type:"board",xyz:[1025.4329,4.077,1082.5302],r:[.312767,.94983],look:[-.010676,.999943],h:0},{t:2825,sign:-1,id:200,type:"board",xyz:[746.7065,6.3588,994.1122],r:[-.247094,-.968992],look:[-.450367,-.892844],h:0},{t:2875,sign:-1,id:150,type:"board",xyz:[699.4783,6.628,1007.8869],r:[-.313342,-.94964],look:[-.507869,-.861435],h:0},{t:2925,sign:-1,id:100,type:"board",xyz:[653.1364,5.7404,1024.7831],r:[-.382999,-.923749],look:[-.562886,-.826535],h:0},{t:2975,sign:-1,id:50,type:"board",xyz:[608.0306,4.5517,1044.6899],r:[-.436123,-.899887],look:[-.619266,-.785181],h:0},{t:3267,sign:-1,id:150,type:"board",xyz:[483.1066,2.6722,1153.0413],r:[-.960043,.279853],look:[-.931021,.364966],h:0},{t:3317,sign:-1,id:100,type:"board",xyz:[491.8096,2.8383,1202.3146],r:[-.987367,.158448],look:[-.924762,.380545],h:0},{t:3367,sign:-1,id:50,type:"board",xyz:[499.6181,3.2589,1251.7062],r:[-.987321,.158738],look:[-.924988,.379996],h:0},{t:2570,sign:1,id:"DRS",type:"board",xyz:[998.719,5.2895,941.9255],r:[-.178897,-.983868],look:[.500734,-.865601],h:0},{t:3560.8,sign:-1,id:"DRS",type:"board",xyz:[387.94,7.6268,1386.8346],r:[.201649,-.979458],look:[-.45847,-.88871],h:0},{t:87,sign:1,id:0,type:"screen",xyz:[479.6014,4.8562,732.518],r:[.918824,.394668],look:[.454522,.890736],h:9.5},{t:278,sign:-1,id:1,type:"screen",xyz:[501.7763,8.8781,522.849],r:[.911978,.410238],look:[.998877,.047374],h:9},{t:490,sign:1,id:2,type:"screen",xyz:[533.6592,4.6314,683.0836],r:[-.938454,-.345405],look:[-.817562,-.57584],h:8},{t:771,sign:1,id:3,type:"screen",xyz:[399.1643,7.1437,896.5564],r:[-.939587,-.342309],look:[-.42997,-.902843],h:7},{t:1222,sign:1,id:4,type:"screen",xyz:[824.9289,5.2535,939.8152],r:[.254788,.966997],look:[-.128644,.991691],h:8},{t:1828,sign:1,id:5,type:"screen",xyz:[1140.4233,7.1271,1080.7649],r:[-.809582,-.587007],look:[-.631217,-.775606],h:9},{t:2789,sign:-1,id:6,type:"screen",xyz:[781.5879,5.6623,987.823],r:[-.205394,-.978679],look:[-.437911,-.899018],h:8},{t:3067,sign:-1,id:7,type:"screen",xyz:[509.0264,4.2535,1097.888],r:[-.441478,-.897272],look:[-.645101,-.764097],h:8},{t:3189,sign:1,id:8,type:"screen",xyz:[448.4487,3.1402,1079.2301],r:[-.999916,.012992],look:[-.945834,-.324651],h:9},{t:3485,sign:-1,id:9,type:"screen",xyz:[477.0069,10.4717,1391.1889],r:[-.341818,-.939766],look:[-.971191,-.238304],h:10},{t:3977,sign:1,id:10,type:"screen",xyz:[309.3878,4.5751,1058.2706],r:[.921235,.389007],look:[.808546,.588433],h:8},{t:-119,sign:1,id:0,type:"crane",xyz:[398.1337,7.0503,919.2257],r:[.945517,.325573],look:[.494434,.869215],h:30},{t:271,sign:-1,id:1,type:"crane",xyz:[496.2097,7.6636,533.2422],r:[.925023,.37991],look:[.999997,.002251],h:38},{t:633,sign:-1,id:2,type:"crane",xyz:[537.7726,6.216,831.8525],r:[-.996438,-.084332],look:[-.967045,.254605],h:21},{t:901,sign:1,id:3,type:"crane",xyz:[511.4185,8.49,945.0506],r:[.30118,.953567],look:[-.031711,.999497],h:29},{t:1481,sign:-1,id:4,type:"crane",xyz:[1065.7113,11.2293,844.5908],r:[-.050033,.998748],look:[.273282,.961934],h:24},{t:1763,sign:-1,id:5,type:"crane",xyz:[1216.0045,12.8788,1054.9614],r:[-.773762,-.633477],look:[-.996591,.082497],h:29},{t:2106,sign:1,id:6,type:"crane",xyz:[959.6957,3.4927,1180.636],r:[.451465,-.892289],look:[.685569,-.728008],h:30},{t:2543,sign:1,id:7,type:"crane",xyz:[1026.6229,5.9275,933.526],r:[-.013658,-.999907],look:[.749711,-.661765],h:28},{t:2796,sign:1,id:8,type:"crane",xyz:[768.5249,6.284,959.9148],r:[-.209746,-.977756],look:[.141379,-.989956],h:31},{t:3014,sign:-1,id:9,type:"crane",xyz:[576.5559,5.2188,1066.7838],r:[-.457946,-.88898],look:[-.74256,-.66978],h:42},{t:3111,sign:-1,id:10,type:"crane",xyz:[473.2141,2.5459,1085.0999],r:[.920738,-.390182],look:[-.03273,-.999464],h:38},{t:3407,sign:-1,id:11,type:"crane",xyz:[510.8014,4.0883,1290.5907],r:[-.990382,.138362],look:[-.885073,.465452],h:41},{t:3747,sign:1,id:12,type:"crane",xyz:[258.0951,4.9773,1265.8529],r:[.948191,-.3177],look:[.990481,-.137649],h:33},{t:-108,sign:1,id:0,type:"tower",xyz:[384.5237,4.732,903.8787],r:[.91961,.392832],look:[.702227,.711953],h:13.91},{t:-55.35,sign:1,id:1,type:"tower",xyz:[405.1676,4.8776,855.4397],r:[.919733,.392545],look:[.70205,.712128],h:13.91},{t:-2.700000000000003,sign:1,id:2,type:"tower",xyz:[425.7915,4.811,806.9868],r:[.920028,.391852],look:[.702201,.711979],h:13.91},{t:49.94999999999999,sign:1,id:3,type:"tower",xyz:[446.447,4.8227,758.5705],r:[.919666,.392702],look:[.70169,.712482],h:13.91},{t:102.6,sign:1,id:4,type:"tower",xyz:[467.0668,4.8267,710.1089],r:[.920158,.391548],look:[.701967,.71221],h:13.91},{t:155.25,sign:1,id:5,type:"tower",xyz:[487.7476,4.8209,661.7343],r:[.918916,.394454],look:[.700804,.713354],h:13.91},{t:207.89999999999998,sign:-1,id:6,type:"tower",xyz:[476.4185,6.3054,599.7101],r:[.931609,.363463],look:[.994905,.10082],h:13.91},{t:260.55,sign:1,id:7,type:"tower",xyz:[526.1819,4.6115,564.4722],r:[.872896,.487906],look:[.732045,.681256],h:13.91},{t:313.2,sign:-1,id:8,type:"tower",xyz:[563.2312,11.8252,492.8861],r:[-.542038,.840354],look:[-.182858,.983139],h:13.91},{t:365.84999999999997,sign:1,id:9,type:"tower",xyz:[573.0747,4.7012,573.9015],r:[-.978515,.206177],look:[-.938136,.346266],h:13.91},{t:418.5,sign:-1,id:10,type:"tower",xyz:[592.2635,7.164,630.4484],r:[-.851292,-.524693],look:[-.996668,.081567],h:13.91},{t:471.15,sign:1,id:11,type:"tower",xyz:[540.0311,4.3881,665.2928],r:[-.948167,-.317771],look:[-.784413,-.620238],h:13.91},{t:523.8,sign:-1,id:12,type:"tower",xyz:[545.6369,3.8629,722.685],r:[-.963248,-.268613],look:[-.997572,-.069642],h:13.91},{t:576.4499999999999,sign:1,id:13,type:"tower",xyz:[513.6248,5.2409,770.2306],r:[-.998864,-.047662],look:[-.93524,-.354015],h:13.91},{t:629.1,sign:-1,id:14,type:"tower",xyz:[536.0698,6.1492,825.8998],r:[-.998598,-.052939],look:[-.97273,.231941],h:13.91},{t:681.75,sign:1,id:15,type:"tower",xyz:[480.683,5.5187,843.0176],r:[-.301715,-.953398],look:[-.350652,-.936506],h:13.91},{t:734.4,sign:-1,id:16,type:"tower",xyz:[443.2759,4.769,893.1628],r:[-.312403,-.94995],look:[-.641894,-.766793],h:13.91},{t:787.05,sign:1,id:17,type:"tower",xyz:[396.5207,7.3866,918.1579],r:[-.999757,.022063],look:[-.732557,-.680706],h:13.91},{t:839.6999999999999,sign:-1,id:18,type:"tower",xyz:[446.3507,3.9595,930.7887],r:[.034737,.999396],look:[-.268419,.963302],h:13.91},{t:892.35,sign:1,id:19,type:"tower",xyz:[501.906,8.7747,943.7214],r:[.280548,.95984],look:[.031679,.999498],h:13.91},{t:945,sign:-1,id:20,type:"tower",xyz:[545.0887,11.0832,903.2884],r:[.248406,.968656],look:[.536851,.843677],h:13.91},{t:997.6499999999999,sign:1,id:21,type:"tower",xyz:[601.1888,9.3545,921.2379],r:[.052715,.99861],look:[-.116554,.993184],h:13.91},{t:1050.3,sign:-1,id:22,type:"tower",xyz:[654.5491,9.7731,896.8046],r:[-.139776,.990183],look:[.216848,.976205],h:13.91},{t:1102.95,sign:1,id:23,type:"tower",xyz:[701.7034,5.8689,932.0566],r:[-.201805,.979426],look:[-.442601,.896719],h:13.91},{t:1155.6,sign:-1,id:24,type:"tower",xyz:[757.8532,3.4076,918.3786],r:[-.14763,.989043],look:[.052311,.998631],h:13.91},{t:1208.25,sign:1,id:25,type:"tower",xyz:[810.3409,5.1519,942.0135],r:[.176643,.984275],look:[-.198147,.980172],h:13.91},{t:1260.8999999999999,sign:-1,id:26,type:"tower",xyz:[851.3762,3.4046,902.0187],r:[.609234,.792991],look:[.58852,.808483],h:13.91},{t:1313.55,sign:1,id:27,type:"tower",xyz:[921.0769,5.1029,915.6118],r:[.693062,.720878],look:[-.072314,.997382],h:13.91},{t:1366.2,sign:-1,id:28,type:"tower",xyz:[947.0367,9.2241,852.5735],r:[.285438,.958397],look:[.617222,.786789],h:13.91},{t:1418.85,sign:1,id:29,type:"tower",xyz:[1002.428,9.8912,869.1823],r:[.002694,.999996],look:[-.129365,.991597],h:13.91},{t:1471.5,sign:-1,id:30,type:"tower",xyz:[1056.0612,11.1371,848.1412],r:[-.052596,.998616],look:[.200718,.979649],h:13.91},{t:1524.1499999999999,sign:1,id:31,type:"tower",xyz:[1106.6622,10.1119,876.6453],r:[-.08445,.996428],look:[-.307994,.951388],h:13.91},{t:1576.8,sign:-1,id:32,type:"tower",xyz:[1170.149,11.8963,851.49],r:[-.125516,.992092],look:[.232017,.972712],h:13.91},{t:1629.45,sign:1,id:33,type:"tower",xyz:[1188.5103,5.0885,917.3024],r:[-.823055,.567961],look:[-.8295,.558507],h:13.91},{t:1682.1,sign:-1,id:34,type:"tower",xyz:[1253.5845,11.3882,958.0879],r:[-.999841,.017824],look:[-.627501,.778616],h:13.91},{t:1734.75,sign:1,id:35,type:"tower",xyz:[1194.1028,4.4343,1006.6678],r:[-.899237,-.437461],look:[-.899666,-.436579],h:13.91},{t:1787.3999999999999,sign:-1,id:36,type:"tower",xyz:[1196.4389,9.8944,1071.3655],r:[-.675603,-.737265],look:[-.995664,-.093025],h:13.91},{t:1840.05,sign:1,id:37,type:"tower",xyz:[1134.2076,6.7988,1091.334],r:[-.825154,-.564907],look:[-.648108,-.761549],h:13.91},{t:1892.7,sign:-1,id:38,type:"tower",xyz:[1130.0011,5.7767,1149.5363],r:[-.92248,-.386046],look:[-.971274,-.237963],h:13.91},{t:1945.35,sign:1,id:39,type:"tower",xyz:[1084.3913,4.1881,1186.0748],r:[-.921068,-.389401],look:[-.7597,-.650274],h:13.91},{t:1998,sign:-1,id:40,type:"tower",xyz:[1059.2903,6.1154,1278.7128],r:[-.246237,-.96921],look:[-.927704,-.373318],h:13.91},{t:2050.65,sign:1,id:41,type:"tower",xyz:[1005.8677,3.3735,1201.6393],r:[.192615,-.981274],look:[.376971,-.926225],h:13.91},{t:2103.2999999999997,sign:-1,id:42,type:"tower",xyz:[941.4627,4.3191,1224.2107],r:[.41864,-.908152],look:[-.154782,-.987949],h:13.91},{t:2155.95,sign:1,id:43,type:"tower",xyz:[918.5724,3.2778,1159.7681],r:[.632283,-.774737],look:[.780846,-.624724],h:13.91},{t:2208.6,sign:-1,id:44,type:"tower",xyz:[845.0979,5.2722,1121.665],r:[.982755,-.184911],look:[.613459,-.789726],h:13.91},{t:2261.25,sign:1,id:45,type:"tower",xyz:[925.6881,3.3608,1106.3411],r:[.419512,.90775],look:[.401605,.915813],h:13.91},{t:2313.9,sign:-1,id:46,type:"tower",xyz:[968.7532,3.8174,1067.3235],r:[.215936,.976408],look:[.48179,.876287],h:13.91},{t:2366.5499999999997,sign:1,id:47,type:"tower",xyz:[1026.5074,4.2287,1083.9551],r:[.314272,.949333],look:[-.040092,.999196],h:13.91},{t:2419.2,sign:-1,id:48,type:"tower",xyz:[1052.4868,3.4056,1033.2177],r:[.954259,.298981],look:[.816049,.577983],h:13.91},{t:2471.85,sign:1,id:49,type:"tower",xyz:[1110.0232,5.3472,989.038],r:[.879596,-.475722],look:[.829375,.558692],h:13.91},{t:2524.5,sign:-1,id:50,type:"tower",xyz:[1038.397,4.0611,985.2814],r:[.289602,-.957147],look:[.239764,-.970831],h:13.91},{t:2577.15,sign:1,id:51,type:"tower",xyz:[991.0188,5.2897,941.6863],r:[-.177919,-.984045],look:[.481884,-.876235],h:13.91},{t:2629.7999999999997,sign:-1,id:52,type:"tower",xyz:[936.807,4.3942,972.4611],r:[.003972,-.999992],look:[-.234057,-.972223],h:13.91},{t:2682.45,sign:1,id:53,type:"tower",xyz:[883.3912,5.252,947.8012],r:[-.116959,-.993137],look:[.21254,-.977152],h:13.91},{t:2735.1,sign:-1,id:54,type:"tower",xyz:[833.7551,4.7772,979.0219],r:[-.161426,-.986885],look:[-.378619,-.925553],h:13.91},{t:2787.75,sign:1,id:55,type:"tower",xyz:[777.3711,6.0615,961.2075],r:[-.195889,-.980626],look:[.095208,-.995457],h:13.91},{t:2840.4,sign:-1,id:56,type:"tower",xyz:[732.4573,6.4245,999.5805],r:[-.263016,-.964791],look:[-.495572,-.868567],h:13.91},{t:2893.0499999999997,sign:1,id:57,type:"tower",xyz:[674.1159,7.2445,989.2198],r:[-.305741,-.952115],look:[-.031186,-.999514],h:13.91},{t:2945.7,sign:-1,id:58,type:"tower",xyz:[634.9677,5.0348,1034.3649],r:[-.392493,-.919755],look:[-.614055,-.789264],h:13.91},{t:2998.35,sign:1,id:59,type:"tower",xyz:[576.2383,4.2501,1032.6521],r:[-.513379,-.858162],look:[-.196599,-.980484],h:13.91},{t:3051,sign:-1,id:60,type:"tower",xyz:[529.9177,4.1032,1085.3485],r:[-.440618,-.897695],look:[-.649926,-.759998],h:13.91},{t:3103.65,sign:1,id:61,type:"tower",xyz:[501.127,3.7396,1004.5938],r:[.047678,-.998863],look:[.857403,-.514645],h:13.91},{t:3156.2999999999997,sign:-1,id:62,type:"tower",xyz:[470.3754,2.6281,1053.2474],r:[-.800266,-.599645],look:[-.82414,-.566386],h:13.91},{t:3208.95,sign:1,id:63,type:"tower",xyz:[451.0852,2.9925,1099.413],r:[-.987901,.155083],look:[-.992381,-.123207],h:13.91},{t:3261.6,sign:-1,id:64,type:"tower",xyz:[483.3848,2.524,1147.4579],r:[-.978767,.204976],look:[-.922269,.38655],h:13.91},{t:3314.25,sign:1,id:65,type:"tower",xyz:[467.6953,2.6891,1203.3837],r:[-.986613,.163076],look:[-.995096,-.098911],h:13.91},{t:3366.9,sign:-1,id:66,type:"tower",xyz:[501.2708,3.1758,1251.3392],r:[-.987326,.158707],look:[-.911913,.410383],h:13.91},{t:3419.5499999999997,sign:1,id:67,type:"tower",xyz:[474.0444,2.3517,1306.0376],r:[-.99777,-.066752],look:[-.95424,-.299042],h:13.91},{t:3472.2,sign:-1,id:68,type:"tower",xyz:[494.508,9.8792,1378.6288],r:[-.618797,-.785551],look:[-.999757,-.022045],h:13.91},{t:3524.85,sign:1,id:69,type:"tower",xyz:[423.3533,2.2407,1347.5329],r:[-.151289,-.98849],look:[.129929,-.991523],h:13.91},{t:3577.5,sign:-1,id:70,type:"tower",xyz:[371.1562,7.8323,1386.6858],r:[-.016807,-.999859],look:[-.454174,-.890913],h:13.91},{t:3630.15,sign:1,id:71,type:"tower",xyz:[324.0557,4.2067,1342.0022],r:[.424399,-.905475],look:[.437348,-.899292],h:13.91},{t:3682.7999999999997,sign:-1,id:72,type:"tower",xyz:[269.3661,9.8442,1331.5972],r:[.6954,-.718623],look:[.398919,-.916986],h:13.91},{t:3735.45,sign:1,id:73,type:"tower",xyz:[257.3245,5.3661,1277.3521],r:[.894088,-.447892],look:[.948148,-.317828],h:13.91},{t:3788.1,sign:-1,id:74,type:"tower",xyz:[226.9895,9.8901,1230.7255],r:[.999864,-.016496],look:[.934763,-.355273],h:13.91},{t:3840.75,sign:1,id:75,type:"tower",xyz:[255.5009,5.7819,1183.1827],r:[.92701,.375036],look:[.909126,.416522],h:13.91},{t:3893.4,sign:-1,id:76,type:"tower",xyz:[257.8758,8.4289,1127.1938],r:[.922112,.386923],look:[.977396,.211417],h:13.91},{t:3946.0499999999997,sign:1,id:77,type:"tower",xyz:[295.3159,5.6282,1085.9285],r:[.92049,.390766],look:[.832373,.554216],h:13.91},{t:3998.7,sign:-1,id:78,type:"tower",xyz:[294.4533,5.5721,1028.4742],r:[.94415,.329515],look:[.993801,.111177],h:13.91},{t:4051.3499999999995,sign:1,id:79,type:"tower",xyz:[340.7385,4.5652,991.061],r:[.86998,.493087],look:[.777903,.628384],h:13.91},{t:4104,sign:1,id:80,type:"tower",xyz:[360.7678,4.9088,941.9332],r:[.953251,.302181],look:[.789085,.614284],h:13.91}],timing:{speed:166.6,sector1:1425.3,sector2:2877.3,activation:[2570,3560.8],detection:[2423.4,3190.3]}};var Sm=JSON.parse(new TextDecoder().decode(globalThis.__buffers.get("circuit.json")));var{road:Ai,L:Sn,turns:zh,control:Am,spatial:zw,official:Hw}=Sm,jl=Ai.length,Fo=N,Gw=new Fo(0,1,0),Tm=_t.clamp;function Uy(i,e){let t=Tm(e/i[5],-1,1);return i[2]+e*i[3]+t*t*(i[6]+t*(i[7]+t*i[8]))+(e-t*i[5])*t/i[5]*(2*i[6]+t*(3*i[7]+4*t*i[8]))}function Oh(i){let e=i*jl/Sn,t=Math.floor(e),n=Ai[t&jl-1],a=Ai[t+1&jl-1],r=e-t;return n.map((s,o)=>s+r*(a[o]-s))}var Bh=null;function Em(i){Bh=i}function Jn(i,e=0){let t=Sn/jl,n=Oh(i),a=Oh(i-t),r=Oh(i+t),s=new Fo(n[0],n[2],n[1]),o=new Fo(a[1]-r[1],0,r[0]-a[0]).normalize(),c=(u,m=n,v=0)=>Bh&&Math.abs(u)>m[5]+.221?Bh.level(i+v,u):Uy(m,u),l=Tm((c(e+.79)-c(e-.79))/1.58,-.53,.53),d=(c(e,r,t)-c(e,a,-t))/(t*2*Math.max(.3,1-n[4]*e)),f=new Fo(o.z,d,-o.x).normalize(),p=new Fo(o.x,l,o.z).clone().cross(f).normalize(),b=f.clone().cross(p).normalize();return{p:s,r:b,u:p,f,bank:l,slope:d,at:(u=0,m=0,v=0)=>{let M=s.clone().addScaledVector(o,u);return M.y=c(u),M.addScaledVector(p,m).addScaledVector(f,v)},right:o,k:n[4],half:n[5],row:n,quat:new zn().setFromRotationMatrix(new Ue().makeBasis(b,p,f.clone().negate()))}}var Rm=N;function Cm(i){let e=Vl.items.filter(n=>n.type==="tower").map(n=>{let a=new Rm(...n.xyz).add(new Rm(0,n.h-.337,0)),r=Jn(n.t+4).at(-n.sign*1.52,.15),s=new Pe([16772318,14609151,14477311,16185343,14937087][n.id%5]);return{socket:a,target:r,tone:s,dist:0}}),t=[];for(let n=0;n<4;n++){let a=new pa(16777215,0,63,1.024,.827,1.896);i.add(a,a.target),t.push(a)}return(n,a)=>{if(a<.361){for(let s of t)s.intensity=0;return}for(let s of e)s.dist=s.socket.distanceToSquared(n);e.sort((s,o)=>s.dist-o.dist);let r=Math.min(4450,e[4].dist);for(let s=0;s<4;s++){let o=t[s],c=e[s],l=1-_t.smoothstep(c.dist,.643*r,r);o.position.copy(c.socket),o.target.position.copy(c.target),o.color.copy(c.tone),o.intensity=(a<.72?91:594)*l}}}var Im="./assets/env/sun0.webp?v=acedefdd8015c1";var km="./assets/env/sun1.webp?v=78e2752275e30e";var Pm="./assets/env/sun2.webp?v=6ec302f8e429b7";var Yw=(function(){var i="b9H79Tebbbe9nk9Geueu9Geub9Gbb9Gouuuuuueu9Gvuuuuueu9Gduueu9Gluuuueu9Gvuuuuub9Gouuuuuub9Gluuuub9GiuuueuiYKdilveoveovrrwrrDDoDbqqbelve9Weiiviebeoweuec;G:Qdkr:nlAo9TW9T9VV95dbH9F9F939H79T9F9J9H229F9Jt9VV7bb8F9TW79O9V9Wt9FW9U9J9V9KW9wWVtW949c919M9MWV9mW4W2be8A9TW79O9V9Wt9FW9U9J9V9KW9wWVtW949c919M9MWVbd8F9TW79O9V9Wt9FW9U9J9V9KW9wWVtW949c919M9MWV9c9V919U9KbiE9TW79O9V9Wt9FW9U9J9V9KW9wWVtW949wWV79P9V9UblY9TW79O9V9Wt9FW9U9J9V9KW69U9KW949c919M9MWVbv8E9TW79O9V9Wt9FW9U9J9V9KW69U9KW949c919M9MWV9c9V919U9Kbo8A9TW79O9V9Wt9FW9U9J9V9KW69U9KW949wWV79P9V9UbrE9TW79O9V9Wt9FW9U9J9V9KW69U9KW949tWG91W9U9JWbwa9TW79O9V9Wt9FW9U9J9V9KW69U9KW949tWG91W9U9JW9c9V919U9KbDL9TW79O9V9Wt9FW9U9J9V9KWS9P2tWV9p9JtbqK9TW79O9V9Wt9FW9U9J9V9KWS9P2tWV9r919HtbkL9TW79O9V9Wt9FW9U9J9V9KWS9P2tWVT949WbxE9TW79O9V9Wt9F9V9Wt9P9T9P96W9wWVtW94J9H9J9OWbsa9TW79O9V9Wt9F9V9Wt9P9T9P96W9wWVtW94J9H9J9OW9ttV9P9Wbza9TW79O9V9Wt9F9V9Wt9P9T9P96W9wWVtW94SWt9J9O9sW9T9H9WbHK9TW79O9V9Wt9F79W9Ht9P9H29t9VVt9sW9T9H9WbOl79IV9RbADwebcekdLQq:X9MKdbk:xhdgud9:8Jjjjjbc;qw9Rgo8Kjjjjbdndnaembcbhrxekabcbyd;C:kjjbgwc:GeV86bbaoc;adfcbcjdz:vjjjb8AdnaiTmbaoc;adfadalzNjjjb8Akaoc;abfalfcbcbcjdal9RalcFe0Ez:vjjjb8Aaoc;abfaoc;adfalzNjjjb8AaocUf9cb83ibaoc8Wf9cb83ibaocyf9cb83ibaocaf9cb83ibaocKf9cb83ibaoczf9cb83ibao9cb83iwao9cb83ibcj;abal9Uc;WFbGcjdalca0EhDdnaicd6mbavcd9imbawTmbadcefhqaDci2gkal2hxaoc;alfclfhmaoc;qlfceVhPaoc;qofclVhsaoc;qofcKfhzaoc;qofczfhHcbhOincdhAcbhrdnavci6mbaz9cb83ibaH9cb83ibao9cb83i;yoao9cb83i;qoadaOfgrybbhCcbhXincbhQcbhLdninaralfhKarybbgYaC7aLVhLaQcP0meaKhraYhCaQcefgQaXfai6mbkkcbhCaoc;qofhQincwh8AcwhEdnaLaC93grcFeGg3cs0mbclhEa3ci0mba3cb9hcethEkdnarcw4cFeGg3cs0mbclh8Aa3ci0mba3cb9hceth8Aka8AaEfh3aQydbh5cwh8AcwhEdnarcz4cFeGg8Ecs0mbclhEa8Eci0mba8Ecb9hcethEka3a5fh3dnarcFFFFb0mbclh8AarcFFF8F0mbarcFFFr0ceth8AkaQa3aEfa8AfBdbaQclfhQaCcefgCcw9hmbkaKhraYhCaXczfgXai6mbkcbhrcehQashLinaQaraLydbaoc;qofarcdtfydb6EhraLclfhLaQcefgQcw9hmbkcihAkcbh3aoc;qlfcbcjdz:vjjjb8Aaoc;alfcwfcbBdbao9cb83i;alarclth8FadhaaDhhaqh5inaoc;qlfadcba3cufgrara30Eal2falzNjjjb8Aaiahaiah6EhgdnaDaia39Ra3aDfai6EgYcsfc9WGgraY9nmbaoc;qofaYfcbaraY9Rz:vjjjb8Akada3al2fh8Jcbh8Kina8Ka8FVcl4hXaoc;alfa8Kcdtfh8LaOh8Mcbh8Nina8NaOfhQdndndndndndna8KPldebidkaPa8Mc98GgLfhra5aLfh8Aaoc;qlfaQc98GgLfRbbhCcwhQinarRbbaQtaCVhCarcefhraQcwfgQca9hmbkaYTmla8Ncith8Ea8JaLfhEcbhKinaERbbhLcwhra8AhQinaQRbbartaLVhLaQcefhQarcwfgrca9hmbkaoc;qofaKfaLaC7aX93a8E486bba8Aalfh8AaEalfhEaLhCaKcefgKaY9hmbxlkkaYTmia8Mc9:Ghra8NcitcwGhEaoc;qlfaQceVfRbbcwtaoc;qlfaQc9:GfRbbVhLaoc;qofhQaghCinaQa5arfRbbcwtaaarfRbbVg8AaL9RgLcetaLcztcz91cs47cFFiGaE486bbaralfhraQcefhQa8AhLa3aCcufgC9hmbxikkaYTmda8JaQfhraoc;qlfaQfRbbhLaoc;qofhQaghCinaQarRbbg8AaL9RgLcetaLcKtcK91cr4786bbaQcefhQaralfhra8AhLa3aCcufgC9hmbxdkkaYTmeka8LydbhEcbhKaoc;qofhrincdhLcbhQinaLaraQfRbbcb9hfhLaQcefgQcz9hmbkclhCcbhQinaCaraQfRbbcd0fhCaQcefgQcz9hmbkcwh8AcbhQina8AaraQfRbbcP0fh8AaQcefgQcz9hmbkaLaCaLaC6EgQa8AaQa8A6EgQczaQcz6EaEfhEarczfhraKczfgKaY6mbka8LaEBdbka8Mcefh8Ma8Ncefg8Ncl9hmbka8Kcefg8KaA9hmbkaaaxfhaahakfhha5axfh5a3akfg3ai6mbkcbhrcehQamhLinaQaraLydbaoc;alfarcdtfydb6EhraLclfhLaQcefgChQaAaC9hmbkaoaOcd4fa8FcdVararcdSE86bbaOclfgOal6mbkkabaefh8Kabcefhralcd4gecbawEhqadcefhHaoc;abfceVhzcbhxdndninaiax9nmeaoc;qofcbcjdz:vjjjb8Aa8Kar9Raq6mdadaxal2gQfhkcbh8JaHaQfhsarcbaqz:vjjjbghaqfh5aDaiax9RaxaDfai6EgPcsfgrcl4cifcd4hAarc9WGg8LThmindndndndndndndndndndnawTmbaoa8Jcd4fRbbgLciGPlbedlbkaPTmdaka8Jfhraoc;abfa8JfRbbhLaoc;qofhQaPhCinaQarRbbg8AaL9RgLcetaLcKtcK91cr4786bbaQcefhQaralfhra8AhLaCcufgCmbxikkaPTmia8JcitcwGhEaoc;abfa8JceVfRbbcwtaoc;abfa8Jc9:GgrfRbbVhLakarfhraoc;qofhQaPhCinaQar8Vbbg8AaL9RgLcetaLcztcz91cs47cFFiGaE486bbaQcefhQaralfhra8AhLaCcufgCmbxdkkaza8Jc98GgEfhrasaEfh8Aaoc;abfaEfRbbhCcwhQinarRbbaQtaCVhCarcefhraQcwfgQca9hmbkaPTmbaLcl4hYa8JcitcKGh3akaEfhEcbhKinaERbbhLcwhra8AhQinaQRbbartaLVhLaQcefhQarcwfgrca9hmbkaoc;qofaKfaLaC7aY93a3486bba8Aalfh8AaEalfhEaLhCaKcefgKaP9hmbkkawmbcbhrxlka8LTmbcbhrdninaoc;qofarfgQcwf8PibaQ8Pib:e9qTmearczfgra8L9pmdxbkkdnavmbcehrxikcbhEaAhKaAhYinaoc;qofaEfgrcwf8Pibhyar8Pibh8PcdhLcbhQinaLaraQfRbbcb9hfhLaQcefgQcz9hmbkclhCcbhQinaCaraQfRbbcd0fhCaQcefgQcz9hmbkcwh8AcbhQina8AaraQfRbbcP0fh8AaQcefgQcz9hmbkaLaCaLaC6Egra8Aara8A6Egrczarcz6EaYfhYarcucbaya8P:e9cb9sEgQaraQ6EaKfhKaEczfgEa8L9pmdxbkkaha8Jcd4fgrarRbbcda8JcetcoGtV86bbxikdnaKaP6mbaYaP6mbaha8Jcd4fgrarRbbcia8JcetcoGtV86bba8Ka59RaP6mra5aoc;qofaPzNjjjbaPfh5xikaKaY9phrkaha8Jcd4fgQaQRbbara8JcetcoGtV86bbka8Ka59RaA6mla5cbaAz:vjjjbgOaAfhYdndna8Lmbamhrxekdna8KaY9RcK9pmbamhrxekarcdtc:q1jjbfcj1jjbawEg5ydxggcetc;:FFFeGh8Fcuh3cuagtcu7cFeGhacbh8Maoc;qofhLinaoc;qofa8MfhXczhEdndndnagPDbeeeeeeedekcucbaXcwf8PibaX8Pib:e9cb9sEhExekcbhra8FhEinaEaaaLarfRbb9nfhEarcefgrcz9hmbkkcih8Ecbh8AinczhQdndndna5a8AcdtfydbgKPDbeeeeeeedekcucbaXcwf8PibaX8Pib:e9cb9sEhQxekaKcetc;:FFFeGhQcuaKtcu7cFeGhCcbhrinaQaCaLarfRbb9nfhQarcefgrcz9hmbkkdndnaQaE6mbaKa39hmeaQaE9hmea5a8EcdtfydbcwSmeka8Ah8EaQhEka8Acefg8Aci9hmbkaOa8Mco4fgrarRbba8Ea8Mci4coGtV86bbdndndna5a8Ecdtfydbg3PDdbbbbbbbebkdncwa39Tg8ETmbcua3tcu7hQdndna3ceSmbcbh8NaLhXinaXhra8Eh8AcbhCinarRbbgEaQcFeGgKaEaK6EaCa3tVhCarcefhra8Acufg8AmbkaYaC86bbaXa8EfhXaYcefhYa8Na8Efg8Ncz6mbxdkkcbh8NaLhXinaXhra8Eh8AcbhCinarRbbgEaQcFeGgKaEaK6EaCcetVhCarcefhra8Acufg8AmbkaYaC:T9cFe:d9c:c:qj:bw9:9c:q;c1:I1e:d9c:b:c:e1z9:9ca188bbaXa8EfhXaYcefhYa8Na8Efg8Ncz6mbkkcbhrinaYaLarfRbbgC86bbaYaCaQcFeG9pfhYarcefgrcz9hmbxikkdna3ceSmbinaYcb86bbaYcefhYxbkkinaYcb86bbaYcefhYxbkkaYaX8Pbb83bbaYcwfaXcwf8Pbb83bbaYczfhYka8Mczfg8Ma8L9pgrmeaLczfhLa8KaY9RcK9pmbkkarTmlaYh5aYTmlka8Jcefg8Jal9hmbkaoc;abfakaPcufal2falzNjjjb8AaPaxfhxa5hra5mbkcbhrxdkdna8Kar9RaqalfgQcKcaawEgLaQaL0EgC9pmbcbhrxdkdnaQaL9pmbarcbaCaQ9RgQz:vjjjbaQfhrkaraoc;adfalzNjjjbalfhrdnawTmbaraoaezNjjjbaefhrkarab9Rhrxekcbhrkaoc;qwf8KjjjjbarkCbabaeadaialcdz:bjjjbk9reduaecd4gdaefgicaaica0Eabcj;abae9Uc;WFbGcjdaeca0Egifcufai9Uae2aiadfaicl4cifcd4f2fcefkmbcbabBd;C:kjjbk:Ese5u8Jjjjjbc;ae9Rgl8Kjjjjbcbhvdnaici9UgocHfae0mbabcbyd;m:kjjbgrc;GeV86bbalc;abfcFecjez:vjjjb8AalcUfgw9cu83ibalc8WfgD9cu83ibalcyfgq9cu83ibalcafgk9cu83ibalcKfgx9cu83ibalczfgm9cu83ibal9cu83iwal9cu83ibabaefc9WfhPabcefgsaofhednaiTmbcmcsarcb9kgzEhHcbhOcbhAcbhCcbhXcbhQindnaeaP9nmbcbhvxikaQcufhvadaCcdtfgLydbhKaLcwfydbhYaLclfydbh8AcbhEdndndninalc;abfavcsGcitfgoydlh3dndndnaoydbgoaK9hmba3a8ASmekdnaoa8A9hmba3aY9hmbaEcefhExekaoaY9hmea3aK9hmeaEcdfhEkaEc870mdaXcufhvaLaEciGcx2goc;i1jjbfydbcdtfydbh3aLaoc;e1jjbfydbcdtfydbh8AaLaoc;a1jjbfydbcdtfydbhKcbhodnindnalavcsGcdtfydba39hmbaohYxdkcuhYavcufhvaocefgocz9hmbkkaOa3aOSgvaYce9iaYaH9oVgoGfhOdndndncbcsavEaYaoEgvcs9hmbarce9imba3a3aAa3cefaASgvEgAcefSmecmcsavEhvkasavaEcdtc;WeGV86bbavcs9hmea3aA9Rgvcetavc8F917hvinaeavcFb0crtavcFbGV86bbaecefheavcje6hoavcr4hvaoTmbka3hAxvkcPhvasaEcdtcPV86bba3hAkavTmiavaH9omicdhocehEaQhYxlkavcufhvaEclfgEc;ab9hmbkkdnaLceaYaOSceta8AaOSEcx2gvc;a1jjbfydbcdtfydbgKTaLavc;e1jjbfydbcdtfydbg8AceSGaLavc;i1jjbfydbcdtfydbg3cdSGaOcb9hGazGg5ce9hmbaw9cu83ibaD9cu83ibaq9cu83ibak9cu83ibax9cu83ibam9cu83ibal9cu83iwal9cu83ibcbhOkcbhEaXcufgvhodnindnalaocsGcdtfydba8A9hmbaEhYxdkcuhYaocufhoaEcefgEcz9hmbkkcbhodnindnalavcsGcdtfydba39hmbaohExdkcuhEavcufhvaocefgocz9hmbkkaOaKaOSg8EfhLdndnaYcm0mbaYcefhYxekcbcsa8AaLSgvEhYaLavfhLkdndnaEcm0mbaEcefhExekcbcsa3aLSgvEhEaLavfhLkc9:cua8EEh8FcbhvaEaYcltVgacFeGhodndndninavc:W1jjbfRbbaoSmeavcefgvcz9hmbxdkka5aKaO9havcm0VVmbasavc;WeV86bbxekasa8F86bbaeaa86bbaecefhekdna8EmbaKaA9Rgvcetavc8F917hvinaeavcFb0gocrtavcFbGV86bbavcr4hvaecefheaombkaKhAkdnaYcs9hmba8AaA9Rgvcetavc8F917hvinaeavcFb0gocrtavcFbGV86bbavcr4hvaecefheaombka8AhAkdnaEcs9hmba3aA9Rgvcetavc8F917hvinaeavcFb0gocrtavcFbGV86bbavcr4hvaecefheaombka3hAkalaXcdtfaKBdbaXcefcsGhvdndnaYPzbeeeeeeeeeeeeeebekalavcdtfa8ABdbaXcdfcsGhvkdndnaEPzbeeeeeeeeeeeeeebekalavcdtfa3BdbavcefcsGhvkcihoalc;abfaQcitfgEaKBdlaEa8ABdbaQcefcsGhYcdhEavhXaLhOxekcdhoalaXcdtfa3BdbcehEaXcefcsGhXaQhYkalc;abfaYcitfgva8ABdlava3Bdbalc;abfaQaEfcsGcitfgva3BdlavaKBdbascefhsaQaofcsGhQaCcifgCai6mbkkdnaeaP9nmbcbhvxekcbhvinaeavfavc:W1jjbfRbb86bbavcefgvcz9hmbkaeab9Ravfhvkalc;aef8KjjjjbavkZeeucbhddninadcefgdc8F0meceadtae6mbkkadcrfcFeGcr9Uci2cdfabci9U2cHfkmbcbabBd;m:kjjbk:Adewu8Jjjjjbcz9Rhlcbhvdnaicvfae0mbcbhvabcbRb;m:kjjbc;qeV86bbal9cb83iwabcefhoabaefc98fhrdnaiTmbcbhwcbhDindnaoar6mbcbskadaDcdtfydbgqalcwfawaqav9Rgvavc8F91gv7av9Rc507gwcdtfgkydb9Rgvc8E91c9:Gavcdt7awVhvinaoavcFb0gecrtavcFbGV86bbavcr4hvaocefhoaembkakaqBdbaqhvaDcefgDai9hmbkkdnaoar9nmbcbskaocbBbbaoab9RclfhvkavkBeeucbhddninadcefgdc8F0meceadtae6mbkkadcwfcFeGcr9Uab2cvfk:bvli99dui99ludnaeTmbcuadcetcuftcu7:Zhvdndncuaicuftcu7:ZgoJbbbZMgr:lJbbb9p9DTmbar:Ohwxekcjjjj94hwkcbhicbhDinalclfIdbgrJbbbbJbbjZalIdbgq:lar:lMalcwfIdbgk:lMgr:varJbbbb9BEgrNhxaqarNhrdndnakJbbbb9GTmbaxhqxekJbbjZar:l:tgqaq:maxJbbbb9GEhqJbbjZax:l:tgxax:marJbbbb9GEhrkdndnalcxfIdbgxJbbj:;axJbbj:;9GEgkJbbjZakJbbjZ9FEavNJbbbZJbbb:;axJbbbb9GEMgx:lJbbb9p9DTmbax:Ohmxekcjjjj94hmkdndnaqJbbj:;aqJbbj:;9GEgxJbbjZaxJbbjZ9FEaoNJbbbZJbbb:;aqJbbbb9GEMgq:lJbbb9p9DTmbaq:OhPxekcjjjj94hPkdndnarJbbj:;arJbbj:;9GEgqJbbjZaqJbbjZ9FEaoNJbbbZJbbb:;arJbbbb9GEMgr:lJbbb9p9DTmbar:Ohsxekcjjjj94hskdndnadcl9hmbabaifgzas86bbazcifam86bbazcdfaw86bbazcefaP86bbxekabaDfgzas87ebazcofam87ebazclfaw87ebazcdfaP87ebkalczfhlaiclfhiaDcwfhDaecufgembkkk;hlld99eud99eudnaeTmbdndncuaicuftcu7:ZgvJbbbZMgo:lJbbb9p9DTmbao:Ohixekcjjjj94hikaic;8FiGhrinabcofcicdalclfIdb:lalIdb:l9EgialcwfIdb:lalaicdtfIdb:l9EEgialcxfIdb:lalaicdtfIdb:l9EEgiarV87ebdndnJbbj:;JbbjZalaicdtfIdbJbbbb9DEgoalaicd7cdtfIdbJ;Zl:1ZNNgwJbbj:;awJbbj:;9GEgDJbbjZaDJbbjZ9FEavNJbbbZJbbb:;awJbbbb9GEMgw:lJbbb9p9DTmbaw:Ohqxekcjjjj94hqkabcdfaq87ebdndnalaicefciGcdtfIdbJ;Zl:1ZNaoNgwJbbj:;awJbbj:;9GEgDJbbjZaDJbbjZ9FEavNJbbbZJbbb:;awJbbbb9GEMgw:lJbbb9p9DTmbaw:Ohqxekcjjjj94hqkabaq87ebdndnaoalaicufciGcdtfIdbJ;Zl:1ZNNgoJbbj:;aoJbbj:;9GEgwJbbjZawJbbjZ9FEavNJbbbZJbbb:;aoJbbbb9GEMgo:lJbbb9p9DTmbao:Ohixekcjjjj94hikabclfai87ebabcwfhbalczfhlaecufgembkkk;3viDue99eu8Jjjjjbcjd9Rgo8Kjjjjbadcd4hrdndndndnavcd9hmbadcl6meaohwarhDinawc:CuBdbawclfhwaDcufgDmbkaeTmiadcl6mdarcdthqalhkcbhxinaohwakhDarhminawawydbgPcbaDIdbgs:8cL4cFeGc:cufasJbbbb9BEgzaPaz9kEBdbaDclfhDawclfhwamcufgmmbkakaqfhkaxcefgxaeSmixbkkaeTmdxekaeTmekarcdthkavce9hhqadcl6hdcbhxindndndnaqmbadmdc:CuhDalhwarhminaDcbawIdbgs:8cL4cFeGc:cufasJbbbb9BEgPaDaP9kEhDawclfhwamcufgmmbxdkkc:CuhDdndnavPleddbdkadmdaohwalhmarhPinawcbamIdbgs:8cL4cFeGgzc;:bazc;:b0Ec:cufasJbbbb9BEBdbamclfhmawclfhwaPcufgPmbxdkkadmecbhwarhminaoawfcbalawfIdbgs:8cL4cFeGgPc8AaPc8A0Ec:cufasJbbbb9BEBdbawclfhwamcufgmmbkkadmbcbhwarhPinaDhmdnavceSmbaoawfydbhmkdndnalawfIdbgscjjj;8iamai9RcefgmcLt9R::NJbbbZJbbb:;asJbbbb9GEMgs:lJbbb9p9DTmbas:Ohzxekcjjjj94hzkabawfazcFFFrGamcKtVBdbawclfhwaPcufgPmbkkabakfhbalakfhlaxcefgxae9hmbkkaocjdf8Kjjjjbk;YqdXui998Jjjjjbc:qd9Rgv8Kjjjjbavc:Sefcbc;Kbz:vjjjb8AcbhodnadTmbcbhoaiTmbdndnabaeSmbaehrxekavcuadcdtgwadcFFFFi0Ecbyd;u:kjjbHjjjjbbgrBd:SeavceBd:mdaraeawzNjjjb8Akavc:GefcwfcbBdbav9cb83i:Geavc:Gefaradaiavc:Sefz:ojjjbavyd:GehDadci9Ugqcbyd;u:kjjbHjjjjbbheavc:Sefavyd:mdgkcdtfaeBdbavakcefgwBd:mdaecbaqz:vjjjbhxavc:SefawcdtfcuaicdtaicFFFFi0Ecbyd;u:kjjbHjjjjbbgmBdbavakcdfgPBd:mdalc;ebfhsaDheamhwinawalIdbasaeydbgzcwazcw6EcdtfIdbMUdbaeclfheawclfhwaicufgimbkavc:SefaPcdtfcuaqcdtadcFFFF970Ecbyd;u:kjjbHjjjjbbgPBdbdnadci6mbarheaPhwaqhiinawamaeydbcdtfIdbamaeclfydbcdtfIdbMamaecwfydbcdtfIdbMUdbaecxfheawclfhwaicufgimbkkakcifhoalc;ebfhHavc;qbfhOavheavyd:KehAavyd:OehCcbhzcbhwcbhXcehQinaehLcihkarawci2gKcdtfgeydbhsaeclfydbhdabaXcx2fgicwfaecwfydbgYBdbaiclfadBdbaiasBdbaxawfce86bbaOaYBdwaOadBdlaOasBdbaPawcdtfcbBdbdnazTmbcihkaLhiinaOakcdtfaiydbgeBdbakaeaY9haeas9haead9hGGfhkaiclfhiazcufgzmbkkaXcefhXcbhzinaCaAarazaKfcdtfydbcdtgifydbcdtfgYheaDaifgdydbgshidnasTmbdninaeydbawSmeaeclfheaicufgiTmdxbkkaeaYascdtfc98fydbBdbadadydbcufBdbkazcefgzci9hmbkdndnakTmbcuhwJbbbbh8Acbhdavyd:KehYavyd:OehKindndnaDaOadcdtfydbcdtgzfydbgembadcefhdxekadcs0hiamazfgsIdbhEasalcbadcefgdaiEcdtfIdbaHaecwaecw6EcdtfIdbMg3Udba3aE:th3aecdthiaKaYazfydbcdtfheinaPaeydbgzcdtfgsa3asIdbMgEUdbaEa8Aa8AaE9DgsEh8AazawasEhwaeclfheaic98fgimbkkadak9hmbkawcu9hmekaQaq9pmdindnaxaQfRbbmbaQhwxdkaqaQcefgQ9hmbxikkakczakcz6EhzaOheaLhOawcu9hmbkkaocdtavc:Seffc98fhedninaoTmeaeydbcbyd;q:kjjbH:bjjjbbaec98fheaocufhoxbkkavc:qdf8Kjjjjbk;IlevucuaicdtgvaicFFFFi0Egocbyd;u:kjjbHjjjjbbhralalyd9GgwcdtfarBdbalawcefBd9GabarBdbaocbyd;u:kjjbHjjjjbbhralalyd9GgocdtfarBdbalaocefBd9GabarBdlcuadcdtadcFFFFi0Ecbyd;u:kjjbHjjjjbbhralalyd9GgocdtfarBdbalaocefBd9GabarBdwabydbcbavz:vjjjb8Aadci9UhDdnadTmbabydbhoaehladhrinaoalydbcdtfgvavydbcefBdbalclfhlarcufgrmbkkdnaiTmbabydbhlabydlhrcbhvaihoinaravBdbarclfhralydbavfhvalclfhlaocufgombkkdnadci6mbabydlhrabydwhvcbhlinaecwfydbhoaeclfydbhdaraeydbcdtfgwawydbgwcefBdbavawcdtfalBdbaradcdtfgdadydbgdcefBdbavadcdtfalBdbaraocdtfgoaoydbgocefBdbavaocdtfalBdbaecxfheaDalcefgl9hmbkkdnaiTmbabydlheabydbhlinaeaeydbalydb9RBdbalclfhlaeclfheaicufgimbkkkQbabaeadaic;K1jjbz:njjjbkQbabaeadaic;m:jjjbz:njjjbk9DeeuabcFeaicdtz:vjjjbhlcbhbdnadTmbindnalaeydbcdtfgiydbcu9hmbaiabBdbabcefhbkaeclfheadcufgdmbkkabk;:kivuo99lu8Jjjjjbcj;Hb9Rgl8Kjjjjbcbhvalc:m;Gbfcbc;Kbz:vjjjb8AalcuadcdtadcFFFFi0Egocbyd;u:kjjbHjjjjbbgrBd:m9GalceBd;S9Galcwfcbyd:8:kjjbBdbalcb8Pd:0:kjjb83ibalc;W;Gbfcwfcbyd;i:kjjbBdbalcb8Pd;a:kjjb83i;W9Gaicd4hwdndnadmbJFFuFhDJFFuuhqJFFuuhkJFFuFhxJFFuuhmJFFuFhPxekawcdthsaehzincbhiinalaifgHazaifIdbgDaHIdbgxaxaD9EEUdbalc;W;GbfaifgHaDaHIdbgxaxaD9DEUdbaiclfgicx9hmbkazasfhzavcefgvad9hmbkalIdwhqalId;49GhDalIdlhkalId;09GhxalIdbhmalId;W9GhPkdndnadTmbJbbbbJbbjZJbbbbaPam:tgPaPJbbbb9DEgPaxak:tgxaxaP9DEgxaDaq:tgDaDax9DEgD:vaDJbbbb9BEhDawcdthsarhHadhzindndnaDaeIdbam:tNJb;au9eNJbbbZMgx:lJbbb9p9DTmbax:Ohixekcjjjj94hikaicztaicwtcj;GiGVaicsGVc:p;G:dKGcH2c;d;H:WKGcv2c;j:KM;jbGhvdndnaDaeclfIdbak:tNJb;au9eNJbbbZMgx:lJbbb9p9DTmbax:Ohixekcjjjj94hikaicztaicwtcj;GiGVaicsGVc:p;G:dKGcH2c;d;H:WKGcq2cM;j:KMeGavVhvdndnaDaecwfIdbaq:tNJb;au9eNJbbbZMgx:lJbbb9p9DTmbax:Ohixekcjjjj94hikaHavaicztaicwtcj;GiGVaicsGVc:p;G:dKGcH2c;d;H:WKGcC2c:KM;j:KdGVBdbaeasfheaHclfhHazcufgzmbkalcbcj;Gbz:vjjjbhiarhHadheinaiaHydbgzcFrGcx2fgvavydbcefBdbaiazcq4cFrGcx2fgvavydlcefBdlaiazcC4cFrGcx2fgzazydwcefBdwaHclfhHaecufgembxdkkalcbcj;Gbz:vjjjb8AkcbhHcbhzcbhecbhvinalaHfgiydbhsaiazBdbaicwfgwydbhOawavBdbaiclfgiydbhwaiaeBdbasazfhzaOavfhvawaefheaHcxfgHcj;Gb9hmbkcbhHalaocbyd;u:kjjbHjjjjbbgiBd:q9GdnadTmbabhzinazaHBdbazclfhzadaHcefgH9hmbkabhHadhzinalaraHydbgecdtfydbcFrGcx2fgvavydbgvcefBdbaiavcdtfaeBdbaHclfhHazcufgzmbkaihHadhzinalaraHydbgecdtfydbcq4cFrGcx2fgvavydlgvcefBdlabavcdtfaeBdbaHclfhHazcufgzmbkabhHadhzinalaraHydbgecdtfydbcC4cFrGcx2fgvavydwgvcefBdwaiavcdtfaeBdbaHclfhHazcufgzmbkcbhHinabaiydbcdtfaHBdbaiclfhiadaHcefgH9hmbkkclhidninaic98Smealc:m;Gbfaifydbcbyd;q:kjjbH:bjjjbbaic98fhixbkkalcj;Hbf8Kjjjjbk9teiucbcbyd;y:kjjbgeabcifc98GfgbBd;y:kjjbdndnabZbcztgd9nmbcuhiabad9RcFFifcz4nbcuSmekaehikaik;teeeudndnaeabVciGTmbabhixekdndnadcz9pmbabhixekabhiinaiaeydbBdbaiaeydlBdlaiaeydwBdwaiaeydxBdxaeczfheaiczfhiadc9Wfgdcs0mbkkadcl6mbinaiaeydbBdbaeclfheaiclfhiadc98fgdci0mbkkdnadTmbinaiaeRbb86bbaicefhiaecefheadcufgdmbkkabk:3eedudndnabciGTmbabhixekaecFeGc:b:c:ew2hldndnadcz9pmbabhixekabhiinaialBdxaialBdwaialBdlaialBdbaiczfhiadc9Wfgdcs0mbkkadcl6mbinaialBdbaiclfhiadc98fgdci0mbkkdnadTmbinaiae86bbaicefhiadcufgdmbkkabk9teiucbcbyd;y:kjjbgeabcrfc94GfgbBd;y:kjjbdndnabZbcztgd9nmbcuhiabad9RcFFifcz4nbcuSmekaehikaik9:eiuZbhedndncbyd;y:kjjbgdaecztgi9nmbcuheadai9RcFFifcz4nbcuSmekadhekcbabae9Rcifc98Gcbyd;y:kjjbfgdBd;y:kjjbdnadZbcztge9nmbadae9RcFFifcz4nb8Akkk;Qddbcjwk;mdbbbbdbbblbbbwbbbbbbbebbbdbbblbbbwbbbbbbbbbbbbbbbb4:h9w9N94:P:gW:j9O:ye9Pbbbbbbebbbdbbbebbbdbbbbbbbdbbbbbbbebbbbbbb:l29hZ;69:9kZ;N;76Z;rg97Z;z;o9xZ8J;B85Z;:;u9yZ;b;k9HZ:2;Z9DZ9e:l9mZ59A8KZ:r;T3Z:A:zYZ79OHZ;j4::8::Y:D9V8:bbbb9s:49:Z8R:hBZ9M9M;M8:L;z;o8:;8:PG89q;x:J878R:hQ8::M:B;e87bbbbbbjZbbjZbbjZ:E;V;N8::Y:DsZ9i;H;68:xd;R8:;h0838:;W:NoZbbbb:WV9O8:uf888:9i;H;68:9c9G;L89;n;m9m89;D8Ko8:bbbbf:8tZ9m836ZS:2AZL;zPZZ818EZ9e:lxZ;U98F8:819E;68:FFuuFFuuFFuuFFuFFFuFFFuFbc;mqkzebbbebbbdbbb9G:vbb",e=new Uint8Array([32,0,65,2,1,106,34,33,3,128,11,4,13,64,6,253,10,7,15,116,127,5,8,12,40,16,19,54,20,9,27,255,113,17,42,67,24,23,146,148,18,14,22,45,70,69,56,114,101,21,25,63,75,136,108,28,118,29,73,115]);if(typeof WebAssembly!="object")return{supported:!1};var t,n=WebAssembly.instantiate(a(i),{}).then(function(p){t=p.instance,t.exports.__wasm_call_ctors(),t.exports.meshopt_encodeVertexVersion(0),t.exports.meshopt_encodeIndexVersion(1)});function a(p){for(var b=new Uint8Array(p.length),g=0;g<p.length;++g){var u=p.charCodeAt(g);b[g]=u>96?u-97:u>64?u-39:u+4}for(var m=0,g=0;g<p.length;++g)b[m++]=b[g]<60?e[b[g]]:(b[g]-60)*64+b[++g];return b.buffer.slice(0,m)}function r(p){if(!p)throw new Error("Assertion failed")}function s(p){return new Uint8Array(p.buffer,p.byteOffset,p.byteLength)}function o(p,b,g,u){var m=t.exports.sbrk,v=m(b.length*4),M=m(g*4),_=new Uint8Array(t.exports.memory.buffer),S=s(b);_.set(S,v),u&&u(v,v,b.length,g);var w=p(M,v,b.length,g);_=new Uint8Array(t.exports.memory.buffer);var x=new Uint32Array(g);new Uint8Array(x.buffer).set(_.subarray(M,M+g*4)),S.set(_.subarray(v,v+b.length*4)),m(v-m(0));for(var y=0;y<b.length;++y)b[y]=x[b[y]];return[x,w]}function c(p,b,g,u){var m=t.exports.sbrk,v=m(g*4),M=m(g*u),_=new Uint8Array(t.exports.memory.buffer);_.set(s(b),M),p(v,M,g,u),_=new Uint8Array(t.exports.memory.buffer);var S=new Uint32Array(g);return new Uint8Array(S.buffer).set(_.subarray(v,v+g*4)),m(v-m(0)),S}function l(p,b,g,u,m){var v=t.exports.sbrk,M=v(b),_=v(u*m),S=new Uint8Array(t.exports.memory.buffer);S.set(s(g),_);var w=p(M,b,_,u,m),x=new Uint8Array(w);return x.set(S.subarray(M,M+w)),v(M-v(0)),x}function d(p){for(var b=0,g=0;g<p.length;++g){var u=p[g];b=b<u?u:b}return b}function f(p,b){if(r(b==2||b==4),b==4)return new Uint32Array(p.buffer,p.byteOffset,p.byteLength/4);var g=new Uint16Array(p.buffer,p.byteOffset,p.byteLength/2);return new Uint32Array(g)}function h(p,b,g,u,m,v,M){var _=t.exports.sbrk,S=_(g*u),w=_(g*v),x=new Uint8Array(t.exports.memory.buffer);x.set(s(b),w),p(S,g,u,m,w,M);var y=new Uint8Array(g*u);return y.set(x.subarray(S,S+g*u)),_(S-_(0)),y}return{ready:n,supported:!0,reorderMesh:function(p,b,g){var u=b?g?t.exports.meshopt_optimizeVertexCacheStrip:t.exports.meshopt_optimizeVertexCache:void 0;return o(t.exports.meshopt_optimizeVertexFetchRemap,p,d(p)+1,u)},reorderPoints:function(p,b){return r(p instanceof Float32Array),r(p.length%b==0),r(b>=3),c(t.exports.meshopt_spatialSortRemap,p,p.length/b,b*4)},encodeVertexBuffer:function(p,b,g){r(g>0&&g<=256),r(g%4==0);var u=t.exports.meshopt_encodeVertexBufferBound(b,g);return l(t.exports.meshopt_encodeVertexBuffer,u,p,b,g)},encodeIndexBuffer:function(p,b,g){r(g==2||g==4),r(b%3==0);var u=f(p,g),m=t.exports.meshopt_encodeIndexBufferBound(b,d(u)+1);return l(t.exports.meshopt_encodeIndexBuffer,m,u,b,4)},encodeIndexSequence:function(p,b,g){r(g==2||g==4);var u=f(p,g),m=t.exports.meshopt_encodeIndexSequenceBound(b,d(u)+1);return l(t.exports.meshopt_encodeIndexSequence,m,u,b,4)},encodeGltfBuffer:function(p,b,g,u){var m={ATTRIBUTES:this.encodeVertexBuffer,TRIANGLES:this.encodeIndexBuffer,INDICES:this.encodeIndexSequence};return r(m[u]),m[u](p,b,g)},encodeFilterOct:function(p,b,g,u){return r(g==4||g==8),r(u>=1&&u<=16),h(t.exports.meshopt_encodeFilterOct,p,b,g,u,16)},encodeFilterQuat:function(p,b,g,u){return r(g==8),r(u>=4&&u<=16),h(t.exports.meshopt_encodeFilterQuat,p,b,g,u,16)},encodeFilterExp:function(p,b,g,u,m){r(g>0&&g%4==0),r(u>=1&&u<=24);var v={Separate:0,SharedVector:1,SharedComponent:2,Clamped:3};return h(t.exports.meshopt_encodeFilterExp,p,b,g,u,g,m?v[m]:1)}}})();var di=(function(){var i="b9H79Tebbbe8Fv9Gbb9Gvuuuuueu9Giuuub9Geueu9Giuuueuikqbeeedddillviebeoweuec:W:Odkr;leDo9TW9T9VV95dbH9F9F939H79T9F9J9H229F9Jt9VV7bb8A9TW79O9V9Wt9F9KW9J9V9KW9wWVtW949c919M9MWVbeY9TW79O9V9Wt9F9KW9J9V9KW69U9KW949c919M9MWVbdE9TW79O9V9Wt9F9KW9J9V9KW69U9KW949tWG91W9U9JWbiL9TW79O9V9Wt9F9KW9J9V9KWS9P2tWV9p9JtblK9TW79O9V9Wt9F9KW9J9V9KWS9P2tWV9r919HtbvL9TW79O9V9Wt9F9KW9J9V9KWS9P2tWVT949Wbol79IV9Rbrq:986qdbk;jYi5ud9:du8Jjjjjbcj;kb9Rgv8Kjjjjbc9:hodnalTmbcuhoaiRbbgrc;WeGc:Ge9hmbarcsGgwce0mbc9:hoalcufadcd4cbawEgDadfgrcKcaawEgqaraq0Egk6mbaicefhxcj;abad9Uc;WFbGcjdadca0EhmaialfgPar9Rgoadfhsavaoadz1jjjbgzceVhHcbhOdndninaeaO9nmeaPax9RaD6mdamaeaO9RaOamfgoae6EgAcsfglc9WGhCabaOad2fhXaAcethQaxaDfhiaOaeaoaeao6E9RhLalcl4cifcd4hKazcj;cbfaAfhYcbh8AazcjdfhEaHh3incbhodnawTmbaxa8Acd4fRbbhokaocFeGh5cbh8Eazcj;cbfhqinaih8Fdndndndna5a8Ecet4ciGgoc9:fPdebdkaPa8F9RaA6mrazcj;cbfa8EaA2fa8FaAz1jjjb8Aa8FaAfhixdkazcj;cbfa8EaA2fcbaAz:jjjjb8Aa8FhixekaPa8F9RaK6mva8FaKfhidnaCTmbaPai9RcK6mbaocdtc:q1jjbfcj1jjbawEhaczhrcbhlinargoc9Wfghaqfhrdndndndndndnaaa8Fahco4fRbbalcoG4ciGcdtfydbPDbedvivvvlvkar9cb83bbarcwf9cb83bbxlkarcbaiRbdai8Xbb9c:c:qj:bw9:9c:q;c1:I1e:d9c:b:c:e1z9:gg9cjjjjjz:dg8J9qE86bbaqaofgrcGfag9c8F1:NghcKtc8F91aicdfa8J9c8N1:Nfg8KRbbG86bbarcVfcba8KahcjeGcr4fghRbbag9cjjjjjl:dg8J9qE86bbarc7fcbaha8J9c8L1:NfghRbbag9cjjjjjd:dg8J9qE86bbarctfcbaha8J9c8K1:NfghRbbag9cjjjjje:dg8J9qE86bbarc91fcbaha8J9c8J1:NfghRbbag9cjjjj;ab:dg8J9qE86bbarc4fcbaha8J9cg1:NfghRbbag9cjjjja:dg8J9qE86bbarc93fcbaha8J9ch1:NfghRbbag9cjjjjz:dgg9qE86bbarc94fcbahag9ca1:NfghRbbai8Xbe9c:c:qj:bw9:9c:q;c1:I1e:d9c:b:c:e1z9:gg9cjjjjjz:dg8J9qE86bbarc95fag9c8F1:NgicKtc8F91aha8J9c8N1:NfghRbbG86bbarc96fcbahaicjeGcr4fgiRbbag9cjjjjjl:dg8J9qE86bbarc97fcbaia8J9c8L1:NfgiRbbag9cjjjjjd:dg8J9qE86bbarc98fcbaia8J9c8K1:NfgiRbbag9cjjjjje:dg8J9qE86bbarc99fcbaia8J9c8J1:NfgiRbbag9cjjjj;ab:dg8J9qE86bbarc9:fcbaia8J9cg1:NfgiRbbag9cjjjja:dg8J9qE86bbarcufcbaia8J9ch1:NfgiRbbag9cjjjjz:dgg9qE86bbaiag9ca1:NfhixikaraiRblaiRbbghco4g8Ka8KciSg8KE86bbaqaofgrcGfaiclfa8Kfg8KRbbahcl4ciGg8La8LciSg8LE86bbarcVfa8Ka8Lfg8KRbbahcd4ciGg8La8LciSg8LE86bbarc7fa8Ka8Lfg8KRbbahciGghahciSghE86bbarctfa8Kahfg8KRbbaiRbeghco4g8La8LciSg8LE86bbarc91fa8Ka8Lfg8KRbbahcl4ciGg8La8LciSg8LE86bbarc4fa8Ka8Lfg8KRbbahcd4ciGg8La8LciSg8LE86bbarc93fa8Ka8Lfg8KRbbahciGghahciSghE86bbarc94fa8Kahfg8KRbbaiRbdghco4g8La8LciSg8LE86bbarc95fa8Ka8Lfg8KRbbahcl4ciGg8La8LciSg8LE86bbarc96fa8Ka8Lfg8KRbbahcd4ciGg8La8LciSg8LE86bbarc97fa8Ka8Lfg8KRbbahciGghahciSghE86bbarc98fa8KahfghRbbaiRbigico4g8Ka8KciSg8KE86bbarc99faha8KfghRbbaicl4ciGg8Ka8KciSg8KE86bbarc9:faha8KfghRbbaicd4ciGg8Ka8KciSg8KE86bbarcufaha8KfgrRbbaiciGgiaiciSgiE86bbaraifhixdkaraiRbwaiRbbghcl4g8Ka8KcsSg8KE86bbaqaofgrcGfaicwfa8Kfg8KRbbahcsGghahcsSghE86bbarcVfa8KahfghRbbaiRbeg8Kcl4g8La8LcsSg8LE86bbarc7faha8LfghRbba8KcsGg8Ka8KcsSg8KE86bbarctfaha8KfghRbbaiRbdg8Kcl4g8La8LcsSg8LE86bbarc91faha8LfghRbba8KcsGg8Ka8KcsSg8KE86bbarc4faha8KfghRbbaiRbig8Kcl4g8La8LcsSg8LE86bbarc93faha8LfghRbba8KcsGg8Ka8KcsSg8KE86bbarc94faha8KfghRbbaiRblg8Kcl4g8La8LcsSg8LE86bbarc95faha8LfghRbba8KcsGg8Ka8KcsSg8KE86bbarc96faha8KfghRbbaiRbvg8Kcl4g8La8LcsSg8LE86bbarc97faha8LfghRbba8KcsGg8Ka8KcsSg8KE86bbarc98faha8KfghRbbaiRbog8Kcl4g8La8LcsSg8LE86bbarc99faha8LfghRbba8KcsGg8Ka8KcsSg8KE86bbarc9:faha8KfghRbbaiRbrgicl4g8Ka8KcsSg8KE86bbarcufaha8KfgrRbbaicsGgiaicsSgiE86bbaraifhixekarai8Pbb83bbarcwfaicwf8Pbb83bbaiczfhikdnaoaC9pmbalcdfhlaoczfhraPai9RcL0mekkaoaC6moaimexokaCmva8FTmvkaqaAfhqa8Ecefg8Ecl9hmbkdndndndnawTmbasa8Acd4fRbbgociGPlbedrbkaATmdaza8Afh8Fazcj;cbfhhcbh8EaEhaina8FRbbhraahocbhlinaoahalfRbbgqce4cbaqceG9R7arfgr86bbaoadfhoaAalcefgl9hmbkaacefhaa8Fcefh8FahaAfhha8Ecefg8Ecl9hmbxikkaATmeaza8Afhaazcj;cbfhhcbhoceh8EaYh8FinaEaofhlaa8Vbbhrcbhoinala8FaofRbbcwtahaofRbbgqVc;:FiGce4cbaqceG9R7arfgr87bbaladfhlaLaocefgofmbka8FaQfh8FcdhoaacdfhaahaQfhha8EceGhlcbh8EalmbxdkkaATmbcbaocl49Rh8Eaza8AfRbbhqcwhoa3hlinalRbbaotaqVhqalcefhlaocwfgoca9hmbkcbhhaEh8FaYhainazcj;cbfahfRbbhrcwhoaahlinalRbbaotarVhralaAfhlaocwfgoca9hmbkara8E93aq7hqcbhoa8Fhlinalaqao486bbalcefhlaocwfgoca9hmbka8Fadfh8FaacefhaahcefghaA9hmbkkaEclfhEa3clfh3a8Aclfg8Aad6mbkaXazcjdfaAad2z1jjjb8AazazcjdfaAcufad2fadz1jjjb8AaAaOfhOaihxaimbkc9:hoxdkcbc99aPax9RakSEhoxekc9:hokavcj;kbf8Kjjjjbaok;cseHu8Jjjjjbc;ae9Rgv8Kjjjjbc9:hodnaeci9UgrcHfal0mbcuhoaiRbbgwc;WeGc;Ge9hmbawcsGgwce0mbavc;abfcFecjez:jjjjb8AavcUf9cu83ibavc8Wf9cu83ibavcyf9cu83ibavcaf9cu83ibavcKf9cu83ibavczf9cu83ibav9cu83iwav9cu83ibaialfc9WfhDaicefgqarfhidnaeTmbcmcsawceSEhkcbhxcbhmcbhPcbhwcbhlindnaiaD9nmbc9:hoxikdndnaqRbbgoc;Ve0mbavc;abfalaocu7gscl4fcsGcitfgzydlhrazydbhzdnaocsGgHak9pmbavawasfcsGcdtfydbaxaHEhoaHThsdndnadcd9hmbabaPcetfgHaz87ebaHclfao87ebaHcdfar87ebxekabaPcdtfgHazBdbaHcwfaoBdbaHclfarBdbkaxasfhxcdhHavawcdtfaoBdbawasfhwcehsalhOxdkdndnaHcsSmbaHc987aHamffcefhoxekaicefhoai8SbbgHcFeGhsdndnaHcu9mmbaohixekaicvfhiascFbGhscrhHdninao8SbbgOcFbGaHtasVhsaOcu9kmeaocefhoaHcrfgHc8J9hmbxdkkaocefhikasce4cbasceG9R7amfhokdndnadcd9hmbabaPcetfgHaz87ebaHclfao87ebaHcdfar87ebxekabaPcdtfgHazBdbaHcwfaoBdbaHclfarBdbkcdhHavawcdtfaoBdbcehsawcefhwalhOaohmxekdnaocpe0mbaxcefgHavawaDaocsGfRbbgocl49RcsGcdtfydbaocz6gzEhravawao9RcsGcdtfydbaHazfgAaocsGgHEhoaHThCdndnadcd9hmbabaPcetfgHax87ebaHclfao87ebaHcdfar87ebxekabaPcdtfgHaxBdbaHcwfaoBdbaHclfarBdbkcdhsavawcdtfaxBdbavawcefgwcsGcdtfarBdbcihHavc;abfalcitfgOaxBdlaOarBdbavawazfgwcsGcdtfaoBdbalcefcsGhOawaCfhwaxhzaAaCfhxxekaxcbaiRbbgOEgzaoc;:eSgHfhraOcsGhCaOcl4hAdndnaOcs0mbarcefhoxekarhoavawaA9RcsGcdtfydbhrkdndnaCmbaocefhxxekaohxavawaO9RcsGcdtfydbhokdndnaHTmbaicefhHxekaicdfhHai8SbegscFeGhzdnascu9kmbaicofhXazcFbGhzcrhidninaH8SbbgscFbGaitazVhzascu9kmeaHcefhHaicrfgic8J9hmbkaXhHxekaHcefhHkazce4cbazceG9R7amfgmhzkdndnaAcsSmbaHhsxekaHcefhsaH8SbbgicFeGhrdnaicu9kmbaHcvfhXarcFbGhrcrhidninas8SbbgHcFbGaitarVhraHcu9kmeascefhsaicrfgic8J9hmbkaXhsxekascefhskarce4cbarceG9R7amfgmhrkdndnaCcsSmbashixekascefhias8SbbgocFeGhHdnaocu9kmbascvfhXaHcFbGhHcrhodninai8SbbgscFbGaotaHVhHascu9kmeaicefhiaocrfgoc8J9hmbkaXhixekaicefhikaHce4cbaHceG9R7amfgmhokdndnadcd9hmbabaPcetfgHaz87ebaHclfao87ebaHcdfar87ebxekabaPcdtfgHazBdbaHcwfaoBdbaHclfarBdbkcdhsavawcdtfazBdbavawcefgwcsGcdtfarBdbcihHavc;abfalcitfgXazBdlaXarBdbavawaOcz6aAcsSVfgwcsGcdtfaoBdbawaCTaCcsSVfhwalcefcsGhOkaqcefhqavc;abfaOcitfgOarBdlaOaoBdbavc;abfalasfcsGcitfgraoBdlarazBdbawcsGhwalaHfcsGhlaPcifgPae6mbkkcbc99aiaDSEhokavc;aef8Kjjjjbaok:clevu8Jjjjjbcz9Rhvdnaecvfal9nmbc9:skdnaiRbbc;:eGc;qeSmbcuskav9cb83iwaicefhoaialfc98fhrdnaeTmbdnadcdSmbcbhwindnaoar6mbc9:skaocefhlao8SbbgicFeGhddndnaicu9mmbalhoxekaocvfhoadcFbGhdcrhidninal8SbbgDcFbGaitadVhdaDcu9kmealcefhlaicrfgic8J9hmbxdkkalcefhokabawcdtfadc8Etc8F91adcd47avcwfadceGcdtVglydbfgiBdbalaiBdbawcefgwae9hmbxdkkcbhwindnaoar6mbc9:skaocefhlao8SbbgicFeGhddndnaicu9mmbalhoxekaocvfhoadcFbGhdcrhidninal8SbbgDcFbGaitadVhdaDcu9kmealcefhlaicrfgic8J9hmbxdkkalcefhokabawcetfadc8Etc8F91adcd47avcwfadceGcdtVglydbfgi87ebalaiBdbawcefgwae9hmbkkcbc99aoarSEk:Lvoeue99dud99eud99dndnadcl9hmbaeTmeindndnabcdfgd8Sbb:Yab8Sbbgi:Ygl:l:tabcefgv8Sbbgo:Ygr:l:tgwJbb;:9cawawNJbbbbawawJbbbb9GgDEgq:mgkaqaicb9iEalMgwawNakaqaocb9iEarMgqaqNMM:r:vglNJbbbZJbbb:;aDEMgr:lJbbb9p9DTmbar:Ohixekcjjjj94hikadai86bbdndnaqalNJbbbZJbbb:;aqJbbbb9GEMgq:lJbbb9p9DTmbaq:Ohdxekcjjjj94hdkavad86bbdndnawalNJbbbZJbbb:;awJbbbb9GEMgw:lJbbb9p9DTmbaw:Ohdxekcjjjj94hdkabad86bbabclfhbaecufgembxdkkaeTmbindndnabclfgd8Ueb:Yab8Uebgi:Ygl:l:tabcdfgv8Uebgo:Ygr:l:tgwJb;:FSawawNJbbbbawawJbbbb9GgDEgq:mgkaqaicb9iEalMgwawNakaqaocb9iEarMgqaqNMM:r:vglNJbbbZJbbb:;aDEMgr:lJbbb9p9DTmbar:Ohixekcjjjj94hikadai87ebdndnaqalNJbbbZJbbb:;aqJbbbb9GEMgq:lJbbb9p9DTmbaq:Ohdxekcjjjj94hdkavad87ebdndnawalNJbbbZJbbb:;awJbbbb9GEMgw:lJbbb9p9DTmbaw:Ohdxekcjjjj94hdkabad87ebabcwfhbaecufgembkkk;oiliui99iue99dnaeTmbcbhiabhlindndnJ;Zl81Zalcof8UebgvciV:Y:vgoal8Ueb:YNgrJb;:FSNJbbbZJbbb:;arJbbbb9GEMgw:lJbbb9p9DTmbaw:OhDxekcjjjj94hDkalclf8Uebhqalcdf8UebhkabaiavcefciGfcetfaD87ebdndnaoak:YNgwJb;:FSNJbbbZJbbb:;awJbbbb9GEMgx:lJbbb9p9DTmbax:OhDxekcjjjj94hDkabaiavciGfgkcd7cetfaD87ebdndnaoaq:YNgoJb;:FSNJbbbZJbbb:;aoJbbbb9GEMgx:lJbbb9p9DTmbax:OhDxekcjjjj94hDkabaiavcufciGfcetfaD87ebdndnJbbjZararN:tawawN:taoaoN:tgrJbbbbarJbbbb9GE:rJb;:FSNJbbbZMgr:lJbbb9p9DTmbar:Ohvxekcjjjj94hvkabakcetfav87ebalcwfhlaiclfhiaecufgembkkk9mbdnadcd4ae2gdTmbinababydbgecwtcw91:Yaece91cjjj98Gcjjj;8if::NUdbabclfhbadcufgdmbkkk9teiucbcbyd:K1jjbgeabcifc98GfgbBd:K1jjbdndnabZbcztgd9nmbcuhiabad9RcFFifcz4nbcuSmekaehikaik;teeeudndnaeabVciGTmbabhixekdndnadcz9pmbabhixekabhiinaiaeydbBdbaiaeydlBdlaiaeydwBdwaiaeydxBdxaeczfheaiczfhiadc9Wfgdcs0mbkkadcl6mbinaiaeydbBdbaeclfheaiclfhiadc98fgdci0mbkkdnadTmbinaiaeRbb86bbaicefhiaecefheadcufgdmbkkabk:3eedudndnabciGTmbabhixekaecFeGc:b:c:ew2hldndnadcz9pmbabhixekabhiinaialBdxaialBdwaialBdlaialBdbaiczfhiadc9Wfgdcs0mbkkadcl6mbinaialBdbaiclfhiadc98fgdci0mbkkdnadTmbinaiae86bbaicefhiadcufgdmbkkabkk81dbcjwk8Kbbbbdbbblbbbwbbbbbbbebbbdbbblbbbwbbbbc:Kwkl8WNbb",e="b9H79TebbbeKl9Gbb9Gvuuuuueu9Giuuub9Geueuikqbbebeedddilve9Weeeviebeoweuec:q:6dkr;leDo9TW9T9VV95dbH9F9F939H79T9F9J9H229F9Jt9VV7bb8A9TW79O9V9Wt9F9KW9J9V9KW9wWVtW949c919M9MWVbdY9TW79O9V9Wt9F9KW9J9V9KW69U9KW949c919M9MWVblE9TW79O9V9Wt9F9KW9J9V9KW69U9KW949tWG91W9U9JWbvL9TW79O9V9Wt9F9KW9J9V9KWS9P2tWV9p9JtboK9TW79O9V9Wt9F9KW9J9V9KWS9P2tWV9r919HtbrL9TW79O9V9Wt9F9KW9J9V9KWS9P2tWVT949Wbwl79IV9RbDq;X9Mqlbzik9:evu8Jjjjjbcz9Rhbcbheincbhdcbhiinabcwfadfaicjuaead4ceGglE86bbaialfhiadcefgdcw9hmbkaec:q:yjjbfai86bbaecitc:q1jjbfab8Piw83ibaecefgecjd9hmbkk:183lYud97dur978Jjjjjbcj;kb9Rgv8Kjjjjbc9:hodnalTmbcuhoaiRbbgrc;WeGc:Ge9hmbarcsGgwce0mbc9:hoalcufadcd4cbawEgDadfgrcKcaawEgqaraq0Egk6mbaicefhxavaialfgmar9Rgoad;8qbbcj;abad9Uc;WFbGcjdadca0EhPdndndnadTmbaoadfhscbhzinaeaz9nmdamax9RaD6miabazad2fhHaxaDfhOaPaeaz9RazaPfae6EgAcsfgocl4cifcd4hCavcj;cbfaoc9WGgXcetfhQavcj;cbfaXci2fhLavcj;cbfaXfhKcbhYaoc;ab6h8AincbhodnawTmbaxaYcd4fRbbhokaocFeGhEcbh3avcj;cbfh5indndndndnaEa3cet4ciGgoc9:fPdebdkamaO9RaX6mwavcj;cbfa3aX2faOaX;8qbbaOaAfhOxdkavcj;cbfa3aX2fcbaX;8kbxekamaO9RaC6moaoclVcbawEhraOaCfhocbhidna8Ambamao9Rc;Gb6mbcbhlina5alfhidndndndndndnaOalco4fRbbgqciGarfPDbedibledibkaipxbbbbbbbbbbbbbbbbpklbxlkaiaopbblaopbbbg8Eclp:mea8EpmbzeHdOiAlCvXoQrLg8Ecdp:mea8EpmbzeHdOiAlCvXoQrLpxiiiiiiiiiiiiiiiip9og8Fpxiiiiiiiiiiiiiiiip8Jg8Ep5b9cjF;8;4;W;G;ab9:9cU1:Ngacitc:q1jjbfpbibaac:q:yjjbfRbbgapsa8Ep5e9cjF;8;4;W;G;ab9:9cU1:Nghcitc:q1jjbfpbibp9UpmbedilvorzHOACXQLpPa8Fa8Ep9spklbaaaoclffahc:q:yjjbfRbbfhoxikaiaopbbwaopbbbg8Eclp:mea8EpmbzeHdOiAlCvXoQrLpxssssssssssssssssp9og8Fpxssssssssssssssssp8Jg8Ep5b9cjF;8;4;W;G;ab9:9cU1:Ngacitc:q1jjbfpbibaac:q:yjjbfRbbgapsa8Ep5e9cjF;8;4;W;G;ab9:9cU1:Nghcitc:q1jjbfpbibp9UpmbedilvorzHOACXQLpPa8Fa8Ep9spklbaaaocwffahc:q:yjjbfRbbfhoxdkaiaopbbbpklbaoczfhoxekaiaopbbdaoRbbgacitc:q1jjbfpbibaac:q:yjjbfRbbgapsaoRbeghcitc:q1jjbfpbibp9UpmbedilvorzHOACXQLpPpklbaaaocdffahc:q:yjjbfRbbfhokdndndndndndnaqcd4ciGarfPDbedibledibkaiczfpxbbbbbbbbbbbbbbbbpklbxlkaiczfaopbblaopbbbg8Eclp:mea8EpmbzeHdOiAlCvXoQrLg8Ecdp:mea8EpmbzeHdOiAlCvXoQrLpxiiiiiiiiiiiiiiiip9og8Fpxiiiiiiiiiiiiiiiip8Jg8Ep5b9cjF;8;4;W;G;ab9:9cU1:Ngacitc:q1jjbfpbibaac:q:yjjbfRbbgapsa8Ep5e9cjF;8;4;W;G;ab9:9cU1:Nghcitc:q1jjbfpbibp9UpmbedilvorzHOACXQLpPa8Fa8Ep9spklbaaaoclffahc:q:yjjbfRbbfhoxikaiczfaopbbwaopbbbg8Eclp:mea8EpmbzeHdOiAlCvXoQrLpxssssssssssssssssp9og8Fpxssssssssssssssssp8Jg8Ep5b9cjF;8;4;W;G;ab9:9cU1:Ngacitc:q1jjbfpbibaac:q:yjjbfRbbgapsa8Ep5e9cjF;8;4;W;G;ab9:9cU1:Nghcitc:q1jjbfpbibp9UpmbedilvorzHOACXQLpPa8Fa8Ep9spklbaaaocwffahc:q:yjjbfRbbfhoxdkaiczfaopbbbpklbaoczfhoxekaiczfaopbbdaoRbbgacitc:q1jjbfpbibaac:q:yjjbfRbbgapsaoRbeghcitc:q1jjbfpbibp9UpmbedilvorzHOACXQLpPpklbaaaocdffahc:q:yjjbfRbbfhokdndndndndndnaqcl4ciGarfPDbedibledibkaicafpxbbbbbbbbbbbbbbbbpklbxlkaicafaopbblaopbbbg8Eclp:mea8EpmbzeHdOiAlCvXoQrLg8Ecdp:mea8EpmbzeHdOiAlCvXoQrLpxiiiiiiiiiiiiiiiip9og8Fpxiiiiiiiiiiiiiiiip8Jg8Ep5b9cjF;8;4;W;G;ab9:9cU1:Ngacitc:q1jjbfpbibaac:q:yjjbfRbbgapsa8Ep5e9cjF;8;4;W;G;ab9:9cU1:Nghcitc:q1jjbfpbibp9UpmbedilvorzHOACXQLpPa8Fa8Ep9spklbaaaoclffahc:q:yjjbfRbbfhoxikaicafaopbbwaopbbbg8Eclp:mea8EpmbzeHdOiAlCvXoQrLpxssssssssssssssssp9og8Fpxssssssssssssssssp8Jg8Ep5b9cjF;8;4;W;G;ab9:9cU1:Ngacitc:q1jjbfpbibaac:q:yjjbfRbbgapsa8Ep5e9cjF;8;4;W;G;ab9:9cU1:Nghcitc:q1jjbfpbibp9UpmbedilvorzHOACXQLpPa8Fa8Ep9spklbaaaocwffahc:q:yjjbfRbbfhoxdkaicafaopbbbpklbaoczfhoxekaicafaopbbdaoRbbgacitc:q1jjbfpbibaac:q:yjjbfRbbgapsaoRbeghcitc:q1jjbfpbibp9UpmbedilvorzHOACXQLpPpklbaaaocdffahc:q:yjjbfRbbfhokdndndndndndnaqco4arfPDbedibledibkaic8Wfpxbbbbbbbbbbbbbbbbpklbxlkaic8Wfaopbblaopbbbg8Eclp:mea8EpmbzeHdOiAlCvXoQrLg8Ecdp:mea8EpmbzeHdOiAlCvXoQrLpxiiiiiiiiiiiiiiiip9og8Fpxiiiiiiiiiiiiiiiip8Jg8Ep5b9cjF;8;4;W;G;ab9:9cU1:Ngicitc:q1jjbfpbibaic:q:yjjbfRbbgipsa8Ep5e9cjF;8;4;W;G;ab9:9cU1:Ngqcitc:q1jjbfpbibp9UpmbedilvorzHOACXQLpPa8Fa8Ep9spklbaiaoclffaqc:q:yjjbfRbbfhoxikaic8Wfaopbbwaopbbbg8Eclp:mea8EpmbzeHdOiAlCvXoQrLpxssssssssssssssssp9og8Fpxssssssssssssssssp8Jg8Ep5b9cjF;8;4;W;G;ab9:9cU1:Ngicitc:q1jjbfpbibaic:q:yjjbfRbbgipsa8Ep5e9cjF;8;4;W;G;ab9:9cU1:Ngqcitc:q1jjbfpbibp9UpmbedilvorzHOACXQLpPa8Fa8Ep9spklbaiaocwffaqc:q:yjjbfRbbfhoxdkaic8Wfaopbbbpklbaoczfhoxekaic8WfaopbbdaoRbbgicitc:q1jjbfpbibaic:q:yjjbfRbbgipsaoRbegqcitc:q1jjbfpbibp9UpmbedilvorzHOACXQLpPpklbaiaocdffaqc:q:yjjbfRbbfhokalc;abfhialcjefaX0meaihlamao9Rc;Fb0mbkkdnaiaX9pmbaici4hlinamao9RcK6mwa5aifhqdndndndndndnaOaico4fRbbalcoG4ciGarfPDbedibledibkaqpxbbbbbbbbbbbbbbbbpkbbxlkaqaopbblaopbbbg8Eclp:mea8EpmbzeHdOiAlCvXoQrLg8Ecdp:mea8EpmbzeHdOiAlCvXoQrLpxiiiiiiiiiiiiiiiip9og8Fpxiiiiiiiiiiiiiiiip8Jg8Ep5b9cjF;8;4;W;G;ab9:9cU1:Ngacitc:q1jjbfpbibaac:q:yjjbfRbbgapsa8Ep5e9cjF;8;4;W;G;ab9:9cU1:Nghcitc:q1jjbfpbibp9UpmbedilvorzHOACXQLpPa8Fa8Ep9spkbbaaaoclffahc:q:yjjbfRbbfhoxikaqaopbbwaopbbbg8Eclp:mea8EpmbzeHdOiAlCvXoQrLpxssssssssssssssssp9og8Fpxssssssssssssssssp8Jg8Ep5b9cjF;8;4;W;G;ab9:9cU1:Ngacitc:q1jjbfpbibaac:q:yjjbfRbbgapsa8Ep5e9cjF;8;4;W;G;ab9:9cU1:Nghcitc:q1jjbfpbibp9UpmbedilvorzHOACXQLpPa8Fa8Ep9spkbbaaaocwffahc:q:yjjbfRbbfhoxdkaqaopbbbpkbbaoczfhoxekaqaopbbdaoRbbgacitc:q1jjbfpbibaac:q:yjjbfRbbgapsaoRbeghcitc:q1jjbfpbibp9UpmbedilvorzHOACXQLpPpkbbaaaocdffahc:q:yjjbfRbbfhokalcdfhlaiczfgiaX6mbkkaohOaoTmoka5aXfh5a3cefg3cl9hmbkdndndndnawTmbasaYcd4fRbbglciGPlbedwbkaXTmdavcjdfaYfhlavaYfpbdbhgcbhoinalavcj;cbfaofpblbg8JaKaofpblbg8KpmbzeHdOiAlCvXoQrLg8LaQaofpblbg8MaLaofpblbg8NpmbzeHdOiAlCvXoQrLgypmbezHdiOAlvCXorQLg8Ecep9Ta8Epxeeeeeeeeeeeeeeeeg8Fp9op9Hp9rg8Eagp9Uggp9Abbbaladfglaga8Ea8Epmlvorlvorlvorlvorp9Uggp9Abbbaladfglaga8Ea8EpmwDqkwDqkwDqkwDqkp9Uggp9Abbbaladfglaga8Ea8EpmxmPsxmPsxmPsxmPsp9Uggp9Abbbaladfglaga8LaypmwDKYqk8AExm35Ps8E8Fg8Ecep9Ta8Ea8Fp9op9Hp9rg8Ep9Uggp9Abbbaladfglaga8Ea8Epmlvorlvorlvorlvorp9Uggp9Abbbaladfglaga8Ea8EpmwDqkwDqkwDqkwDqkp9Uggp9Abbbaladfglaga8Ea8EpmxmPsxmPsxmPsxmPsp9Uggp9Abbbaladfglaga8Ja8KpmwKDYq8AkEx3m5P8Es8Fg8Ja8Ma8NpmwKDYq8AkEx3m5P8Es8Fg8KpmbezHdiOAlvCXorQLg8Ecep9Ta8Ea8Fp9op9Hp9rg8Ep9Uggp9Abbbaladfglaga8Ea8Epmlvorlvorlvorlvorp9Uggp9Abbbaladfglaga8Ea8EpmwDqkwDqkwDqkwDqkp9Uggp9Abbbaladfglaga8Ea8EpmxmPsxmPsxmPsxmPsp9Uggp9Abbbaladfglaga8Ja8KpmwDKYqk8AExm35Ps8E8Fg8Ecep9Ta8Ea8Fp9op9Hp9rg8Ep9Ug8Fp9Abbbaladfgla8Fa8Ea8Epmlvorlvorlvorlvorp9Ug8Fp9Abbbaladfgla8Fa8Ea8EpmwDqkwDqkwDqkwDqkp9Ug8Fp9Abbbaladfgla8Fa8Ea8EpmxmPsxmPsxmPsxmPsp9Uggp9AbbbaladfhlaoczfgoaX6mbxikkaXTmeavcjdfaYfhlavaYfpbdbhgcbhoinalavcj;cbfaofpblbg8JaKaofpblbg8KpmbzeHdOiAlCvXoQrLg8LaQaofpblbg8MaLaofpblbg8NpmbzeHdOiAlCvXoQrLgypmbezHdiOAlvCXorQLg8Ecep:nea8Epxebebebebebebebebg8Fp9op:bep9rg8Eagp:oeggp9Abbbaladfglaga8Ea8Epmlvorlvorlvorlvorp:oeggp9Abbbaladfglaga8Ea8EpmwDqkwDqkwDqkwDqkp:oeggp9Abbbaladfglaga8Ea8EpmxmPsxmPsxmPsxmPsp:oeggp9Abbbaladfglaga8LaypmwDKYqk8AExm35Ps8E8Fg8Ecep:nea8Ea8Fp9op:bep9rg8Ep:oeggp9Abbbaladfglaga8Ea8Epmlvorlvorlvorlvorp:oeggp9Abbbaladfglaga8Ea8EpmwDqkwDqkwDqkwDqkp:oeggp9Abbbaladfglaga8Ea8EpmxmPsxmPsxmPsxmPsp:oeggp9Abbbaladfglaga8Ja8KpmwKDYq8AkEx3m5P8Es8Fg8Ja8Ma8NpmwKDYq8AkEx3m5P8Es8Fg8KpmbezHdiOAlvCXorQLg8Ecep:nea8Ea8Fp9op:bep9rg8Ep:oeggp9Abbbaladfglaga8Ea8Epmlvorlvorlvorlvorp:oeggp9Abbbaladfglaga8Ea8EpmwDqkwDqkwDqkwDqkp:oeggp9Abbbaladfglaga8Ea8EpmxmPsxmPsxmPsxmPsp:oeggp9Abbbaladfglaga8Ja8KpmwDKYqk8AExm35Ps8E8Fg8Ecep:nea8Ea8Fp9op:bep9rg8Ep:oeg8Fp9Abbbaladfgla8Fa8Ea8Epmlvorlvorlvorlvorp:oeg8Fp9Abbbaladfgla8Fa8Ea8EpmwDqkwDqkwDqkwDqkp:oeg8Fp9Abbbaladfgla8Fa8Ea8EpmxmPsxmPsxmPsxmPsp:oeggp9AbbbaladfhlaoczfgoaX6mbxdkkaXTmbcbhocbalcl4gl9Rc8FGhiavcjdfaYfhravaYfpbdbh8Finaravcj;cbfaofpblbggaKaofpblbg8JpmbzeHdOiAlCvXoQrLg8KaQaofpblbg8LaLaofpblbg8MpmbzeHdOiAlCvXoQrLg8NpmbezHdiOAlvCXorQLg8Eaip:Rea8Ealp:Sep9qg8Ea8Fp9rg8Fp9Abbbaradfgra8Fa8Ea8Epmlvorlvorlvorlvorp9rg8Fp9Abbbaradfgra8Fa8Ea8EpmwDqkwDqkwDqkwDqkp9rg8Fp9Abbbaradfgra8Fa8Ea8EpmxmPsxmPsxmPsxmPsp9rg8Fp9Abbbaradfgra8Fa8Ka8NpmwDKYqk8AExm35Ps8E8Fg8Eaip:Rea8Ealp:Sep9qg8Ep9rg8Fp9Abbbaradfgra8Fa8Ea8Epmlvorlvorlvorlvorp9rg8Fp9Abbbaradfgra8Fa8Ea8EpmwDqkwDqkwDqkwDqkp9rg8Fp9Abbbaradfgra8Fa8Ea8EpmxmPsxmPsxmPsxmPsp9rg8Fp9Abbbaradfgra8Faga8JpmwKDYq8AkEx3m5P8Es8Fgga8La8MpmwKDYq8AkEx3m5P8Es8Fg8JpmbezHdiOAlvCXorQLg8Eaip:Rea8Ealp:Sep9qg8Ep9rg8Fp9Abbbaradfgra8Fa8Ea8Epmlvorlvorlvorlvorp9rg8Fp9Abbbaradfgra8Fa8Ea8EpmwDqkwDqkwDqkwDqkp9rg8Fp9Abbbaradfgra8Fa8Ea8EpmxmPsxmPsxmPsxmPsp9rg8Fp9Abbbaradfgra8Faga8JpmwDKYqk8AExm35Ps8E8Fg8Eaip:Rea8Ealp:Sep9qg8Ep9rg8Fp9Abbbaradfgra8Fa8Ea8Epmlvorlvorlvorlvorp9rg8Fp9Abbbaradfgra8Fa8Ea8EpmwDqkwDqkwDqkwDqkp9rg8Fp9Abbbaradfgra8Fa8Ea8EpmxmPsxmPsxmPsxmPsp9rg8Fp9AbbbaradfhraoczfgoaX6mbkkaYclfgYad6mbkaHavcjdfaAad2;8qbbavavcjdfaAcufad2fad;8qbbaAazfhzc9:hoaOhxaOmbxlkkaeTmbaDalfhrcbhocuhlinaralaD9RglfaD6mdaPaeao9RaoaPfae6Eaofgoae6mbkaial9Rhxkcbc99amax9RakSEhoxekc9:hokavcj;kbf8Kjjjjbaokwbz:bjjjbk::seHu8Jjjjjbc;ae9Rgv8Kjjjjbc9:hodnaeci9UgrcHfal0mbcuhoaiRbbgwc;WeGc;Ge9hmbawcsGgwce0mbavc;abfcFecje;8kbavcUf9cu83ibavc8Wf9cu83ibavcyf9cu83ibavcaf9cu83ibavcKf9cu83ibavczf9cu83ibav9cu83iwav9cu83ibaialfc9WfhDaicefgqarfhidnaeTmbcmcsawceSEhkcbhxcbhmcbhPcbhwcbhlindnaiaD9nmbc9:hoxikdndnaqRbbgoc;Ve0mbavc;abfalaocu7gscl4fcsGcitfgzydlhrazydbhzdnaocsGgHak9pmbavawasfcsGcdtfydbaxaHEhoaHThsdndnadcd9hmbabaPcetfgHaz87ebaHclfao87ebaHcdfar87ebxekabaPcdtfgHazBdbaHcwfaoBdbaHclfarBdbkaxasfhxcdhHavawcdtfaoBdbawasfhwcehsalhOxdkdndnaHcsSmbaHc987aHamffcefhoxekaicefhoai8SbbgHcFeGhsdndnaHcu9mmbaohixekaicvfhiascFbGhscrhHdninao8SbbgOcFbGaHtasVhsaOcu9kmeaocefhoaHcrfgHc8J9hmbxdkkaocefhikasce4cbasceG9R7amfhokdndnadcd9hmbabaPcetfgHaz87ebaHclfao87ebaHcdfar87ebxekabaPcdtfgHazBdbaHcwfaoBdbaHclfarBdbkcdhHavawcdtfaoBdbcehsawcefhwalhOaohmxekdnaocpe0mbaxcefgHavawaDaocsGfRbbgocl49RcsGcdtfydbaocz6gzEhravawao9RcsGcdtfydbaHazfgAaocsGgHEhoaHThCdndnadcd9hmbabaPcetfgHax87ebaHclfao87ebaHcdfar87ebxekabaPcdtfgHaxBdbaHcwfaoBdbaHclfarBdbkcdhsavawcdtfaxBdbavawcefgwcsGcdtfarBdbcihHavc;abfalcitfgOaxBdlaOarBdbavawazfgwcsGcdtfaoBdbalcefcsGhOawaCfhwaxhzaAaCfhxxekaxcbaiRbbgOEgzaoc;:eSgHfhraOcsGhCaOcl4hAdndnaOcs0mbarcefhoxekarhoavawaA9RcsGcdtfydbhrkdndnaCmbaocefhxxekaohxavawaO9RcsGcdtfydbhokdndnaHTmbaicefhHxekaicdfhHai8SbegscFeGhzdnascu9kmbaicofhXazcFbGhzcrhidninaH8SbbgscFbGaitazVhzascu9kmeaHcefhHaicrfgic8J9hmbkaXhHxekaHcefhHkazce4cbazceG9R7amfgmhzkdndnaAcsSmbaHhsxekaHcefhsaH8SbbgicFeGhrdnaicu9kmbaHcvfhXarcFbGhrcrhidninas8SbbgHcFbGaitarVhraHcu9kmeascefhsaicrfgic8J9hmbkaXhsxekascefhskarce4cbarceG9R7amfgmhrkdndnaCcsSmbashixekascefhias8SbbgocFeGhHdnaocu9kmbascvfhXaHcFbGhHcrhodninai8SbbgscFbGaotaHVhHascu9kmeaicefhiaocrfgoc8J9hmbkaXhixekaicefhikaHce4cbaHceG9R7amfgmhokdndnadcd9hmbabaPcetfgHaz87ebaHclfao87ebaHcdfar87ebxekabaPcdtfgHazBdbaHcwfaoBdbaHclfarBdbkcdhsavawcdtfazBdbavawcefgwcsGcdtfarBdbcihHavc;abfalcitfgXazBdlaXarBdbavawaOcz6aAcsSVfgwcsGcdtfaoBdbawaCTaCcsSVfhwalcefcsGhOkaqcefhqavc;abfaOcitfgOarBdlaOaoBdbavc;abfalasfcsGcitfgraoBdlarazBdbawcsGhwalaHfcsGhlaPcifgPae6mbkkcbc99aiaDSEhokavc;aef8Kjjjjbaok:clevu8Jjjjjbcz9Rhvdnaecvfal9nmbc9:skdnaiRbbc;:eGc;qeSmbcuskav9cb83iwaicefhoaialfc98fhrdnaeTmbdnadcdSmbcbhwindnaoar6mbc9:skaocefhlao8SbbgicFeGhddndnaicu9mmbalhoxekaocvfhoadcFbGhdcrhidninal8SbbgDcFbGaitadVhdaDcu9kmealcefhlaicrfgic8J9hmbxdkkalcefhokabawcdtfadc8Etc8F91adcd47avcwfadceGcdtVglydbfgiBdbalaiBdbawcefgwae9hmbxdkkcbhwindnaoar6mbc9:skaocefhlao8SbbgicFeGhddndnaicu9mmbalhoxekaocvfhoadcFbGhdcrhidninal8SbbgDcFbGaitadVhdaDcu9kmealcefhlaicrfgic8J9hmbxdkkalcefhokabawcetfadc8Etc8F91adcd47avcwfadceGcdtVglydbfgi87ebalaiBdbawcefgwae9hmbkkcbc99aoarSEk:SPliuo97eue978Jjjjjbca9Rhiaec98Ghldndnadcl9hmbdnalTmbcbhvabhdinadadpbbbgocKp:RecKp:Sep;6egraocwp:RecKp:Sep;6earp;Geaoczp:RecKp:Sep;6egwp;Gep;Kep;LegDpxbbbbbbbbbbbbbbbbp:2egqarpxbbbjbbbjbbbjbbbjgkp9op9rp;Kegrpxbb;:9cbb;:9cbb;:9cbb;:9cararp;MeaDaDp;Meawaqawakp9op9rp;Kegrarp;Mep;Kep;Kep;Jep;Negwp;Mepxbbn0bbn0bbn0bbn0gqp;KepxFbbbFbbbFbbbFbbbp9oaopxbbbFbbbFbbbFbbbFp9op9qarawp;Meaqp;Kecwp:RepxbFbbbFbbbFbbbFbbp9op9qaDawp;Meaqp;Keczp:RepxbbFbbbFbbbFbbbFbp9op9qpkbbadczfhdavclfgval6mbkkalaeSmeaipxbbbbbbbbbbbbbbbbgqpklbaiabalcdtfgdaeciGglcdtgv;8qbbdnalTmbaiaipblbgocKp:RecKp:Sep;6egraocwp:RecKp:Sep;6earp;Geaoczp:RecKp:Sep;6egwp;Gep;Kep;LegDaqp:2egqarpxbbbjbbbjbbbjbbbjgkp9op9rp;Kegrpxbb;:9cbb;:9cbb;:9cbb;:9cararp;MeaDaDp;Meawaqawakp9op9rp;Kegrarp;Mep;Kep;Kep;Jep;Negwp;Mepxbbn0bbn0bbn0bbn0gqp;KepxFbbbFbbbFbbbFbbbp9oaopxbbbFbbbFbbbFbbbFp9op9qarawp;Meaqp;Kecwp:RepxbFbbbFbbbFbbbFbbp9op9qaDawp;Meaqp;Keczp:RepxbbFbbbFbbbFbbbFbp9op9qpklbkadaiav;8qbbskdnalTmbcbhvabhdinadczfgxaxpbbbgopxbbbbbbFFbbbbbbFFgkp9oadpbbbgDaopmbediwDqkzHOAKY8AEgwczp:Reczp:Sep;6egraDaopmlvorxmPsCXQL358E8FpxFubbFubbFubbFubbp9op;7eawczp:Sep;6egwp;Gearp;Gep;Kep;Legopxbbbbbbbbbbbbbbbbp:2egqarpxbbbjbbbjbbbjbbbjgmp9op9rp;Kegrpxb;:FSb;:FSb;:FSb;:FSararp;Meaoaop;Meawaqawamp9op9rp;Kegrarp;Mep;Kep;Kep;Jep;Negwp;Mepxbbn0bbn0bbn0bbn0gqp;KepxFFbbFFbbFFbbFFbbp9oaoawp;Meaqp;Keczp:Rep9qgoarawp;Meaqp;KepxFFbbFFbbFFbbFFbbp9ogrpmwDKYqk8AExm35Ps8E8Fp9qpkbbadaDakp9oaoarpmbezHdiOAlvCXorQLp9qpkbbadcafhdavclfgval6mbkkalaeSmbaiczfpxbbbbbbbbbbbbbbbbgopklbaiaopklbaiabalcitfgdaeciGglcitgv;8qbbdnalTmbaiaipblzgopxbbbbbbFFbbbbbbFFgkp9oaipblbgDaopmbediwDqkzHOAKY8AEgwczp:Reczp:Sep;6egraDaopmlvorxmPsCXQL358E8FpxFubbFubbFubbFubbp9op;7eawczp:Sep;6egwp;Gearp;Gep;Kep;Legopxbbbbbbbbbbbbbbbbp:2egqarpxbbbjbbbjbbbjbbbjgmp9op9rp;Kegrpxb;:FSb;:FSb;:FSb;:FSararp;Meaoaop;Meawaqawamp9op9rp;Kegrarp;Mep;Kep;Kep;Jep;Negwp;Mepxbbn0bbn0bbn0bbn0gqp;KepxFFbbFFbbFFbbFFbbp9oaoawp;Meaqp;Keczp:Rep9qgoarawp;Meaqp;KepxFFbbFFbbFFbbFFbbp9ogrpmwDKYqk8AExm35Ps8E8Fp9qpklzaiaDakp9oaoarpmbezHdiOAlvCXorQLp9qpklbkadaiav;8qbbkk:oDllue97euv978Jjjjjbc8W9Rhidnaec98GglTmbcbhvabhoinaiaopbbbgraoczfgwpbbbgDpmlvorxmPsCXQL358E8Fgqczp:Segkclp:RepklbaopxbbjZbbjZbbjZbbjZpx;Zl81Z;Zl81Z;Zl81Z;Zl81Zakpxibbbibbbibbbibbbp9qp;6ep;NegkaraDpmbediwDqkzHOAKY8AEgrczp:Reczp:Sep;6ep;MegDaDp;Meakarczp:Sep;6ep;Megxaxp;Meakaqczp:Reczp:Sep;6ep;Megqaqp;Mep;Kep;Kep;Lepxbbbbbbbbbbbbbbbbp:4ep;Jepxb;:FSb;:FSb;:FSb;:FSgkp;Mepxbbn0bbn0bbn0bbn0grp;KepxFFbbFFbbFFbbFFbbgmp9oaxakp;Mearp;Keczp:Rep9qgxaDakp;Mearp;Keamp9oaqakp;Mearp;Keczp:Rep9qgkpmbezHdiOAlvCXorQLgrp5baipblbpEb:T:j83ibaocwfarp5eaipblbpEe:T:j83ibawaxakpmwDKYqk8AExm35Ps8E8Fgkp5baipblbpEd:T:j83ibaocKfakp5eaipblbpEi:T:j83ibaocafhoavclfgval6mbkkdnalaeSmbaiczfpxbbbbbbbbbbbbbbbbgkpklbaiakpklbaiabalcitfgoaeciGgvcitgw;8qbbdnavTmbaiaipblbgraipblzgDpmlvorxmPsCXQL358E8Fgqczp:Segkclp:RepklaaipxbbjZbbjZbbjZbbjZpx;Zl81Z;Zl81Z;Zl81Z;Zl81Zakpxibbbibbbibbbibbbp9qp;6ep;NegkaraDpmbediwDqkzHOAKY8AEgrczp:Reczp:Sep;6ep;MegDaDp;Meakarczp:Sep;6ep;Megxaxp;Meakaqczp:Reczp:Sep;6ep;Megqaqp;Mep;Kep;Kep;Lepxbbbbbbbbbbbbbbbbp:4ep;Jepxb;:FSb;:FSb;:FSb;:FSgkp;Mepxbbn0bbn0bbn0bbn0grp;KepxFFbbFFbbFFbbFFbbgmp9oaxakp;Mearp;Keczp:Rep9qgxaDakp;Mearp;Keamp9oaqakp;Mearp;Keczp:Rep9qgkpmbezHdiOAlvCXorQLgrp5baipblapEb:T:j83ibaiarp5eaipblapEe:T:j83iwaiaxakpmwDKYqk8AExm35Ps8E8Fgkp5baipblapEd:T:j83izaiakp5eaipblapEi:T:j83iKkaoaiaw;8qbbkk;uddiue978Jjjjjbc;ab9Rhidnadcd4ae2glc98GgvTmbcbheabhdinadadpbbbgocwp:Recwp:Sep;6eaocep:SepxbbjFbbjFbbjFbbjFp9opxbbjZbbjZbbjZbbjZp:Uep;Mepkbbadczfhdaeclfgeav6mbkkdnavalSmbaic8WfpxbbbbbbbbbbbbbbbbgopklbaicafaopklbaiczfaopklbaiaopklbaiabavcdtfgdalciGgecdtgv;8qbbdnaeTmbaiaipblbgocwp:Recwp:Sep;6eaocep:SepxbbjFbbjFbbjFbbjFp9opxbbjZbbjZbbjZbbjZp:Uep;Mepklbkadaiav;8qbbkk9teiucbcbydj1jjbgeabcifc98GfgbBdj1jjbdndnabZbcztgd9nmbcuhiabad9RcFFifcz4nbcuSmekaehikaikkkebcjwklz:Dbb",t=new Uint8Array([0,97,115,109,1,0,0,0,1,4,1,96,0,0,3,3,2,0,0,5,3,1,0,1,12,1,0,10,22,2,12,0,65,0,65,0,65,0,252,10,0,0,11,7,0,65,0,253,15,26,11]),n=new Uint8Array([32,0,65,2,1,106,34,33,3,128,11,4,13,64,6,253,10,7,15,116,127,5,8,12,40,16,19,54,20,9,27,255,113,17,42,67,24,23,146,148,18,14,22,45,70,69,56,114,101,21,25,63,75,136,108,28,118,29,73,115]);if(typeof WebAssembly!="object")return{supported:!1};var a=WebAssembly.validate(t)?o(e):o(i),r,s=WebAssembly.instantiate(a,{}).then(function(m){r=m.instance,r.exports.__wasm_call_ctors()});function o(m){for(var v=new Uint8Array(m.length),M=0;M<m.length;++M){var _=m.charCodeAt(M);v[M]=_>96?_-97:_>64?_-39:_+4}for(var S=0,M=0;M<m.length;++M)v[S++]=v[M]<60?n[v[M]]:(v[M]-60)*64+v[++M];return v.buffer.slice(0,S)}function c(m,v,M,_,S,w,x){var y=m.exports.sbrk,A=_+3&-4,T=y(A*S),I=y(w.length),k=new Uint8Array(m.exports.memory.buffer);k.set(w,I);var E=v(T,_,S,I,w.length);if(E==0&&x&&x(T,A,S),M.set(k.subarray(T,T+_*S)),y(T-y(0)),E!=0)throw new Error("Malformed buffer data: "+E)}var l={NONE:"",OCTAHEDRAL:"meshopt_decodeFilterOct",QUATERNION:"meshopt_decodeFilterQuat",EXPONENTIAL:"meshopt_decodeFilterExp"},d={ATTRIBUTES:"meshopt_decodeVertexBuffer",TRIANGLES:"meshopt_decodeIndexBuffer",INDICES:"meshopt_decodeIndexSequence"},f=[],h=0;function p(m){var v={object:new Worker(m),pending:0,requests:{}};return v.object.onmessage=function(M){var _=M.data;v.pending-=_.count,v.requests[_.id][_.action](_.value),delete v.requests[_.id]},v}function b(m){for(var v="self.ready = WebAssembly.instantiate(new Uint8Array(["+new Uint8Array(a)+"]), {}).then(function(result) { result.instance.exports.__wasm_call_ctors(); return result.instance; });self.onmessage = "+u.name+";"+c.toString()+u.toString(),M=new Blob([v],{type:"text/javascript"}),_=URL.createObjectURL(M),S=f.length;S<m;++S)f[S]=p(_);for(var S=m;S<f.length;++S)f[S].object.postMessage({});f.length=m,URL.revokeObjectURL(_)}function g(m,v,M,_,S){for(var w=f[0],x=1;x<f.length;++x)f[x].pending<w.pending&&(w=f[x]);return new Promise(function(y,A){var T=new Uint8Array(M),I=++h;w.pending+=m,w.requests[I]={resolve:y,reject:A},w.object.postMessage({id:I,count:m,size:v,source:T,mode:_,filter:S},[T.buffer])})}function u(m){var v=m.data;if(!v.id)return self.close();self.ready.then(function(M){try{var _=new Uint8Array(v.count*v.size);c(M,M.exports[v.mode],_,v.count,v.size,v.source,M.exports[v.filter]),self.postMessage({id:v.id,count:v.count,action:"resolve",value:_},[_.buffer])}catch(S){self.postMessage({id:v.id,count:v.count,action:"reject",value:S})}})}return{ready:s,supported:!0,useWorkers:function(m){b(m)},decodeVertexBuffer:function(m,v,M,_,S){c(r,r.exports.meshopt_decodeVertexBuffer,m,v,M,_,r.exports[l[S]])},decodeIndexBuffer:function(m,v,M,_){c(r,r.exports.meshopt_decodeIndexBuffer,m,v,M,_)},decodeIndexSequence:function(m,v,M,_){c(r,r.exports.meshopt_decodeIndexSequence,m,v,M,_)},decodeGltfBuffer:function(m,v,M,_,S,w){c(r,r.exports[d[S]],m,v,M,_,r.exports[l[w]])},decodeGltfBufferAsync:function(m,v,M,_,S){return f.length>0?g(m,v,M,d[_],l[S]):s.then(function(){var w=new Uint8Array(m*v);return c(r,r.exports[d[_]],w,m,v,M,r.exports[l[S]]),w})}}})();var $w=(function(){var i="b9H79Tebbbe9Hk9Geueu9Geub9Gbb9Gsuuuuuuuuuuuu99uueu9Gvuuuuub9Gvuuuuue999Gquuuuuuu99uueu9Gwuuuuuu99ueu9Giuuue999Gluuuueu9GiuuueuizsdilvoirwDbqqbeqlve9Weiiviebeoweuec:G:Pdkr:Tewo9TW9T9VV95dbH9F9F939H79T9F9J9H229F9Jt9VV7bbz9TW79O9V9Wt9F79P9T9W29P9M95bl8E9TW79O9V9Wt9F79P9T9W29P9M959x9Pt9OcttV9P9I91tW7bvQ9TW79O9V9Wt9F79P9T9W29P9M959q9V9P9Ut7boX9TW79O9V9Wt9F79P9T9W29P9M959t9J9H2Wbra9TW79O9V9Wt9F9V9Wt9P9T9P96W9wWVtW94SWt9J9O9sW9T9H9Wbwl79IV9RbDDwebcekdmxq:x:yesdbk:Z9VvKue99euY99Ou8Jjjjjbc;W;qb9Rgs8Kjjjjbcbhzascxfcbc;Kbz:ljjjb8AdnabaeSmbabaeadcdtz:kjjjb8AkdnamcdGTmbalcrfci4gHcbyd:m:jjjbHjjjjbbheascxfasyd2gOcdtfaeBdbasaOcefBd2aecbaHz:ljjjbhAcbhlcbhednadTmbcbhlabheadhHinaAaeydbgOci4fgCaCRbbgCceaOcrGgOtV86bbaCcu7aO4ceGalfhlaeclfheaHcufgHmbkcualcdtalcFFFFi0Ehekaecbyd:m:jjjbHjjjjbbhzascxfasyd2gecdtfazBdbasaecefBd2alcd4alfhOcehHinaHgecethHaeaO6mbkcbhXcuaecdtgOaecFFFFi0Ecbyd:m:jjjbHjjjjbbhHascxfasyd2gCcdtfaHBdbasaCcefBd2aHcFeaOz:ljjjbhQdnadTmbaecufhLcbhKindndnaQabaXcdtfgYydbgCc:v;t;h;Ev2aLGgOcdtfgAydbgHcuSmbceheinazaHcdtfydbaCSmdaOaefhHaecefheaQaHaLGgOcdtfgAydbgHcu9hmbkkazaKcdtfaCBdbaAaKBdbaKhHaKcefhKkaYaHBdbaXcefgXad9hmbkkaQcbyd1:jjjbH:bjjjbbasasyd2cufBd2kcualcefgecdtaecFFFFi0Ecbyd:m:jjjbHjjjjbbh8Aascxfasyd2gecdtfa8ABdbasa8ABdlasaecefBd2cuadcitadcFFFFe0Ecbyd:m:jjjbHjjjjbbhEascxfasyd2gecdtfaEBdbasaEBdwasaecefBd2asclfabadalcbz:cjjjbcualcdtg3alcFFFFi0Eg5cbyd:m:jjjbHjjjjbbhLascxfasyd2gecdtfaLBdbasaecefBd2a5cbyd:m:jjjbHjjjjbbh8Eascxfasyd2gecdtfa8EBdbasaecefBd2alcd4alfhOcehHinaHgecethHaeaO6mbkcbhYcuaecdtgOaecFFFFi0Ecbyd:m:jjjbHjjjjbbhHascxfasyd2gCcdtfaHBdbasaCcefBd2aHcFeaOz:ljjjbhQdnalTmbavcd4hCaecufhKinaYhednazTmbazaYcdtfydbhekaiaeaC2cdtfgeydlgHcH4aH7c:F:b:DD2aeydbgHcH4aH7c;D;O:B8J27aeydwgecH4ae7c:3F;N8N27aKGhHaYcdth8FdndndnazTmbaQaHcdtfgAydbgecuSmeaiaza8FfydbaC2cdtfhXcehOinaiazaecdtfydbaC2cdtfaXcxz:ojjjbTmiaHaOfheaOcefhOaQaeaKGgHcdtfgAydbgecu9hmbxdkkaQaHcdtfgAydbgecuSmbaiaYaC2cdtfhXcehOinaiaeaC2cdtfaXcxz:ojjjbTmdaHaOfheaOcefhOaQaeaKGgHcdtfgAydbgecu9hmbkkaAaYBdbaYhekaLa8FfaeBdbaYcefgYal9hmbkcbhea8EhHinaHaeBdbaHclfhHalaecefge9hmbkcbheaLhHa8EhOindnaeaHydbgCSmbaOa8EaCcdtfgCydbBdbaCaeBdbkaHclfhHaOclfhOalaecefge9hmbkkcbhaaQcbyd1:jjjbH:bjjjbbasasyd2cufBd2alcbyd:m:jjjbHjjjjbbhKascxfasyd2gecdtfaKBdbasaecefBd2a5cbyd:m:jjjbHjjjjbbheascxfasyd2gHcdtfaeBdbasaHcefBd2a5cbyd:m:jjjbHjjjjbbhHascxfasyd2gOcdtfaHBdbasaOcefBd2aecFea3z:ljjjbhhaHcFea3z:ljjjbhgdnalTmbaEcwfh8Jindna8AaagOcefgacdtfydbgCa8AaOcdtgefydbgHSmbaCaH9Rh8FaEaHcitfh3agaefh8KahaefhYcbhAindndna3aAcitfydbgQaO9hmbaYaOBdba8KaOBdbxekdna8AaQcdtg8LfgeclfydbgHaeydbgeSmbaEaecitgCfydbaOSmeaHae9Rh8Maecu7aHfhXa8JaCfhHcbheinaXaeSmeaecefheaHydbhCaHcwfhHaCaO9hmbkaea8M6mekaga8LfgeaOaQaeydbcuSEBdbaYaQaOaYydbcuSEBdbkaAcefgAa8F9hmbkkaaal9hmbkaLhHa8EhOaghCahhAcbheindndnaeaHydbgQ9hmbdnaeaOydbgQ9hmbaAydbhQdnaCydbgXcu9hmbaQcu9hmbaKaefcb86bbxikaKaefhYdnaeaXSmbaeaQSmbaYce86bbxikaYcl86bbxdkdnaea8EaQcdtgXfydb9hmbdnaCydbgYcuSmbaeaYSmbaAydbg8FcuSmbaea8FSmbagaXfydbg3cuSmba3aQSmbahaXfydbgXcuSmbaXaQSmbdnaLaYcdtfydbgQaLaXcdtfydb9hmbaQaLa8FcdtfydbgXSmbaXaLa3cdtfydb9hmbaKaefcd86bbxlkaKaefcl86bbxikaKaefcl86bbxdkaKaefcl86bbxekaKaefaKaQfRbb86bbkaHclfhHaOclfhOaCclfhCaAclfhAalaecefge9hmbkdnaqTmbdndnazTmbazheaLhHalhOindnaqaeydbfRbbTmbaKaHydbfcl86bbkaeclfheaHclfhHaOcufgOmbxdkkaLhealhHindnaqRbbTmbaKaeydbfcl86bbkaqcefhqaeclfheaHcufgHmbkkaLhealhOaKhHindnaKaeydbfRbbcl9hmbaHcl86bbkaeclfheaHcefhHaOcufgOmbkkamceGTmbaKhealhHindnaeRbbce9hmbaecl86bbkaecefheaHcufgHmbkkcualcx2alc;v:Q;v:Qe0Ecbyd:m:jjjbHjjjjbbhaascxfasyd2gecdtfaaBdbasaecefBd2aaaialavazz:djjjbh8NdndnaDmbcbhycbh8Jxekcbh8JawhecbhHindnaeIdbJbbbb9ETmbasc;Wbfa8JcdtfaHBdba8Jcefh8JkaeclfheaDaHcefgH9hmbkcua8Jal2gecdtaecFFFFi0Ecbyd:m:jjjbHjjjjbbhyascxfasyd2gecdtfayBdbasaecefBd2alTmba8JTmbarcd4hYdnazTmba8Jcdth8FcbhQayhXinaoazaQcdtfydbaY2cdtfhAasc;WbfheaXhHa8JhOinaHaAaeydbcdtgCfIdbawaCfIdbNUdbaeclfheaHclfhHaOcufgOmbkaXa8FfhXaQcefgQal9hmbxdkka8Jcdth8FcbhQayhXinaoaQaY2cdtfhAasc;WbfheaXhHa8JhOinaHaAaeydbcdtgCfIdbawaCfIdbNUdbaeclfheaHclfhHaOcufgOmbkaXa8FfhXaQcefgQal9hmbkkcualc8S2gHalc;D;O;f8U0EgCcbyd:m:jjjbHjjjjbbheascxfasyd2gOcdtfaeBdbasaOcefBd2aecbaHz:ljjjbhqdndndndna8JTmbaCcbyd:m:jjjbHjjjjbbhvascxfasyd2gecdtfavBdbcehOasaecefBd2avcbaHz:ljjjb8Acua8Jal2gecltgHaecFFFFb0Ecbyd:m:jjjbHjjjjbbhrascxfasyd2gecdtfarBdbasaecefBd2arcbaHz:ljjjb8AadmexikcbhvadTmecbhrkcbhAabhHindnaaaHclfydbgQcx2fgeIdbaaaHydbgXcx2fgOIdbg8P:tgIaaaHcwfydbgYcx2fgCIdlaOIdlg8R:tg8SNaCIdba8P:tgRaeIdla8R:tg8UN:tg8Va8VNa8UaCIdwaOIdwg8W:tg8XNa8SaeIdwa8W:tg8UN:tg8Sa8SNa8UaRNa8XaIN:tgIaINMM:rgRJbbbb9ETmba8VaR:vh8VaIaR:vhIa8SaR:vh8SkaqaLaXcdtfydbc8S2fgea8SaR:rgRa8SNNg8UaeIdbMUdbaeaIaRaINg8YNg8XaeIdlMUdlaea8VaRa8VNg8ZNg80aeIdwMUdwaea8Ya8SNg8YaeIdxMUdxaea8Za8SNg81aeIdzMUdzaea8ZaINg8ZaeIdCMUdCaea8SaRa8Va8WNa8Sa8PNa8RaINMM:mg8RNg8PNg8SaeIdKMUdKaeaIa8PNgIaeId3MUd3aea8Va8PNg8VaeIdaMUdaaea8Pa8RNg8PaeId8KMUd8KaeaRaeIdyMUdyaqaLaQcdtfydbc8S2fgea8UaeIdbMUdbaea8XaeIdlMUdlaea80aeIdwMUdwaea8YaeIdxMUdxaea81aeIdzMUdzaea8ZaeIdCMUdCaea8SaeIdKMUdKaeaIaeId3MUd3aea8VaeIdaMUdaaea8PaeId8KMUd8KaeaRaeIdyMUdyaqaLaYcdtfydbc8S2fgea8UaeIdbMUdbaea8XaeIdlMUdlaea80aeIdwMUdwaea8YaeIdxMUdxaea81aeIdzMUdzaea8ZaeIdCMUdCaea8SaeIdKMUdKaeaIaeId3MUd3aea8VaeIdaMUdaaea8PaeId8KMUd8KaeaRaeIdyMUdyaHcxfhHaAcifgAad6mbkcbh8FabhXinaba8FcdtfhQcbhHinaKaQaHc;a1jjbfydbcdtfydbgOfRbbhedndnaKaXaHfydbgCfRbbgAc99fcFeGcpe0mbaec99fcFeGc;:e6mekdnaAcufcFeGce0mbahaCcdtfydbaO9hmekdnaecufcFeGce0mbagaOcdtfydbaC9hmekdnaAcv2aefc:G1jjbfRbbTmbaLaOcdtfydbaLaCcdtfydb0mekJbbacJbbacJbbjZaecFeGceSEaAceSEh8ZdnaaaQaHc;e1jjbfydbcdtfydbcx2fgeIdwaaaCcx2fgAIdwg8R:tg8VaaaOcx2fgYIdwa8R:tg8Sa8SNaYIdbaAIdbg8W:tgIaINaYIdlaAIdlg8U:tgRaRNMMg8PNa8Va8SNaeIdba8W:tg80aINaRaeIdla8U:tg8YNMMg8Xa8SN:tg8Va8VNa80a8PNa8XaIN:tg8Sa8SNa8Ya8PNa8XaRN:tgIaINMM:rgRJbbbb9ETmba8VaR:vh8VaIaR:vhIa8SaR:vh8SkaqaLaCcdtfydbc8S2fgea8Sa8Za8P:rNgRa8SNNg8XaeIdbMUdbaeaIaRaINg8ZNg80aeIdlMUdlaea8VaRa8VNg8PNg8YaeIdwMUdwaea8Za8SNg8ZaeIdxMUdxaea8Pa8SNg81aeIdzMUdzaea8PaINgBaeIdCMUdCaea8SaRa8Va8RNa8Sa8WNa8UaINMM:mg8RNg8PNg8SaeIdKMUdKaeaIa8PNgIaeId3MUd3aea8Va8PNg8VaeIdaMUdaaea8Pa8RNg8PaeId8KMUd8KaeaRaeIdyMUdyaqaLaOcdtfydbc8S2fgea8XaeIdbMUdbaea80aeIdlMUdlaea8YaeIdwMUdwaea8ZaeIdxMUdxaea81aeIdzMUdzaeaBaeIdCMUdCaea8SaeIdKMUdKaeaIaeId3MUd3aea8VaeIdaMUdaaea8PaeId8KMUd8KaeaRaeIdyMUdykaHclfgHcx9hmbkaXcxfhXa8Fcifg8Fad6mbkdna8JTmbcbhXinJbbbbh8WaaabaXcdtfgeclfydbgYcx2fgHIdwaaaeydbg8Fcx2fgOIdwg8Y:tgIaINaHIdbaOIdbg81:tg8Va8VNaHIdlaOIdlgB:tgRaRNMMg8Zaaaecwfydbg3cx2fgeIdwa8Y:tg8PNaIaIa8PNa8VaeIdba81:tg8RNaRaeIdlaB:tg8UNMMg8SN:tJbbbbJbbjZa8Za8Pa8PNa8Ra8RNa8Ua8UNMMg80Na8Sa8SN:tg8X:va8XJbbbb9BEg8XNh83a80aINa8Pa8SN:ta8XNhUa8Za8UNaRa8SN:ta8XNh85a80aRNa8Ua8SN:ta8XNh86a8Za8RNa8Va8SN:ta8XNh87a80a8VNa8Ra8SN:ta8XNh88a8Va8UNa8RaRN:tg8Sa8SNaRa8PNa8UaIN:tg8Sa8SNaIa8RNa8Pa8VN:tg8Sa8SNMM:rJbbbZNh8Saya8Fa8J2gwcdtfhHaya3a8J2g8LcdtfhOayaYa8J2gicdtfhCa8Y:mh89aB:mh8:a81:mhZcbhAa8JhQJbbbbh8UJbbbbh8XJbbbbh8ZJbbbbh80Jbbbbh8YJbbbbh81JbbbbhBJbbbbhnJbbbbhcinasc;WbfaAfgecwfa8SaUaCIdbaHIdbg8P:tgRNa83aOIdba8P:tg8RNMgINUdbaeclfa8Sa86aRNa85a8RNMg8VNUdbaea8Sa88aRNa87a8RNMgRNUdbaecxfa8Sa89aINa8:a8VNa8PaZaRNMMMg8PNUdba8SaIa8VNNa80Mh80a8SaIaRNNa8YMh8Ya8Sa8VaRNNa81Mh81a8Sa8Pa8PNNa8WMh8Wa8SaIa8PNNa8UMh8Ua8Sa8Va8PNNa8XMh8Xa8SaRa8PNNa8ZMh8Za8SaIaINNaBMhBa8Sa8Va8VNNanMhna8SaRaRNNacMhcaHclfhHaCclfhCaOclfhOaAczfhAaQcufgQmbkava8Fc8S2fgeacaeIdbMUdbaeanaeIdlMUdlaeaBaeIdwMUdwaea81aeIdxMUdxaea8YaeIdzMUdzaea80aeIdCMUdCaea8ZaeIdKMUdKaea8XaeId3MUd3aea8UaeIdaMUdaaea8WaeId8KMUd8Kaea8SaeIdyMUdyavaYc8S2fgeacaeIdbMUdbaeanaeIdlMUdlaeaBaeIdwMUdwaea81aeIdxMUdxaea8YaeIdzMUdzaea80aeIdCMUdCaea8ZaeIdKMUdKaea8XaeId3MUd3aea8UaeIdaMUdaaea8WaeId8KMUd8Kaea8SaeIdyMUdyava3c8S2fgeacaeIdbMUdbaeanaeIdlMUdlaeaBaeIdwMUdwaea81aeIdxMUdxaea8YaeIdzMUdzaea80aeIdCMUdCaea8ZaeIdKMUdKaea8XaeId3MUd3aea8UaeIdaMUdaaea8WaeId8KMUd8Kaea8SaeIdyMUdyarawcltfhQcbhHa8JhCinaQaHfgeasc;WbfaHfgOIdbaeIdbMUdbaeclfgAaOclfIdbaAIdbMUdbaecwfgAaOcwfIdbaAIdbMUdbaecxfgeaOcxfIdbaeIdbMUdbaHczfhHaCcufgCmbkaraicltfhQcbhHa8JhCinaQaHfgeasc;WbfaHfgOIdbaeIdbMUdbaeclfgAaOclfIdbaAIdbMUdbaecwfgAaOcwfIdbaAIdbMUdbaecxfgeaOcxfIdbaeIdbMUdbaHczfhHaCcufgCmbkara8LcltfhQcbhHa8JhCinaQaHfgeasc;WbfaHfgOIdbaeIdbMUdbaeclfgAaOclfIdbaAIdbMUdbaecwfgAaOcwfIdbaAIdbMUdbaecxfgeaOcxfIdbaeIdbMUdbaHczfhHaCcufgCmbkaXcifgXad6mbkkcbhOxekcehOcbhrkcbh3dndnamcwGg9cmbJbbbbh8UcbhJcbhocbhCxekcbhea5cbyd:m:jjjbHjjjjbbhCascxfasyd2gHcdtfaCBdbasaHcefBd2dnalTmbaChHinaHaeBdbaHclfhHalaecefge9hmbkkdnaOmbcbh8Finaba8FcdtfhYcbhXinaLaYaXcdtgec;a1jjbfydbcdtfydbcdtfydbhHdnaCaLaYaefydbcdtfydbgOcdtfgAydbgeaOSmbinaAaCaegOcdtfgQydbgeBdbaQhAaOae9hmbkkdnaCaHcdtfgAydbgeaHSmbinaAaCaegHcdtfgQydbgeBdbaQhAaHae9hmbkkdnaOaHSmbaCaOaHaOaH0EcdtfaOaHaOaH6EBdbkaXcefgXci9hmbka8Fcifg8Fad6mbkkcbhJdnalTmbcbhQindnaLaQcdtgefydbaQ9hmbaQhHdnaCaefgXydbgeaQSmbaXhOinaOaCaegHcdtfgAydbgeBdbaAhOaHae9hmbkkaXaHBdbkaQcefgQal9hmbkcbheaLhOaChHcbhJindndnaeaOydbgA9hmbdnaeaHydbgA9hmbaHaJBdbaJcefhJxdkaHaCaAcdtfydbBdbxekaHaCaAcdtfydbBdbkaOclfhOaHclfhHalaecefge9hmbkkcuaJcltgeaJcjjjjiGEcbyd:m:jjjbHjjjjbbhoascxfasyd2gHcdtfaoBdbasaHcefBd2aocbaez:ljjjbhAdnalTmbaChOaahealhQinaecwfIdbh8SaeclfIdbhIaAaOydbcltfgHaeIdbaHIdbMUdbaHclfgXaIaXIdbMUdbaHcwfgXa8SaXIdbMUdbaHcxfgHaHIdbJbbjZMUdbaOclfhOaecxfheaQcufgQmbkkdnaJTmbaAheaJhHinaecxfgOIdbh8SaOcbBdbaeaeIdbJbbbbJbbjZa8S:va8SJbbbb9BEg8SNUdbaeclfgOa8SaOIdbNUdbaecwfgOa8SaOIdbNUdbaeczfheaHcufgHmbkkdnalTmbaChOaahealhQinaAaOydbcltfgHcxfgXaecwfIdbaHcwfIdb:tg8Sa8SNaeIdbaHIdb:tg8Sa8SNaeclfIdbaHclfIdb:tg8Sa8SNMMg8SaXIdbgIaIa8S9DEUdbaOclfhOaecxfheaQcufgQmbkkdnaJmbcbhJJFFuuh8UxekaAcxfheaAhHaJhOinaHaeIdbUdbaeczfheaHclfhHaOcufgOmbkJFFuuh8UaAheaJhHinaeIdbg8Sa8Ua8Ua8S9EEh8UaeclfheaHcufgHmbkkasydlh9ednalTmba9eclfhea9eydbhAaKhHalhQcbhOincbaeydbgXaA9RaHRbbcpeGEaOfhOaHcefhHaeclfheaXhAaQcufgQmbkaOce4h3kcuada39RcifgTcx2aTc;v:Q;v:Qe0Ecbyd:m:jjjbHjjjjbbhDascxfasyd2gecdtfaDBdbasaecefBd2cuaTcdtaTcFFFFi0Ecbyd:m:jjjbHjjjjbbhSascxfasyd2gecdtfaSBdbasaecefBd2a5cbyd:m:jjjbHjjjjbbh8Mascxfasyd2gecdtfa8MBdbasaecefBd2alcbyd:m:jjjbHjjjjbbh9hascxfasyd2gecdtfa9hBdbasaecefBd2axaxNa8NJbbjZamclGEg83a83N:vhcJbbbbhndnadak9nmbdnaTci6mba8Jclth9iaDcwfh6JbbbbhBJbbbbhninasclfabadalaLz:cjjjbabh3cbhEcbh5inaba5cdtfhwcbheindnaLa3aefydbgOcdtg8FfydbgQaLawaec;q1jjbfydbcdtfydbgHcdtg8LfydbgXSmbaKaHfRbbgYcv2aKaOfRbbgAfc;G1jjbfRbbg8AaAcv2aYfgic;G1jjbfRbbg8KVcFeGTmbdnaXaQ9nmbaic:G1jjbfRbbcFeGmekaAcufhQdnaAaY9hmbaQcFeGce0mbaha8FfydbaH9hmekdndnaAclSmbaYcl9hmekdnaQcFeGce0mbaha8FfydbaH9hmdkaYcufcFeGce0mbaga8LfydbaO9hmekaDaEcx2fgAaHaOa8KcFeGgQEBdlaAaOaHaQEBdbaAaQa8AGcb9hBdwaEcefhEkaeclfgecx9hmbkdna5cifg5ad9pmba3cxfh3aEcifaT9nmekkaETmdcbhYinaqaLaDaYcx2fgAydbgQcdtg3fydbc8S2fgeIdwaaaAydlgXcx2fgHIdwg8VNaeIdzaHIdbgRNaeIdaMg8Sa8SMMa8VNaeIdlaHIdlg8PNaeIdCa8VNaeId3Mg8Sa8SMMa8PNaeIdbaRNaeIdxa8PNaeIdKMg8Sa8SMMaRNaeId8KMMM:lh8SJbbbbJbbjZaeIdygI:vaIJbbbb9BEhIdndnaAydwg8FmbJFFuuh8XxekJbbbbJbbjZaqaLaXcdtfydbc8S2fgeIdyg8R:va8RJbbbb9BEaeIdwaaaQcx2fgHIdwg8RNaeIdzaHIdbg8WNaeIdaMg8Xa8XMMa8RNaeIdlaHIdlg8XNaeIdCa8RNaeId3Mg8Ra8RMMa8XNaeIdba8WNaeIdxa8XNaeIdKMg8Ra8RMMa8WNaeId8KMMM:lNh8XkaIa8SNh8Zdna8JTmbavaQc8S2fgOIdwa8VNaOIdzaRNaOIdaMg8Sa8SMMa8VNaOIdla8PNaOIdCa8VNaOId3Mg8Sa8SMMa8PNaOIdbaRNaOIdxa8PNaOIdKMg8Sa8SMMaRNaOId8KMMMh8SayaXa8J2gwcdtfhHaraQa8J2g8LcltfheaOIdyh8Ra8JhOinaHIdbgIaIa8RNaecxfIdba8VaecwfIdbNaRaeIdbNa8PaeclfIdbNMMMgIaIM:tNa8SMh8SaHclfhHaeczfheaOcufgOmbkdndna8FmbJbbbbhIxekavaXc8S2fgOIdwaaaQcx2fgeIdwgRNaOIdzaeIdbg8PNaOIdaMgIaIMMaRNaOIdlaeIdlg8RNaOIdCaRNaOId3MgIaIMMa8RNaOIdba8PNaOIdxa8RNaOIdKMgIaIMMa8PNaOId8KMMMhIaya8LcdtfhHarawcltfheaOIdyh8Wa8JhOinaHIdbg8Va8Va8WNaecxfIdbaRaecwfIdbNa8PaeIdbNa8RaeclfIdbNMMMg8Va8VM:tNaIMhIaHclfhHaeczfheaOcufgOmbkaI:lhIka8Za8S:lMh8Za8XaIMh8XaKaQfRbbcd9hmbdnagahaha3fydbaXSEa8Ea3fydbgwcdtfydbg3cu9hmba8EaXcdtfydbh3kavawc8S2fgOIdwaaa3cx2fgeIdwg8VNaOIdzaeIdbgRNaOIdaMg8Sa8SMMa8VNaOIdlaeIdlg8PNaOIdCa8VNaOId3Mg8Sa8SMMa8PNaOIdbaRNaOIdxa8PNaOIdKMg8Sa8SMMaRNaOId8KMMMh8Saya3a8J2g8LcdtfhHarawa8J2gicltfheaOIdyh8Ra8JhOinaHIdbgIaIa8RNaecxfIdba8VaecwfIdbNaRaeIdbNa8PaeclfIdbNMMMgIaIM:tNa8SMh8SaHclfhHaeczfheaOcufgOmbkdndna8FmbJbbbbhIxekava3c8S2fgOIdwaaawcx2fgeIdwgRNaOIdzaeIdbg8PNaOIdaMgIaIMMaRNaOIdlaeIdlg8RNaOIdCaRNaOId3MgIaIMMa8RNaOIdba8PNaOIdxa8RNaOIdKMgIaIMMa8PNaOId8KMMMhIayaicdtfhHara8LcltfheaOIdyh8Wa8JhOinaHIdbg8Va8Va8WNaecxfIdbaRaecwfIdbNa8PaeIdbNa8RaeclfIdbNMMMg8Va8VM:tNaIMhIaHclfhHaeczfheaOcufgOmbkaI:lhIka8Za8S:lMh8Za8XaIMh8XkaAa8Za8Xa8Za8X9FgeEUdwaAaXaQaea8FTVgeEBdlaAaQaXaeEBdbaYcefgYaE9hmbkasc;Wbfcbcj;qbz:ljjjb8Aa6heaEhHinasc;WbfaeydbcA4cF8FGgOcFAaOcFA6EcdtfgOaOydbcefBdbaecxfheaHcufgHmbkcbhecbhHinasc;WbfaefgOydbhAaOaHBdbaAaHfhHaeclfgecj;qb9hmbkcbhea6hHinasc;WbfaHydbcA4cF8FGgOcFAaOcFA6EcdtfgOaOydbgOcefBdbaSaOcdtfaeBdbaHcxfhHaEaecefge9hmbkadak9RgOci9Uh9kdnalTmbcbhea8MhHinaHaeBdbaHclfhHalaecefge9hmbkkcbh0a9hcbalz:ljjjbh5aOcO9Uh9ma9kce4h9nasydwh9ocbh8Kcbh8AdninaDaSa8Acdtfydbcx2fgiIdwg8Sac9Emea8Ka9k9pmeJFFuuhIdna9naE9pmbaDaSa9ncdtfydbcx2fIdwJbb;aZNhIkdna8SaI9ETmba8San9ETmba8Ka9m0mdkdna5aLaiydlgwcdtg9pfydbgAfg9qRbba5aLaiydbg3cdtg9rfydbgefg9sRbbVmbaKa3fRbbh9tdna9eaecdtfgHclfydbgOaHydbgHSmbaOaH9RhQaaaAcx2fhYaaaecx2fh8Fa9oaHcitfhecbhHceh8Ldnindna8MaeydbcdtfydbgOaASmba8MaeclfydbcdtfydbgXaASmbaOaXSmbaaaXcx2fgXIdbaaaOcx2fgOIdbg8V:tg8Sa8FIdlaOIdlgR:tg8WNa8FIdba8V:tg8XaXIdlaR:tgIN:tg8Pa8SaYIdlaR:tg8ZNaYIdba8V:tg80aIN:tgRNaIa8FIdwaOIdwg8R:tg8YNa8WaXIdwa8R:tg8VN:tg8WaIaYIdwa8R:tg81Na8Za8VN:tgINa8Va8XNa8Ya8SN:tg8Ra8Va80Na81a8SN:tg8SNMMa8Pa8PNa8Wa8WNa8Ra8RNMMaRaRNaIaINa8Sa8SNMMN:rJbbj8:N9FmdkaecwfheaHcefgHaQ6h8LaQaH9hmbkka8LceGTmba9ncefh9nxekdndndndna9tc9:fPdebdka3heina8MaecdtgefawBdba8Eaefydbgea39hmbxikkdnagahaha9rfydbawSEa8Ea9rfydbg3cdtfydbgecu9hmba8Ea9pfydbheka8Ma9rfawBdbaehwka8Ma3cdtfawBdbka9sce86bba9qce86bbaiIdwg8Sanana8S9DEhna0cefh0cecda9tceSEa8Kfh8Kka8Acefg8AaE9hmbkka0TmddnalTmbcbhXcbh8Findna8Ma8FcdtgefydbgOa8FSmbaLaOcdtfydbh3dna8FaLaefydb9hgwmbaqa3c8S2fgeaqa8Fc8S2fgHIdbaeIdbMUdbaeaHIdlaeIdlMUdlaeaHIdwaeIdwMUdwaeaHIdxaeIdxMUdxaeaHIdzaeIdzMUdzaeaHIdCaeIdCMUdCaeaHIdKaeIdKMUdKaeaHId3aeId3MUd3aeaHIdaaeIdaMUdaaeaHId8KaeId8KMUd8KaeaHIdyaeIdyMUdyka8JTmbavaOc8S2fgeava8Fc8S2g8LfgHIdbaeIdbMUdbaeaHIdlaeIdlMUdlaeaHIdwaeIdwMUdwaeaHIdxaeIdxMUdxaeaHIdzaeIdzMUdzaeaHIdCaeIdCMUdCaeaHIdKaeIdKMUdKaeaHId3aeId3MUd3aeaHIdaaeIdaMUdaaeaHId8KaeId8KMUd8KaeaHIdyaeIdyMUdya9iaO2hYarhHa8JhAinaHaYfgeaHaXfgOIdbaeIdbMUdbaeclfgQaOclfIdbaQIdbMUdbaecwfgQaOcwfIdbaQIdbMUdbaecxfgeaOcxfIdbaeIdbMUdbaHczfhHaAcufgAmbkawmbJbbbbJbbjZaqa8LfgeIdyg8S:va8SJbbbb9BEaeIdwaaa3cx2fgHIdwg8SNaeIdzaHIdbgINaeIdaMg8Va8VMMa8SNaeIdlaHIdlg8VNaeIdCa8SNaeId3Mg8Sa8SMMa8VNaeIdbaINaeIdxa8VNaeIdKMg8Sa8SMMaINaeId8KMMM:lNg8SaBaBa8S9DEhBkaXa9ifhXa8Fcefg8Fal9hmbkcbhHahheindnaeydbgOcuSmbdnaHa8MaOcdtgAfydbgO9hmbcuhOahaAfydbgAcuSmba8MaAcdtfydbhOkaeaOBdbkaeclfhealaHcefgH9hmbkcbhHagheindnaeydbgOcuSmbdnaHa8MaOcdtgAfydbgO9hmbcuhOagaAfydbgAcuSmba8MaAcdtfydbhOkaeaOBdbkaeclfhealaHcefgH9hmbkkaBana8JEhBcbhAabhecbhQindna8MaeydbcdtfydbgHa8MaeclfydbcdtfydbgOSmbaHa8MaecwfydbcdtfydbgXSmbaOaXSmbabaAcdtfgYaHBdbaYcwfaXBdbaYclfaOBdbaAcifhAkaecxfheaQcifgQad6mbkdndna9cTmbaAak9nmba8UaB9FTmbcbhdabhecbhHindnaoaCaeydbgOcdtfydbcdtfIdbaB9ETmbabadcdtfgQaOBdbaQclfaeclfydbBdbaQcwfaecwfydbBdbadcifhdkaecxfheaHcifgHaA6mbkJFFuuh8UaJTmeaoheaJhHJFFuuh8SinaeIdbgIa8Sa8SaI9EEg8Va8SaIaB9EgOEh8Sa8Va8UaOEh8UaeclfheaHcufgHmbxdkkaAhdkadak0mbxdkkasclfabadalaLz:cjjjbkdndnadak0mbadhOxekdna9cmbadhOxekdna8Uac9FmbadhOxekina8UJbb;aZNg8Saca8Sac9DEh8VJbbbbh8SdnaJTmbaoheaJhHinaeIdbgIa8SaIa8V9FEa8SaIa8S9EEh8SaeclfheaHcufgHmbkkcbhOabhecbhHindnaoaCaeydbgAcdtfydbcdtfIdba8V9ETmbabaOcdtfgQaABdbaQclfaeclfydbBdbaQcwfaecwfydbBdbaOcifhOkaecxfheaHcifgHad6mbkJFFuuh8UdnaJTmbaoheaJhHJFFuuhIinaeIdbgRaIaIaR9EEg8PaIaRa8V9EgAEhIa8Pa8UaAEh8UaeclfheaHcufgHmbkkdnaOad9hmbadhOxdka8Sanana8S9DEhnaOak9nmeaOhda8Uac9FmbkkdnamcjjjjlGTmbazmbaOTmbcbhLabheinaKaeydbgAfRbbc3thXaecwfgYydbhHdndnahaAcdtg3fydbaeclfg8FydbgCSmbcbhQagaCcdtfydbaA9hmekcjjjj94hQkaeaXaQVaAVBdbaKaCfRbbc3thXdndnahaCcdtfydbaHSmbcbhQagaHcdtfydbaC9hmekcjjjj94hQka8FaXaQVaCVBdbaKaHfRbbc3thQdndnahaHcdtfydbaASmbcbhCaga3fydbaH9hmekcjjjj94hCkaYaQaCVaHVBdbaecxfheaLcifgLaO6mbkkdnazTmbaOTmbaOheinabazabydbcdtfydbBdbabclfhbaecufgembkkdnaPTmbaPa83an:rNUdbkasyd2gecdtascxffc98fhHdninaeTmeaHydbcbyd1:jjjbH:bjjjbbaHc98fhHaecufhexbkkasc;W;qbf8KjjjjbaOk;Yieouabydlhvabydbclfcbaicdtz:ljjjbhoadci9UhrdnadTmbdnalTmbaehwadhDinaoalawydbcdtfydbcdtfgqaqydbcefBdbawclfhwaDcufgDmbxdkkaehwadhDinaoawydbcdtfgqaqydbcefBdbawclfhwaDcufgDmbkkdnaiTmbcbhDaohwinawydbhqawaDBdbawclfhwaqaDfhDaicufgimbkkdnadci6mbinaecwfydbhwaeclfydbhDaeydbhidnalTmbalawcdtfydbhwalaDcdtfydbhDalaicdtfydbhikavaoaicdtfgqydbcitfaDBdbavaqydbcitfawBdlaqaqydbcefBdbavaoaDcdtfgqydbcitfawBdbavaqydbcitfaiBdlaqaqydbcefBdbavaoawcdtfgwydbcitfaiBdbavawydbcitfaDBdlawawydbcefBdbaecxfhearcufgrmbkkabydbcbBdbk;Qodvuv998Jjjjjbca9Rgvczfcwfcbyd11jjbBdbavcb8Pdj1jjb83izavcwfcbydN1jjbBdbavcb8Pd:m1jjb83ibdnadTmbaicd4hodnabmbdnalTmbcbhrinaealarcdtfydbao2cdtfhwcbhiinavczfaifgDawaifIdbgqaDIdbgkakaq9EEUdbavaifgDaqaDIdbgkakaq9DEUdbaiclfgicx9hmbkarcefgrad9hmbxikkaocdthrcbhwincbhiinavczfaifgDaeaifIdbgqaDIdbgkakaq9EEUdbavaifgDaqaDIdbgkakaq9DEUdbaiclfgicx9hmbkaearfheawcefgwad9hmbxdkkdnalTmbcbhrinabarcx2fgiaealarcdtfydbao2cdtfgwIdbUdbaiawIdlUdlaiawIdwUdwcbhiinavczfaifgDawaifIdbgqaDIdbgkakaq9EEUdbavaifgDaqaDIdbgkakaq9DEUdbaiclfgicx9hmbkarcefgrad9hmbxdkkaocdthlcbhraehwinabarcx2fgiaearao2cdtfgDIdbUdbaiaDIdlUdlaiaDIdwUdwcbhiinavczfaifgDawaifIdbgqaDIdbgkakaq9EEUdbavaifgDaqaDIdbgkakaq9DEUdbaiclfgicx9hmbkawalfhwarcefgrad9hmbkkJbbbbavIdbavIdzgk:tgqaqJbbbb9DEgqavIdlavIdCgx:tgmamaq9DEgqavIdwavIdKgm:tgPaPaq9DEhPdnabTmbadTmbJbbbbJbbjZaP:vaPJbbbb9BEhqinabaqabIdbak:tNUdbabclfgvaqavIdbax:tNUdbabcwfgvaqavIdbam:tNUdbabcxfhbadcufgdmbkkaPk8MbabaeadaialavcbcbcbcbcbaoarawaDz:bjjjbk8MbabaeadaialavaoarawaDaqakaxamaPz:bjjjbk:DCoDud99rue99iul998Jjjjjbc;Wb9Rgw8KjjjjbdndnarmbcbhDxekawcxfcbc;Kbz:ljjjb8Aawcuadcx2adc;v:Q;v:Qe0Ecbyd:m:jjjbHjjjjbbgqBdxawceBd2aqaeadaicbz:djjjb8AawcuadcdtadcFFFFi0Egkcbyd:m:jjjbHjjjjbbgxBdzawcdBd2adcd4adfhmceheinaegicetheaiam6mbkcbhPawcuaicdtgsaicFFFFi0Ecbyd:m:jjjbHjjjjbbgzBdCawciBd2dndnar:ZgH:rJbbbZMgO:lJbbb9p9DTmbaO:Ohexekcjjjj94hekaicufhAc:bwhmcbhCadhXcbhQinaChLaeamgKcufaeaK9iEaPgDcefaeaD9kEhYdndnadTmbaYcuf:YhOaqhiaxheadhmindndnaiIdbaONJbbbZMg8A:lJbbb9p9DTmba8A:OhCxekcjjjj94hCkaCcCthCdndnaiclfIdbaONJbbbZMg8A:lJbbb9p9DTmba8A:OhExekcjjjj94hEkaEcqtaCVhCdndnaicwfIdbaONJbbbZMg8A:lJbbb9p9DTmba8A:OhExekcjjjj94hEkaeaCaEVBdbaicxfhiaeclfheamcufgmmbkazcFeasz:ljjjbh3cbh5cbhPindna3axaPcdtfydbgCcm4aC7c:v;t;h;Ev2gics4ai7aAGgmcdtfgEydbgecuSmbaeaCSmbcehiina3amaifaAGgmcdtfgEydbgecuSmeaicefhiaeaC9hmbkkaEaCBdba5aecuSfh5aPcefgPad9hmbxdkkazcFeasz:ljjjb8Acbh5kaDaYa5ar0giEhPaLa5aiEhCdna5arSmbaYaKaiEgmaP9Rcd9imbdndnaQcl0mbdnaX:ZgOaL:Zg8A:taY:Yg8EaD:Y:tg8Fa8EaK:Y:tgaa5:ZghaH:tNNNaOaH:taaNa8Aah:tNa8AaH:ta8FNahaO:tNM:va8EMJbbbZMgO:lJbbb9p9DTmbaO:Ohexdkcjjjj94hexekaPamfcd9Theka5aXaiEhXaQcefgQcs9hmekkdndnaCmbcihicbhDxekcbhiawakcbyd:m:jjjbHjjjjbbg5BdKawclBd2aPcuf:Yh8AdndnadTmbaqhiaxheadhmindndnaiIdba8ANJbbbZMgO:lJbbb9p9DTmbaO:OhCxekcjjjj94hCkaCcCthCdndnaiclfIdba8ANJbbbZMgO:lJbbb9p9DTmbaO:OhExekcjjjj94hEkaEcqtaCVhCdndnaicwfIdba8ANJbbbZMgO:lJbbb9p9DTmbaO:OhExekcjjjj94hEkaeaCaEVBdbaicxfhiaeclfheamcufgmmbkazcFeasz:ljjjbh3cbhDcbhYindndndna3axaYcdtgKfydbgCcm4aC7c:v;t;h;Ev2gics4ai7aAGgmcdtfgEydbgecuSmbcehiinaxaecdtgefydbaCSmdamaifheaicefhia3aeaAGgmcdtfgEydbgecu9hmbkkaEaYBdbaDhiaDcefhDxeka5aefydbhika5aKfaiBdbaYcefgYad9hmbkcuaDc32giaDc;j:KM;jb0EhexekazcFeasz:ljjjb8AcbhDcbhekawaecbyd:m:jjjbHjjjjbbgeBd3awcvBd2aecbaiz:ljjjbhEavcd4hKdnadTmbdnalTmbaKcdth3a5hCaqhealhmadhAinaEaCydbc32fgiaeIdbaiIdbMUdbaiaeclfIdbaiIdlMUdlaiaecwfIdbaiIdwMUdwaiamIdbaiIdxMUdxaiamclfIdbaiIdzMUdzaiamcwfIdbaiIdCMUdCaiaiIdKJbbjZMUdKaCclfhCaecxfheama3fhmaAcufgAmbxdkka5hmaqheadhCinaEamydbc32fgiaeIdbaiIdbMUdbaiaeclfIdbaiIdlMUdlaiaecwfIdbaiIdwMUdwaiaiIdxJbbbbMUdxaiaiIdzJbbbbMUdzaiaiIdCJbbbbMUdCaiaiIdKJbbjZMUdKamclfhmaecxfheaCcufgCmbkkdnaDTmbaEhiaDheinaiaiIdbJbbbbJbbjZaicKfIdbgO:vaOJbbbb9BEgONUdbaiclfgmaOamIdbNUdbaicwfgmaOamIdbNUdbaicxfgmaOamIdbNUdbaiczfgmaOamIdbNUdbaicCfgmaOamIdbNUdbaic3fhiaecufgembkkcbhCawcuaDcdtgYaDcFFFFi0Egicbyd:m:jjjbHjjjjbbgeBdaawcoBd2awaicbyd:m:jjjbHjjjjbbg3Bd8KaecFeaYz:ljjjbhxdnadTmbJbbjZJbbjZa8A:vaPceSEaoNgOaONh8AaKcdthPalheina8Aaec;81jjbalEgmIdwaEa5ydbgAc32fgiIdC:tgOaONamIdbaiIdx:tgOaONamIdlaiIdz:tgOaONMMNaqcwfIdbaiIdw:tgOaONaqIdbaiIdb:tgOaONaqclfIdbaiIdl:tgOaONMMMhOdndnaxaAcdtgifgmydbcuSmba3aifIdbaO9ETmekamaCBdba3aifaOUdbka5clfh5aqcxfhqaeaPfheadaCcefgC9hmbkkabaxaYz:kjjjb8AcrhikaicdthiinaiTmeaic98fgiawcxffydbcbyd1:jjjbH:bjjjbbxbkkawc;Wbf8KjjjjbaDk:Ydidui99ducbhi8Jjjjjbca9Rglczfcwfcbyd11jjbBdbalcb8Pdj1jjb83izalcwfcbydN1jjbBdbalcb8Pd:m1jjb83ibdndnaembJbbjFhvJbbjFhoJbbjFhrxekadcd4cdthwincbhdinalczfadfgDabadfIdbgvaDIdbgoaoav9EEUdbaladfgDavaDIdbgoaoav9DEUdbadclfgdcx9hmbkabawfhbaicefgiae9hmbkalIdwalIdK:thralIdlalIdC:thoalIdbalIdz:thvkJbbbbavavJbbbb9DEgvaoaoav9DEgvararav9DEk9DeeuabcFeaicdtz:ljjjbhlcbhbdnadTmbindnalaeydbcdtfgiydbcu9hmbaiabBdbabcefhbkaeclfheadcufgdmbkkabk9teiucbcbyd:q:jjjbgeabcifc98GfgbBd:q:jjjbdndnabZbcztgd9nmbcuhiabad9RcFFifcz4nbcuSmekaehikaik;teeeudndnaeabVciGTmbabhixekdndnadcz9pmbabhixekabhiinaiaeydbBdbaiaeydlBdlaiaeydwBdwaiaeydxBdxaeczfheaiczfhiadc9Wfgdcs0mbkkadcl6mbinaiaeydbBdbaeclfheaiclfhiadc98fgdci0mbkkdnadTmbinaiaeRbb86bbaicefhiaecefheadcufgdmbkkabk:3eedudndnabciGTmbabhixekaecFeGc:b:c:ew2hldndnadcz9pmbabhixekabhiinaialBdxaialBdwaialBdlaialBdbaiczfhiadc9Wfgdcs0mbkkadcl6mbinaialBdbaiclfhiadc98fgdci0mbkkdnadTmbinaiae86bbaicefhiadcufgdmbkkabk9teiucbcbyd:q:jjjbgeabcrfc94GfgbBd:q:jjjbdndnabZbcztgd9nmbcuhiabad9RcFFifcz4nbcuSmekaehikaik9:eiuZbhedndncbyd:q:jjjbgdaecztgi9nmbcuheadai9RcFFifcz4nbcuSmekadhekcbabae9Rcifc98Gcbyd:q:jjjbfgdBd:q:jjjbdnadZbcztge9nmbadae9RcFFifcz4nb8Akk6eiucbhidnadTmbdninabRbbglaeRbbgv9hmeaecefheabcefhbadcufgdmbxdkkalav9Rhikaikk:Iedbcjwk1eFFuuFFuuFFuuFFuFFFuFFFuFbbbbbbbbeeebeebebbeeebebbbbbebebbbbbbbbbebbbdbbbbbbbebbbebbbdbbbbbbbbbbbeeeeebebbebbebebbbeebbbbbbbbbbbbbbbbbbbbbc1Dkxebbbdbbb:GNbb",e=new Uint8Array([32,0,65,2,1,106,34,33,3,128,11,4,13,64,6,253,10,7,15,116,127,5,8,12,40,16,19,54,20,9,27,255,113,17,42,67,24,23,146,148,18,14,22,45,70,69,56,114,101,21,25,63,75,136,108,28,118,29,73,115]);if(typeof WebAssembly!="object")return{supported:!1};var t,n=WebAssembly.instantiate(a(i),{}).then(function(b){t=b.instance,t.exports.__wasm_call_ctors()});function a(b){for(var g=new Uint8Array(b.length),u=0;u<b.length;++u){var m=b.charCodeAt(u);g[u]=m>96?m-97:m>64?m-39:m+4}for(var v=0,u=0;u<b.length;++u)g[v++]=g[u]<60?e[g[u]]:(g[u]-60)*64+g[++u];return g.buffer.slice(0,v)}function r(b){if(!b)throw new Error("Assertion failed")}function s(b){return new Uint8Array(b.buffer,b.byteOffset,b.byteLength)}function o(b,g,u){var m=t.exports.sbrk,v=m(g.length*4),M=m(u*4),_=new Uint8Array(t.exports.memory.buffer),S=s(g);_.set(S,v);var w=b(M,v,g.length,u);_=new Uint8Array(t.exports.memory.buffer);var x=new Uint32Array(u);new Uint8Array(x.buffer).set(_.subarray(M,M+u*4)),S.set(_.subarray(v,v+g.length*4)),m(v-m(0));for(var y=0;y<g.length;++y)g[y]=x[g[y]];return[x,w]}function c(b){for(var g=0,u=0;u<b.length;++u){var m=b[u];g=g<m?m:g}return g}function l(b,g,u,m,v,M,_,S,w){var x=t.exports.sbrk,y=x(4),A=x(u*4),T=x(v*M),I=x(u*4),k=new Uint8Array(t.exports.memory.buffer);k.set(s(m),T),k.set(s(g),I);var E=b(A,I,u,T,v,M,_,S,w,y);k=new Uint8Array(t.exports.memory.buffer);var L=new Uint32Array(E);s(L).set(k.subarray(A,A+E*4));var F=new Float32Array(1);return s(F).set(k.subarray(y,y+4)),x(y-x(0)),[L,F[0]]}function d(b,g,u,m,v,M,_,S,w,x,y,A,T){var I=t.exports.sbrk,k=I(4),E=I(u*4),L=I(v*M),F=I(v*S),z=I(w.length*4),U=I(u*4),V=x?I(v):0,G=new Uint8Array(t.exports.memory.buffer);G.set(s(m),L),G.set(s(_),F),G.set(s(w),z),G.set(s(g),U),x&&G.set(s(x),V);var q=b(E,U,u,L,v,M,F,S,z,w.length,V,y,A,T,k);G=new Uint8Array(t.exports.memory.buffer);var te=new Uint32Array(q);s(te).set(G.subarray(E,E+q*4));var ie=new Float32Array(1);return s(ie).set(G.subarray(k,k+4)),I(k-I(0)),[te,ie[0]]}function f(b,g,u,m){var v=t.exports.sbrk,M=v(u*m),_=new Uint8Array(t.exports.memory.buffer);_.set(s(g),M);var S=b(M,u,m);return v(M-v(0)),S}function h(b,g,u,m,v,M,_,S){var w=t.exports.sbrk,x=w(S*4),y=w(u*m),A=w(u*M),T=new Uint8Array(t.exports.memory.buffer);T.set(s(g),y),v&&T.set(s(v),A);var I=b(x,y,u,m,A,M,_,S);T=new Uint8Array(t.exports.memory.buffer);var k=new Uint32Array(I);return s(k).set(T.subarray(x,x+I*4)),w(x-w(0)),k}var p={LockBorder:1,Sparse:2,ErrorAbsolute:4,Prune:8,_InternalDebug:1<<30};return{ready:n,supported:!0,compactMesh:function(b){r(b instanceof Uint32Array||b instanceof Int32Array||b instanceof Uint16Array||b instanceof Int16Array),r(b.length%3==0);var g=b.BYTES_PER_ELEMENT==4?b:new Uint32Array(b);return o(t.exports.meshopt_optimizeVertexFetchRemap,g,c(b)+1)},simplify:function(b,g,u,m,v,M){r(b instanceof Uint32Array||b instanceof Int32Array||b instanceof Uint16Array||b instanceof Int16Array),r(b.length%3==0),r(g instanceof Float32Array),r(g.length%u==0),r(u>=3),r(m>=0&&m<=b.length),r(m%3==0),r(v>=0);for(var _=0,S=0;S<(M?M.length:0);++S)r(M[S]in p),_|=p[M[S]];var w=b.BYTES_PER_ELEMENT==4?b:new Uint32Array(b),x=l(t.exports.meshopt_simplify,w,b.length,g,g.length/u,u*4,m,v,_);return x[0]=b instanceof Uint32Array?x[0]:new b.constructor(x[0]),x},simplifyWithAttributes:function(b,g,u,m,v,M,_,S,w,x){r(b instanceof Uint32Array||b instanceof Int32Array||b instanceof Uint16Array||b instanceof Int16Array),r(b.length%3==0),r(g instanceof Float32Array),r(g.length%u==0),r(u>=3),r(m instanceof Float32Array),r(m.length%v==0),r(v>=0),r(_==null||_ instanceof Uint8Array),r(_==null||_.length==g.length/u),r(S>=0&&S<=b.length),r(S%3==0),r(w>=0),r(Array.isArray(M)),r(v>=M.length),r(M.length<=32);for(var y=0;y<M.length;++y)r(M[y]>=0);for(var A=0,y=0;y<(x?x.length:0);++y)r(x[y]in p),A|=p[x[y]];var T=b.BYTES_PER_ELEMENT==4?b:new Uint32Array(b),I=d(t.exports.meshopt_simplifyWithAttributes,T,b.length,g,g.length/u,u*4,m,v*4,new Float32Array(M),_?new Uint8Array(_):null,S,w,A);return I[0]=b instanceof Uint32Array?I[0]:new b.constructor(I[0]),I},getScale:function(b,g){return r(b instanceof Float32Array),r(b.length%g==0),r(g>=3),f(t.exports.meshopt_simplifyScale,b,b.length/g,g*4)},simplifyPoints:function(b,g,u,m,v,M){return r(b instanceof Float32Array),r(b.length%g==0),r(g>=3),r(u>=0&&u<=b.length/g),m?(r(m instanceof Float32Array),r(m.length%v==0),r(v>=3),r(b.length/g==m.length/v),h(t.exports.meshopt_simplifyPoints,b,b.length/g,g*4,m,v*4,M,u)):h(t.exports.meshopt_simplifyPoints,b,b.length/g,g*4,void 0,0,0,u)}}})();var tS=(function(){var i="b9H79TebbbeVx9Geueu9Geub9Gbb9Giuuueu9Gmuuuuuuuuuuu9999eu9Gvuuuuueu9Gwuuuuuuuub9Gxuuuuuuuuuuuueu9Gkuuuuuuuuuu99eu9Gouuuuuub9Gruuuuuuub9GluuuubiOHdilvorwDDqkbiibeilve9Weiiviebeoweuec:q:Odkr:Yewo9TW9T9VV95dbH9F9F939H79T9F9J9H229F9Jt9VV7bb8A9TW79O9V9Wt9F9I919P29K9nW79O2Wt79c9V919U9KbeX9TW79O9V9Wt9F9I919P29K9nW79O2Wt7bo39TW79O9V9Wt9F9J9V9T9W91tWJ2917tWV9c9V919U9K7br39TW79O9V9Wt9F9J9V9T9W91tW9nW79O2Wt9c9V919U9K7bDL9TW79O9V9Wt9F9V9Wt9P9T9P96W9nW79O2Wtbql79IV9RbkDwebcekdsPq;29zHdbkIbabaec9:fgefcufae9Ugeabci9Uadfcufad9Ugbaeab0Ek:w8KDPue99eux99dui99euo99iu8Jjjjjbc:WD9Rgm8KjjjjbdndnalmbcbhPxekamc:Cwfcbc;Kbz:njjjb8Adndnalcb9imbaoal9nmbamcuaocdtaocFFFFi0Egscbyd:e1jjbHjjjjbbgzBd:CwamceBd;8wamascbyd:e1jjbHjjjjbbgHBd:GwamcdBd;8wamcualcdtalcFFFFi0Ecbyd:e1jjbHjjjjbbgOBd:KwamciBd;8waihsalhAinazasydbcdtfcbBdbasclfhsaAcufgAmbkaihsalhAinazasydbcdtfgCaCydbcefBdbasclfhsaAcufgAmbkaihsalhCcbhXindnazasydbcdtgQfgAydbcb9imbaHaQfaXBdbaAaAydbgQcjjjj94VBdbaQaXfhXkasclfhsaCcufgCmbkalci9UhLdnalci6mbcbhsaihAinaAcwfydbhCaAclfydbhXaHaAydbcdtfgQaQydbgQcefBdbaOaQcdtfasBdbaHaXcdtfgXaXydbgXcefBdbaOaXcdtfasBdbaHaCcdtfgCaCydbgCcefBdbaOaCcdtfasBdbaAcxfhAaLascefgs9hmbkkaihsalhAindnazasydbcdtgCfgXydbgQcu9kmbaXaQcFFFFrGgQBdbaHaCfgCaCydbaQ9RBdbkasclfhsaAcufgAmbxdkkamcuaocdtgsaocFFFFi0EgAcbyd:e1jjbHjjjjbbgzBd:CwamceBd;8wamaAcbyd:e1jjbHjjjjbbgHBd:GwamcdBd;8wamcualcdtalcFFFFi0Ecbyd:e1jjbHjjjjbbgOBd:KwamciBd;8wazcbasz:njjjbhXalci9UhLaihsalhAinaXasydbcdtfgCaCydbcefBdbasclfhsaAcufgAmbkdnaoTmbcbhsaHhAaXhCaohQinaAasBdbaAclfhAaCydbasfhsaCclfhCaQcufgQmbkkdnalci6mbcbhsaihAinaAcwfydbhCaAclfydbhQaHaAydbcdtfgKaKydbgKcefBdbaOaKcdtfasBdbaHaQcdtfgQaQydbgQcefBdbaOaQcdtfasBdbaHaCcdtfgCaCydbgCcefBdbaOaCcdtfasBdbaAcxfhAaLascefgs9hmbkkaoTmbcbhsaohAinaHasfgCaCydbaXasfydb9RBdbasclfhsaAcufgAmbkkamaLcbyd:e1jjbHjjjjbbgsBd:OwamclBd;8wascbaLz:njjjbhYamcuaLcK2alcjjjjd0Ecbyd:e1jjbHjjjjbbg8ABd:SwamcvBd;8wJbbbbhEdnalci6g3mbarcd4hKaihAa8AhsaLhrJbbbbh5inavaAclfydbaK2cdtfgCIdlh8EavaAydbaK2cdtfgXIdlhEavaAcwfydbaK2cdtfgQIdlh8FaCIdwhaaXIdwhhaQIdwhgasaCIdbg8JaXIdbg8KMaQIdbg8LMJbbnn:vUdbasclfaXIdlaCIdlMaQIdlMJbbnn:vUdbaQIdwh8MaCIdwh8NaXIdwhyascxfa8EaE:tg8Eagah:tggNa8FaE:tg8Faaah:tgaN:tgEJbbbbJbbjZa8Ja8K:tg8Ja8FNa8La8K:tg8Ka8EN:tghahNaEaENaaa8KNaga8JN:tgEaENMM:rg8K:va8KJbbbb9BEg8ENUdbasczfaEa8ENUdbascCfaha8ENUdbascwfa8Maya8NMMJbbnn:vUdba5a8KMh5aAcxfhAascKfhsarcufgrmbka5aL:Z:vJbbbZNhEkamcuaLcdtalcFFFF970Ecbyd:e1jjbHjjjjbbgCBd:WwamcoBd;8waEaq:ZNhEdna3mbcbhsaChAinaAasBdbaAclfhAaLascefgs9hmbkkaE:rhhcuh8PamcuaLcltalcFFFFd0Ecbyd:e1jjbHjjjjbbgIBd:0wamcrBd;8wcbaIa8AaCaLz:djjjb8AJFFuuhyJFFuuh8RJFFuuh8Sdnalci6gXmbJFFuuh8Sa8AhsaLhAJFFuuh8RJFFuuhyinascwfIdbgEayayaE9EEhyasclfIdbgEa8Ra8RaE9EEh8RasIdbgEa8Sa8SaE9EEh8SascKfhsaAcufgAmbkkahJbbbZNhgamaocetgscuaocu9kEcbyd:e1jjbHjjjjbbgABd:4waAcFeasz:njjjbhCdnaXmbcbhAJFFuuhEa8Ahscuh8PinascwfIdbay:tghahNasIdba8S:tghahNasclfIdba8R:tghahNMM:rghaEa8PcuSahaE9DVgXEhEaAa8PaXEh8PascKfhsaLaAcefgA9hmbkkamczfcbcjwz:njjjb8Aamcwf9cb83ibam9cb83ibagaxNhRJbbjZak:th8Ncbh8UJbbbbh8VJbbbbh8WJbbbbh8XJbbbbh8YJbbbbh8ZJbbbbh80cbh81cbhPinJbbbbhEdna8UTmbJbbjZa8U:Z:vhEkJbbbbhhdna80a80Na8Ya8YNa8Za8ZNMMg8KJbbbb9BmbJbbjZa8K:r:vhhka8XaENh5a8WaENh8Fa8VaENhaa8PhQdndndndndna8UaPVTmbamydwgBTmea80ahNh8Ja8ZahNh8La8YahNh8Maeamydbcdtfh83cbh3JFFuuhEcvhXcuhQindnaza83a3cdtfydbcdtgsfydbgvTmbaOaHasfydbcdtfhAindndnaCaiaAydbgKcx2fgsclfydbgrcetf8Vebcs4aCasydbgLcetf8Vebcs4faCascwfydbglcetf8Vebcs4fgombcbhsxekcehsazaLcdtfydbgLceSmbcehsazarcdtfydbgrceSmbcehsazalcdtfydbglceSmbdnarcdSaLcdSfalcdSfcd6mbaocefhsxekaocdfhskdnasaX9kmba8AaKcK2fgLIdwa5:thhaLIdla8F:th8KaLIdbaa:th8EdndnakJbbbb9DTmba8E:lg8Ea8K:lg8Ka8Ea8K9EEg8Kah:lgha8Kah9EEag:vJbbjZMhhxekahahNa8Ea8ENa8Ka8KNMM:rag:va8NNJbbjZMJ9VO:d86JbbjZaLIdCa8JNaLIdxa8MNa8LaLIdzNMMakN:tghahJ9VO:d869DENhhkaKaQasaX6ahaE9DVgLEhQasaXaLEhXahaEaLEhEkaAclfhAavcufgvmbkka3cefg3aB9hmbkkaQcu9hmekama5Ud:ODama8FUd:KDamaaUd:GDamcuBd:qDamcFFF;7rBdjDaIcba8AaYamc:GDfakJbbbb9Damc:qDfamcjDfz:ejjjbamyd:qDhQdndnaxJbbbb9ETmba8UaD6mbaQcuSmeceh3amIdjDaR9EmixdkaQcu9hmekdna8UTmbdnamydlgza8Uci2fgsciGTmbadasfcba8Uazcu7fciGcefz:njjjb8AkabaPcltfgzam8Pib83dbazcwfamcwf8Pib83dbaPcefhPkc3hzinazc98Smvamc:Cwfazfydbcbydj1jjbH:bjjjbbazc98fhzxbkkcbh3a8Uaq9pmbamydwaCaiaQcx2fgsydbcetf8Vebcs4aCascwfydbcetf8Vebcs4faCasclfydbcetf8Vebcs4ffaw9nmekcbhscbhAdna81TmbcbhAamczfhXinamczfaAcdtfaXydbgLBdbaXclfhXaAaYaLfRbbTfhAa81cufg81mbkkamydwhlamydbhXam9cu83i:GDam9cu83i:ODam9cu83i:qDam9cu83i:yDaAc;8eaAclfc:bd6Eh81inamcjDfasfcFFF;7rBdbasclfgscz9hmbka81cdthBdnalTmbaeaXcdtfhocbhrindnazaoarcdtfydbcdtgsfydbgvTmbaOaHasfydbcdtfhAcuhLcuhsinazaiaAydbgKcx2fgXclfydbcdtfydbazaXydbcdtfydbfazaXcwfydbcdtfydbfgXasaXas6gXEhsaKaLaXEhLaAclfhAavcufgvmbkaLcuSmba8AaLcK2fgAIdway:tgEaENaAIdba8S:tgEaENaAIdla8R:tgEaENMM:rhEcbhAindndnasamc:qDfaAfgvydbgX6mbasaX9hmeaEamcjDfaAfIdb9FTmekavasBdbamc:GDfaAfaLBdbamcjDfaAfaEUdbxdkaAclfgAcz9hmbkkarcefgral9hmbkkamczfaBfhLcbhscbhAindnamc:GDfasfydbgXcuSmbaLaAcdtfaXBdbaAcefhAkasclfgscz9hmbkaAa81fg81TmbJFFuuhhcuhKamczfhsa81hvcuhLina8AasydbgXcK2fgAIdway:tgEaENaAIdba8S:tgEaENaAIdla8R:tgEaENMM:rhEdndnazaiaXcx2fgAclfydbcdtfydbazaAydbcdtfydbfazaAcwfydbcdtfydbfgAaL6mbaAaL9hmeaEah9DTmekaEhhaAhLaXhKkasclfhsavcufgvmbkaKcuSmbaKhQkdnamaiaQcx2fgrydbarclfydbarcwfydbaCabaeadaPawaqa3z:fjjjbTmbaPcefhPJbbbbh8VJbbbbh8WJbbbbh8XJbbbbh8YJbbbbh8ZJbbbbh80kcbhXinaOaHaraXcdtfydbcdtgAfydbcdtfgKhsazaAfgvydbgLhAdnaLTmbdninasydbaQSmeasclfhsaAcufgATmdxbkkasaKaLcdtfc98fydbBdbavavydbcufBdbkaXcefgXci9hmbka8AaQcK2fgsIdbhEasIdlhhasIdwh8KasIdxh8EasIdzh5asIdCh8FaYaQfce86bba80a8FMh80a8Za5Mh8Za8Ya8EMh8Ya8Xa8KMh8Xa8WahMh8Wa8VaEMh8Vamydxh8Uxbkkamc:WDf8KjjjjbaPk;Vvivuv99lu8Jjjjjbca9Rgv8Kjjjjbdndnalcw0mbaiydbhoaeabcitfgralcdtcufBdlaraoBdbdnalcd6mbaiclfhoalcufhwarcxfhrinaoydbhDarcuBdbarc98faDBdbarcwfhraoclfhoawcufgwmbkkalabfhrxekcbhDavczfcwfcbBdbav9cb83izavcwfcbBdbav9cb83ibJbbjZhqJbbjZhkinadaiaDcdtfydbcK2fhwcbhrinavczfarfgoawarfIdbgxaoIdbgm:tgPakNamMgmUdbavarfgoaPaxam:tNaoIdbMUdbarclfgrcx9hmbkJbbjZaqJbbjZMgq:vhkaDcefgDal9hmbkcbhoadcbcecdavIdlgxavIdwgm9GEgravIdbgPam9GEaraPax9GEgscdtgrfhzavczfarfIdbhxaihralhwinaiaocdtfgDydbhHaDarydbgOBdbaraHBdbarclfhraoazaOcK2fIdbax9Dfhoawcufgwmbkaeabcitfhrdndnaocv6mbaoalc98f6mekaraiydbBdbaralcdtcufBdlaiclfhoalcufhwarcxfhrinaoydbhDarcuBdbarc98faDBdbarcwfhraoclfhoawcufgwmbkalabfhrxekaraxUdbararydlc98GasVBdlabcefaeadaiaoz:djjjbhwararydlciGawabcu7fcdtVBdlawaeadaiaocdtfalao9Rz:djjjbhrkavcaf8Kjjjjbark:;idiud99dndnabaecitfgwydlgDciGgqciSmbinabcbaDcd4gDalaqcdtfIdbawIdb:tgkJbbbb9FEgwaecefgefadaialavaoarz:ejjjbak:larIdb9FTmdabawaD7aefgecitfgwydlgDciGgqci9hmbkkabaecitfgeclfhbdnavmbcuhwindnaiaeydbgDfRbbmbadaDcK2fgqIdwalIdw:tgkakNaqIdbalIdb:tgkakNaqIdlalIdl:tgkakNMM:rgkarIdb9DTmbarakUdbaoaDBdbkaecwfheawcefgwabydbcd46mbxdkkcuhwindnaiaeydbgDfRbbmbadaDcK2fgqIdbalIdb:t:lgkaqIdlalIdl:t:lgxakax9EEgkaqIdwalIdw:t:lgxakax9EEgkarIdb9DTmbarakUdbaoaDBdbkaecwfheawcefgwabydbcd46mbkkk;llevudnabydwgxaladcetfgm8Vebcs4alaecetfgP8Vebgscs4falaicetfgz8Vebcs4ffaD0abydxaq9pVakVgDce9hmbavawcltfgxab8Pdb83dbaxcwfabcwfgx8Pdb83dbdnaxydbgqTmbaoabydbcdtfhxaqhsinalaxydbcetfcFFi87ebaxclfhxascufgsmbkkdnabydxglci2gsabydlgxfgkciGTmbarakfcbalaxcu7fciGcefz:njjjb8Aabydxci2hsabydlhxabydwhqkab9cb83dwababydbaqfBdbabascifc98GaxfBdlaP8Vebhscbhxkdnascztcz91cu9kmbabaxcefBdwaPax87ebaoabydbcdtfaxcdtfaeBdbkdnam8Uebcu9kmbababydwgxcefBdwamax87ebaoabydbcdtfaxcdtfadBdbkdnaz8Uebcu9kmbababydwgxcefBdwazax87ebaoabydbcdtfaxcdtfaiBdbkarabydlfabydxci2faPRbb86bbarabydlfabydxci2fcefamRbb86bbarabydlfabydxci2fcdfazRbb86bbababydxcefBdxaDk8LbabaeadaialavaoarawaDaDaqJbbbbz:cjjjbk;Jkovud99euv99eul998Jjjjjbc:W;ae9Rgo8KjjjjbdndnadTmbavcd4hrcbhwcbhDindnaiaeclfydbar2cdtfgvIdbaiaeydbar2cdtfgqIdbgk:tgxaiaecwfydbar2cdtfgmIdlaqIdlgP:tgsNamIdbak:tgzavIdlaP:tgPN:tgkakNaPamIdwaqIdwgH:tgONasavIdwaH:tgHN:tgPaPNaHazNaOaxN:tgxaxNMM:rgsJbbbb9Bmbaoc:W:qefawcx2fgAakas:vUdwaAaxas:vUdlaAaPas:vUdbaoc8Wfawc8K2fgAaq8Pdb83dbaAav8Pdb83dxaAam8Pdb83dKaAcwfaqcwfydbBdbaAcCfavcwfydbBdbaAcafamcwfydbBdbawcefhwkaecxfheaDcifgDad6mbkab9cb83dbabcyf9cb83dbabcaf9cb83dbabcKf9cb83dbabczf9cb83dbabcwf9cb83dbawTmeaocbBd8Sao9cb83iKao9cb83izaoczfaoc8Wfawci2cxaoc8Sfcbz1jjjbaoIdKhCaoIdChXaoIdzhQao9cb83iwao9cb83ibaoaoc:W:qefawcxaoc8Sfcbz1jjjbJbbjZhkaoIdwgPJbbbbJbbjZaPaPNaoIdbgPaPNaoIdlgsasNMM:rgx:vaxJbbbb9BEgzNhxasazNhsaPazNhzaoc:W:qefheawhvinaecwfIdbaxNaeIdbazNasaeclfIdbNMMgPakaPak9DEhkaecxfheavcufgvmbkabaCUdwabaXUdlabaQUdbabaoId3UdxdndnakJ;n;m;m899FmbJbbbbhPaoc:W:qefheaoc8WfhvinaCavcwfIdb:taecwfIdbgHNaQavIdb:taeIdbgONaXavclfIdb:taeclfIdbgLNMMaxaHNazaONasaLNMM:vgHaPaHaP9EEhPavc8KfhvaecxfheawcufgwmbkabaxUd8KabasUdaabazUd3abaCaxaPN:tUdKabaXasaPN:tUdCabaQazaPN:tUdzabJbbjZakakN:t:rgkUdydndnaxJbbj:;axJbbj:;9GEgPJbbjZaPJbbjZ9FEJbb;:9cNJbbbZJbbb:;axJbbbb9GEMgP:lJbbb9p9DTmbaP:Ohexekcjjjj94hekabae86b8UdndnasJbbj:;asJbbj:;9GEgPJbbjZaPJbbjZ9FEJbb;:9cNJbbbZJbbb:;asJbbbb9GEMgP:lJbbb9p9DTmbaP:Ohvxekcjjjj94hvkabav86bRdndnazJbbj:;azJbbj:;9GEgPJbbjZaPJbbjZ9FEJbb;:9cNJbbbZJbbb:;azJbbbb9GEMgP:lJbbb9p9DTmbaP:Ohqxekcjjjj94hqkabaq86b8SdndnaecKtcK91:YJbb;:9c:vax:t:lavcKtcK91:YJbb;:9c:vas:t:laqcKtcK91:YJbb;:9c:vaz:t:lakMMMJbb;:9cNJbbjZMgk:lJbbb9p9DTmbak:Ohexekcjjjj94hekaecFbaecFb9iEhexekabcjjj;8iBdycFbhekabae86b8Vxekab9cb83dbabcyf9cb83dbabcaf9cb83dbabcKf9cb83dbabczf9cb83dbabcwf9cb83dbkaoc:W;aef8Kjjjjbk;Yodouk99cbho8Jjjjjbca9RgrczfcwfcbBdbar9cb83izarcwfcbBdbar9cb83ibavcd4hwaicd4hDdnadTmbaDcdthqaehkinalaoaw2cdtfIdbhxcbhvinarczfavfgiaoaiydbgiakavfIdbgmax:taeavaqai2ffIdbalaiaw2cdtfIdb:t9DEBdbaravfgiaoaiydbgiaxamMaeavaqai2ffIdbalaiaw2cdtfIdbM9EEBdbavclfgvcx9hmbkakaqfhkaocefgoad9hmbkkJbbbbhxcbhvcbhkcbhiinalaravfydbgoaw2cdtfIdbalarczfavfydbgqaw2cdtfIdbaeaoaD2cdtfgoIdwaeaqaD2cdtfgqIdw:tgmamNaoIdbaqIdb:tgmamNaoIdlaqIdl:tgmamNMM:rMMgmaxamax9EgoEhxaiakaoEhkavclfhvaicefgici9hmbkJbbbbhmdnaearakcdtgifydbgoaD2cdtfgvIdwaearczfaifydbgraD2cdtfgiIdwgP:tgsasNavIdbaiIdbgz:tgHaHNavIdlaiIdlgO:tgAaANMM:rgCJbbbb9ETmbaCalaoaw2cdtfIdbMalaraw2cdtfIdb:taCaCM:vhmkaxJbbbZNhCasamNaPMhPaAamNaOMhOaHamNazMhzdnadTmbaDcdthvawcdthiindnalIdbgXaecwfIdbaP:tgxaxNaeIdbaz:tgmamNaeclfIdbaO:tgsasNMM:rgHMgQaC9ETmbJbbbbhAdnaHJbbbb9ETmbaQaC:taHaHM:vhAkaAaxNaPMhPaAasNaOMhOaAamNazMhzaXaCaHMMJbbbZNhCkaeavfhealaifhladcufgdmbkkabaCUdxabaPUdwabaOUdlabazUdbkjeeiu8Jjjjjbcj8W9Rgr8Kjjjjbaici2hwdnaiTmbawceawce0EhDarhiinaiaeadRbbcdtfydbBdbadcefhdaiclfhiaDcufgDmbkkabarawaladaoz:hjjjbarcj8Wf8Kjjjjbk:3lequ8JjjjjbcjP9Rgl8Kjjjjbcbhvalcjxfcbaiz:njjjb8AdndnadTmbcjehoaehrincuhwarhDcuhqavhkdninawakaoalcjxfaDcefRbbfRbb9RcFeGci6aoalcjxfaDRbbfRbb9RcFeGci6faoalcjxfaDcdfRbbfRbb9RcFeGci6fgxaq9mgmEhwdnammbaxce0mdkaxaqaxaq9kEhqaDcifhDadakcefgk9hmbkkaeawci2fgDcdfRbbhqaDcefRbbhxaDRbbhkaeavci2fgDcifaDawav9Rci2z:qjjjb8Aakalcjxffaocefgo86bbaxalcjxffao86bbaDcdfaq86bbaDcefax86bbaDak86bbaqalcjxffao86bbarcifhravcefgvad9hmbkalcFeaicetz:njjjbhoadci2gDceaDce0EhqcbhxindnaoaeRbbgkcetfgw8UebgDcu9kmbawax87ebaocjlfaxcdtfabakcdtfydbBdbaxhDaxcefhxkaeaD86bbaecefheaqcufgqmbkaxcdthDxekcbhDkabalcjlfaDz:mjjjb8AalcjPf8Kjjjjbk9teiucbcbyd11jjbgeabcifc98GfgbBd11jjbdndnabZbcztgd9nmbcuhiabad9RcFFifcz4nbcuSmekaehikaik;teeeudndnaeabVciGTmbabhixekdndnadcz9pmbabhixekabhiinaiaeydbBdbaiaeydlBdlaiaeydwBdwaiaeydxBdxaeczfheaiczfhiadc9Wfgdcs0mbkkadcl6mbinaiaeydbBdbaeclfheaiclfhiadc98fgdci0mbkkdnadTmbinaiaeRbb86bbaicefhiaecefheadcufgdmbkkabk:3eedudndnabciGTmbabhixekaecFeGc:b:c:ew2hldndnadcz9pmbabhixekabhiinaialBdxaialBdwaialBdlaialBdbaiczfhiadc9Wfgdcs0mbkkadcl6mbinaialBdbaiclfhiadc98fgdci0mbkkdnadTmbinaiae86bbaicefhiadcufgdmbkkabk9teiucbcbyd11jjbgeabcrfc94GfgbBd11jjbdndnabZbcztgd9nmbcuhiabad9RcFFifcz4nbcuSmekaehikaik9:eiuZbhedndncbyd11jjbgdaecztgi9nmbcuheadai9RcFFifcz4nbcuSmekadhekcbabae9Rcifc98Gcbyd11jjbfgdBd11jjbdnadZbcztge9nmbadae9RcFFifcz4nb8Akk:;Deludndndnadch9pmbabaeSmdaeabadfgi9Rcbadcet9R0mekabaead;8qbbxekaeab7ciGhldndndnabae9pmbdnalTmbadhvabhixikdnabciGmbadhvabhixdkadTmiabaeRbb86bbadcufhvdnabcefgiciGmbaecefhexdkavTmiabaeRbe86beadc9:fhvdnabcdfgiciGmbaecdfhexdkavTmiabaeRbd86bdadc99fhvdnabcifgiciGmbaecifhexdkavTmiabaeRbi86biabclfhiaeclfheadc98fhvxekdnalmbdnaiciGTmbadTmlabadcufgifglaeaifRbb86bbdnalciGmbaihdxekaiTmlabadc9:fgifglaeaifRbb86bbdnalciGmbaihdxekaiTmlabadc99fgifglaeaifRbb86bbdnalciGmbaihdxekaiTmlabadc98fgdfaeadfRbb86bbkadcl6mbdnadc98fgocd4cefciGgiTmbaec98fhlabc98fhvinavadfaladfydbBdbadc98fhdaicufgimbkkaocx6mbaec9Wfhvabc9WfhoinaoadfgicxfavadfglcxfydbBdbaicwfalcwfydbBdbaiclfalclfydbBdbaialydbBdbadc9Wfgdci0mbkkadTmdadhidnadciGglTmbaecufhvabcufhoadhiinaoaifavaifRbb86bbaicufhialcufglmbkkadcl6mdaec98fhlabc98fhvinavaifgecifalaifgdcifRbb86bbaecdfadcdfRbb86bbaecefadcefRbb86bbaeadRbb86bbaic98fgimbxikkavcl6mbdnavc98fglcd4cefcrGgdTmbavadcdt9RhvinaiaeydbBdbaeclfheaiclfhiadcufgdmbkkalc36mbinaiaeydbBdbaiaeydlBdlaiaeydwBdwaiaeydxBdxaiaeydzBdzaiaeydCBdCaiaeydKBdKaiaeyd3Bd3aecafheaicafhiavc9Gfgvci0mbkkavTmbdndnavcrGgdmbavhlxekavc94GhlinaiaeRbb86bbaicefhiaecefheadcufgdmbkkavcw6mbinaiaeRbb86bbaiaeRbe86beaiaeRbd86bdaiaeRbi86biaiaeRbl86blaiaeRbv86bvaiaeRbo86boaiaeRbr86braicwfhiaecwfhealc94fglmbkkabkkAebcjwkxebbbdbbbzNbb",e=new Uint8Array([32,0,65,2,1,106,34,33,3,128,11,4,13,64,6,253,10,7,15,116,127,5,8,12,40,16,19,54,20,9,27,255,113,17,42,67,24,23,146,148,18,14,22,45,70,69,56,114,101,21,25,63,75,136,108,28,118,29,73,115]);if(typeof WebAssembly!="object")return{supported:!1};var t,n=WebAssembly.instantiate(a(i),{}).then(function(b){t=b.instance,t.exports.__wasm_call_ctors()});function a(b){for(var g=new Uint8Array(b.length),u=0;u<b.length;++u){var m=b.charCodeAt(u);g[u]=m>96?m-97:m>64?m-39:m+4}for(var v=0,u=0;u<b.length;++u)g[v++]=g[u]<60?e[g[u]]:(g[u]-60)*64+g[++u];return g.buffer.slice(0,v)}function r(b){if(!b)throw new Error("Assertion failed")}function s(b){return new Uint8Array(b.buffer,b.byteOffset,b.byteLength)}var o=48,c=16;function l(b,g){var u=b.meshlets[g*4+0],m=b.meshlets[g*4+1],v=b.meshlets[g*4+2],M=b.meshlets[g*4+3];return{vertices:b.vertices.subarray(u,u+v),triangles:b.triangles.subarray(m,m+M*3)}}function d(b,g,u,m,v,M,_){var S=t.exports.sbrk,w=t.exports.meshopt_buildMeshletsBound(b.length,v,M),x=S(w*c),y=S(w*v*4),A=S(w*M*3),T=S(b.byteLength),I=S(g.byteLength),k=new Uint8Array(t.exports.memory.buffer);k.set(s(b),T),k.set(s(g),I);var E=t.exports.meshopt_buildMeshlets(x,y,A,T,b.length,I,u,m,v,M,_);k=new Uint8Array(t.exports.memory.buffer);for(var L=k.subarray(x,x+E*c),F=new Uint32Array(L.buffer,L.byteOffset,L.byteLength/4).slice(),z=0;z<E;++z){var U=F[z*4+0],V=F[z*4+1],u=F[z*4+2],G=F[z*4+3];t.exports.meshopt_optimizeMeshlet(y+U*4,A+V,G,u)}var q=F[(E-1)*4+0],te=F[(E-1)*4+1],ie=F[(E-1)*4+2],Le=F[(E-1)*4+3],K=q+ie,ce=te+(Le*3+3&-4),he={meshlets:F,vertices:new Uint32Array(k.buffer,y,K).slice(),triangles:new Uint8Array(k.buffer,A,ce*3).slice(),meshletCount:E};return S(x-S(0)),he}function f(b){var g=new Float32Array(t.exports.memory.buffer,b,o/4);return{centerX:g[0],centerY:g[1],centerZ:g[2],radius:g[3],coneApexX:g[4],coneApexY:g[5],coneApexZ:g[6],coneAxisX:g[7],coneAxisY:g[8],coneAxisZ:g[9],coneCutoff:g[10]}}function h(b,g,u,m){var v=t.exports.sbrk,M=[],_=v(g.byteLength),S=v(b.vertices.byteLength),w=v(b.triangles.byteLength),x=v(o),y=new Uint8Array(t.exports.memory.buffer);y.set(s(g),_),y.set(s(b.vertices),S),y.set(s(b.triangles),w);for(var A=0;A<b.meshletCount;++A){var T=b.meshlets[A*4+0],I=b.meshlets[A*4+0+1],k=b.meshlets[A*4+0+3];t.exports.meshopt_computeMeshletBounds(x,S+T*4,w+I,k,_,u,m),M.push(f(x))}return v(_-v(0)),M}function p(b,g,u,m){var v=t.exports.sbrk,M=v(o),_=v(b.byteLength),S=v(g.byteLength),w=new Uint8Array(t.exports.memory.buffer);w.set(s(b),_),w.set(s(g),S),t.exports.meshopt_computeClusterBounds(M,_,b.length,S,u,m);var x=f(M);return v(M-v(0)),x}return{ready:n,supported:!0,buildMeshlets:function(b,g,u,m,v,M){r(b.length%3==0),r(g instanceof Float32Array),r(g.length%u==0),r(u>=3),r(m<=256||m>0),r(v<=512),r(v%4==0),M=M||0;var _=b.BYTES_PER_ELEMENT==4?b:new Uint32Array(b);return d(_,g,g.length/u,u*4,m,v,M)},computeClusterBounds:function(b,g,u){r(b.length%3==0),r(b.length/3<=512),r(g instanceof Float32Array),r(g.length%u==0),r(u>=3);var m=b.BYTES_PER_ELEMENT==4?b:new Uint32Array(b);return p(m,g,g.length/u,u*4)},computeMeshletBounds:function(b,g,u){return r(b.meshletCount!=0),r(g instanceof Float32Array),r(g.length%u==0),r(u>=3),h(b,g,g.length/u,u*4)},extractMeshlet:function(b,g){return r(g>=0&&g<b.meshletCount),l(b,g)}}})();var Oy=new ua;async function jt(i,e=!0,t=4,n=!1,a=!1){let r=await Oy.loadAsync(i);return r.flipY=a,e&&(r.wrapS=r.wrapT=bn),r.anisotropy=t,n&&(r.colorSpace=kt),r}function Fn(i,e,t,n=!1,a=!0,r=""){let s=new Tt(e,t);return s.name=r,s.castShadow=n,s.receiveShadow=a,s.matrixAutoUpdate=!1,e.computeBoundingSphere(),i.add(s),s}async function Wl(i,e,t){await di.ready;let n=new DataView(i.buffer,i.byteOffset,i.byteLength),a=0,r=0;for(;a<i.length;){let s=()=>{let _=n.getInt32(a,!0);return a+=4,_},o=s(),c=s(),l=s(),d=s(),f=s(),h=s(),p=new Uint8Array(l*e),b=new Uint16Array(d);di.decodeGltfBuffer(p,l,e,i.subarray(a,a+f),"ATTRIBUTES"),a+=f,di.decodeGltfBuffer(new Uint8Array(b.buffer),d,2,i.subarray(a,a+h),"TRIANGLES"),a+=h;let g=new Uint16Array(p.buffer),u=new Int8Array(p.buffer),m=new St,v=new Float32Array(l*3),M=new Int8Array(l*3);for(let _=0;_<l;_++){let S=_*e,w=S>>1;v[_*3]=g[w]*.004+o,v[_*3+1]=g[w+1]*5e-4,v[_*3+2]=g[w+2]*.004+c,M[_*3]=u[S+6],M[_*3+1]=u[S+7],M[_*3+2]=u[S+8]}m.setAttribute("position",new ut(v,3)),m.setAttribute("normal",new ut(M,3,!0)),m.setIndex(new ut(b,1)),t(m,l,p,r++,o,c)}}var Lm="./assets/env/gaia.webp?v=6f6d66207d64dd";var Dm="./assets/env/lroc.webp?v=b803fcd227addf";var Fm="./assets/env/lola.webp?v=816ba364c27533";var Nm="./assets/env/m31.webp?v=3b263a143f594a";var Um="./assets/env/m42.webp?v=e13918ef6bf961";var Om="./assets/env/m33.webp?v=cbc4b4bc1d9412";var Bm="./assets/env/m1.webp?v=f45bad89eaa278";var ql=globalThis.__buffers.get("env/hip.bin");var No={site:{latitude:52.38885,longitude:4.5408,elevation:13,utc:"2026-12-18T22:00:00.000Z"},basis:[[-.88496363,.29121948,.36336013],[.46556409,.53748537,.70310708],[.00945773,.79139162,-.61123634]],moon:{az:240.64341054,alt:32.45588338,km:376338.3823021,direction:[-.74023362,.53665005,.40504433],size:.009233212732315907,lit:.67323037,pole:[-.18096571,.53421597,-.825751],meridian:[.62113764,-.58889009,-.51710395],east:[-.76252177,-.60648311,-.22525273],sun:[-.37792371,-.82369213,-.42273507]},stars:2497,planets:[{name:"Mars",mag:.15061616,direction:[.97292999,.0710635,-.21990273]},{name:"Jupiter",mag:-2.3265913,direction:[.97318504,.20958582,-.09478749]},{name:"Saturn",mag:.67475463,direction:[-.81161787,.37276845,.44980008]},{name:"Uranus",mag:5.59382696,direction:[-.02823636,.84954355,.52676224]}],deep:[{id:"M31",label:"Andromeda Galaxy",ra:10.68471,dec:41.26875,direction:[-.58251093,.81198893,-.03681034],x:[-.62156842,-.47417324,-.62354826],y:[.52376876,.34034353,-.78091777],width:3.5,field:2.73,gain:1.23,credit:"NASA/JPL/California Institute of Technology"},{id:"M42",label:"Orion Nebula",ra:83.82208,dec:-5.39111,direction:[.36510912,.48884723,.79229017],x:[-.92992647,.23168608,.28558418],y:[.04395557,.84104099,-.53918268],width:.525,field:.47,gain:1.28,credit:"NASA, ESA, M. Robberto and the Hubble Space Telescope Orion Treasury Project Team"},{id:"M33",label:"Triangulum Galaxy",ra:23.46208,dec:30.66019,direction:[-.53404291,.81744473,.21582931],x:[-.77941424,-.37710139,-.50030789],y:[.32758452,.43540632,-.83851638],width:.415,field:.43,gain:1.08,credit:"NASA, ESA, M. Durbin, J. Dalcanton and B. Williams"},{id:"M1",label:"Crab Nebula",ra:83.63308,dec:22.0145,direction:[.34151949,.82180973,.45606272],x:[-.93113408,.22981875,.28314779],y:[-.12788185,.52135603,-.84370263],width:.129,field:.14,gain:1.18,credit:"NASA, ESA, J. Hester and A. Loll"}]};var zm={lroc:{source:"lroc4.tif",sha256:"9731fa8af425b6c2f88f277ecca82bf8c603f3743894f64ed7b25c5bfefa22ff",width:4096,height:2048},lola:{source:"height.jpg",sha256:"6d93f887e7d8bedfe35ab89ba785e5e3ca12381bd092a5e6abe2c707dda8bb98",width:1024,height:512},m31:{source:"m31uv.jpg",sha256:"1e80018565569355abad8d6fb363f93ea5eb6dfedd11d1ad6d17120d49c5979c",width:2048,height:2048},m42:{source:"m42.webp",sha256:"346bb2a54f2807cf26922463648b79535f100cc96f9355112f750c5bcedd3e42",width:1280,height:1280},m1:{source:"m1.webp",sha256:"a0dcbabe116ed35d144a8dac0c0e7a34bffb30a78c09e9f2c62cd34b16919b3e",width:1536,height:1536},m33:{source:"m33.webp",sha256:"b999d595797a3ca671be658d4fadcdc82473f862f13c034850aa7c510c4a17ce",width:1536,height:864}};var za=No,Hy=N,Gy=Math.PI/180,An=i=>({value:i}),Uo=i=>new Hy().fromArray(i),Gm=`
uniform mat3 equatorial,lunar;
uniform vec3 toMoon,phaseSun;
uniform sampler2D starMap,lroc,lola;
uniform float moonRadius,tele;
const float PI_ASTRO=3.141592654;
vec3 lunarSurface(vec3 n,float zoom){
  vec3 q=lunar*n;
  vec2 uv=vec2(.5+atan(q.y,q.x)/(2.*PI_ASTRO),.5+asin(clamp(q.z,-1.,1.))/PI_ASTRO);
  // The WAC albedo mosaic is a globe, with the prime meridian at u=.5.
  vec3 albedo=texture2D(lroc,uv).rgb;
  vec2 ix=vec2(1./1024.,0.);
  vec2 iy=vec2(0.,1./512.);
  float dx=texture2D(lola,uv+ix).r-texture2D(lola,uv-ix).r;
  float dy=texture2D(lola,uv+iy).r-texture2D(lola,uv-iy).r;
  vec3 tangent=normalize(vec3(-q.y,q.x,.00001));
  vec3 slope=tangent*dx+cross(q,tangent)*dy;
  float heat=dot(phaseSun,n);
  float oblique=dot(lunar*phaseSun,normalize(q-slope*.48*zoom));
  float shade=pow(max(0.,mix(heat,oblique,.75)),.61);
  float day=smoothstep(-.048,.044,oblique)*(.26+.85*shade);
  float fill=.023+.047*max(0.,-dot(n,toMoon));
  vec3 c=albedo*(fill*vec3(.64,.74,1.12)+vec3(1.06,1.,.865)*day*mix(6.3,1.12,zoom));
  return c+.0025;
}
vec3 starlight(vec3 d){
  float alt=clamp(d.y,0.,1.);
  float air=exp(-.18/max(.076,alt));
  float region=exp(-alt*5.8);
  vec3 eq=equatorial*d;
  vec2 uv=vec2(.5-atan(eq.y,eq.x)/(2.*PI_ASTRO),.5+asin(clamp(eq.z,-1.,1.))/PI_ASTRO);
  // Correct derivatives along the wrap at transit through RA 12h.
  vec2 ux=dFdx(uv),uy=dFdy(uv);
  ux.x-=floor(ux.x+.5);uy.x-=floor(uy.x+.5);
  vec3 sky=textureGrad(starMap,uv,ux,uy).rgb;
  vec3 base=textureLod(starMap,uv,4.).rgb;
  float rho=length(d-toMoon);
  float sep=smoothstep(.01,.326,rho);
  vec3 s=mix(sky*sky,base*base*.206,tele);
  vec3 radiance=s*vec3(2.04,2.15,2.47)*air*mix(.19,1.,sep);
  // Coastal airglow. The main source of horizon glow lies inland.
  float town=pow(max(0.,dot(d.xz,vec2(.936,.351))),4.);
  vec3 night=vec3(.0046,.0075,.0178)+vec3(.034,.025,.024)*region;
  night+=vec3(.046,.024,.006)*town*exp(-alt*6.);
  vec3 c=radiance+night*mix(1.,.39,tele);
  vec3 aureole=vec3(.63,.773,1.0)*(.039*exp(-rho*4.6)+.121*exp(-rho*59.)+.58*exp(-rho*256.));
  c+=aureole*mix(1.,.016,tele);
  // Sphere intersection in the plane of the lunar limb. The distance,
  // illumination vector, libration and pole orientation are topocentric.
  float pixel=max(.00000019,length(fwidth(d))*.32);
  if(rho<moonRadius+2.*pixel){
    vec3 r=(d-toMoon*dot(d,toMoon))/moonRadius;
    float z=sqrt(max(0.,1.-dot(r,r)));
    vec3 normal=normalize(r-toMoon*z);
    float visible=1.-smoothstep(moonRadius-pixel,moonRadius+pixel,rho);
    c=mix(c,lunarSurface(normal,tele)+aureole*.056,visible);
  }
  return c;
}
`,Hm={depthTest:!1,depthWrite:!1,blending:Xc,transparent:!1,blendSrc:bo,blendDst:bo,blendEquation:ba,side:yt};async function Vm(){let[i,e,t,...n]=await Promise.all([Lm,Dm,Fm,Nm,Um,Om,Bm].map((a,r)=>jt(a,!1,1,r===1||r>2,!0)));for(let a of[i,e,t])a.wrapS=bn;return{map:i,albedo:e,dem:t,objects:n}}function jm(i,e,t){let{moon:n,basis:a,deep:r}=No,s=new Xe().set(...a.flat()),o=new Xe().set(...n.meridian,...n.east,...n.pole),c=An(0);Object.assign(t,{starMap:An(e.map),lroc:An(e.albedo),lola:An(e.dem),toMoon:An(Uo(n.direction)),phaseSun:An(Uo(n.sun)),moonRadius:An(Math.sin(n.size*.5)),equatorial:An(s),lunar:An(o),tele:c});let l=new $t;l.name="Zandvoort \u2022 celestial sphere",i.add(l);let d=new St,f=ql.byteOffset%4?ql.slice():ql,h=new Hn(new Float32Array(f.buffer,f.byteOffset,f.byteLength/4),8);d.setAttribute("position",new Qt(h,3,0)),d.setAttribute("temperature",new Qt(h,3,3)),d.setAttribute("strength",new Qt(h,2,6));let p=An(1),b=new ar(d,new Pt({...Hm,uniforms:{toMoon:t.toMoon,tele:c,fraction:p},vertexShader:`
  attribute vec3 temperature;
  attribute vec2 strength;
  uniform vec3 toMoon;
  uniform float fraction,tele;
  varying vec3 colorFlux;
  void main(){
    vec3 v=position;
    float density=clamp(strength.x,.078,30.);
    float gap=length(v-toMoon);
    float a=exp(-.149/max(.01,v.y))*smoothstep(.022,.145,v.y);
    a*=smoothstep(.005,.029,gap);
    colorFlux=temperature*(a*(.048+.722*density))*fraction;
    vec3 coord=mat3(viewMatrix)*(v*1180.);
    gl_Position=projectionMatrix*vec4(coord,1.);
    gl_PointSize=(1.73+1.67*pow(density,.374))*sqrt(fraction)*(1.+tele*.48);
  }`,fragmentShader:`
   varying vec3 colorFlux;
   void main(){
     vec2 q=gl_PointCoord*2.-1.;
     float d=dot(q,q);
     if(d>1.)discard;
     gl_FragColor=vec4(colorFlux*(exp(-6.65*d)+exp(-2.*d)*.064),0.);
     #include <tonemapping_fragment>
     #include <colorspace_fragment>
   }`}));b.name="Hipparcos stars and planets",b.frustumCulled=!1,b.renderOrder=-930,l.add(b);for(let[g,u]of r.entries()){let m=e.objects[g],v=zm[u.id.toLowerCase()],M=2*Math.tan(u.width*Gy*.5),_=new Gn(1,1),S=u.id==="M31"?[.46,.51]:[.5,.5],w=new Tt(_,new Pt({...Hm,uniforms:{target:An(Uo(u.direction)),ex:An(Uo(u.x)),ey:An(Uo(u.y)),extent:An(new Be(M,M*v.height/v.width)),origin:An(new Be(...S)),captured:An(m),gain:An(u.gain),tele:c},vertexShader:`
    uniform vec3 target,ex,ey;
    uniform vec2 extent,origin;
    varying vec2 coords;
    void main(){
      coords=uv;
      vec2 t=(uv-origin)*extent;
      vec3 dir=target+ex*t.x+ey*t.y;
      gl_Position=projectionMatrix*vec4(mat3(viewMatrix)*(1200.*dir),1.);
    }`,fragmentShader:`
    varying vec2 coords;
    uniform sampler2D captured;
    uniform float gain,tele;
    void main(){
      vec3 light=texture2D(captured,coords).rgb;
      vec2 near=min(coords,1.-coords);
      float edge=1.-smoothstep(.56,.989,length((coords-.5)*2.));
      float border=edge*smoothstep(.0,.10,min(near.x,near.y));
      float exposure=mix(.159,1.,tele);
      gl_FragColor=vec4(light*exposure*gain*border,0.);
      #include <tonemapping_fragment>
      #include <colorspace_fragment>
    }`}));w.name=u.id+" \u2022 "+u.label,w.frustumCulled=!1,w.renderOrder=-944,l.add(w)}return l.visible=!1,(g,u,m)=>{l.visible=g,c.value=g?1-_t.smoothstep(u.fov,2.8,16):0,p.value=_t.clamp(m.domElement.height/910,.72,1.47)}}var vs=[[.626602,.74198,.2384],[-.957683,.081211,.276131],[.968667,.05979,-.24106]];async function Wm(){let i=Vm(),e=await Promise.all([Im,km,Pm].map(async s=>{let o=await jt(s,!1,1,!0,!0);o.wrapS=bn;let c=document.createElement("canvas");c.width=1024,c.height=512,c.getContext("2d").drawImage(o.image,0,0,1024,512);let d=new Ni(c);return d.mapping=Oa,d.colorSpace=kt,{dome:o,env:d}})),t=document.createElement("canvas");t.width=512,t.height=256;let n=t.getContext("2d"),a=n.createLinearGradient(0,0,0,256);for(let[s,o]of[[0,"#28366b"],[.37,"#425587"],[.476,"#88738c"],[.5,"#e3b777"],[.526,"#5b5574"],[1,"#26223a"]])a.addColorStop(s,o);n.fillStyle=a,n.fillRect(0,0,512,256);let r=new Ni(t);return r.mapping=Oa,r.colorSpace=kt,e.push({env:r,dome:e[0].dome}),e.night=await i,e}var jy=[[16773081,2.77,...vs[0],14216959,11179648,.956,.84,13227235,976e-6,1.027],[16758123,2.36,...vs[1],11979519,11631730,.579,.48,13735026,.001209,1.14],[13360383,.417,...za.moon.direction,7636920,5461375,.614,.343,2301752,.00271,1.198],[16751212,2.02,...vs[2],11718911,12024440,.756,.547,14725536,.001692,1.189]],Hh=[0,.427,1,.353],Wy=N,ys=["Day","Sunset","Night","Dawn"];function qm(i,e,t){let n=t[0].dome,a=Cm(e);e.fog=new $s;let r=new Fa,s=new fo,o=new Fa;e.add(r,r.target,s,o),r.castShadow=!0,r.shadow.mapSize.set(2048,2048),Object.assign(r.shadow.camera,{left:-25,right:25,top:25,bottom:-25,near:1,far:181}),r.shadow.camera.updateProjectionMatrix(),r.shadow.normalBias=.011,r.shadow.bias=-128e-6,i.shadowMap.enabled=!0,i.shadowMap.type=lr,i.toneMapping=go;let c={...ji.clone(_e.fog),dome:{value:n},stage:{value:0},ray:{value:new Wy}},l=jm(e,t.night,c),d=new Tt(new co(1420,40,18),new Pt({uniforms:c,fog:!0,side:Mn,depthWrite:!1,vertexShader:"varying vec3 dir; void main(){dir=position;gl_Position=projectionMatrix*vec4(mat3(viewMatrix)*position,1.);}",fragmentShader:`
  ${Gm}
  uniform vec3 fogColor;
  uniform sampler2D dome;
  uniform vec3 ray;
  uniform float stage;
  varying vec3 dir;
  void main(){
    vec3 v=normalize(dir);
    vec2 uv=vec2(atan(v.z,v.x)*.159154943+.5,asin(clamp(v.y,-1.,1.))*.31830989+.5);
    float y=clamp(v.y,0.,1.);
    vec3 c=texture2D(dome,uv).rgb;
    float d=length(v-ray);
    if(stage<.2){
      c*=vec3(1.02,1.11,1.26);
      c+=vec3(3.,2.85,2.21)*exp(-32.*d);
      c=mix(c,vec3(.65,.73,.856),.66*exp(-27.*y));
    }else if(stage<.38){
      vec3 overcast=c*vec3(.99,1.09,1.33);
      float pearl=smoothstep(.06,.83,c.r);
      vec3 rimlight=vec3(1.,.46,.257)*exp(-y*4.15);
      c=overcast*(vec3(.57,.63,.75)+pearl*.45)+rimlight*(.174+.61*pearl);
      c+=vec3(2.45,.934,.283)*exp(-9.*d)+vec3(.883,.241,.13)*exp(-2.46*d);
    }else if(stage<.8){
      float silver=smoothstep(.19,.88,c.g);
      vec3 zenith=mix(vec3(.98,.349,.121),vec3(.079,.129,.286),smoothstep(.0,.49,y));
      c=zenith*(.32+.78*c.r)+silver*vec3(1.02,.423,.197)*exp(-y*2.3);
      c+=vec3(3.1,1.24,.48)*exp(-3.83*d)+vec3(1.5,.62,.17)*exp(-17.*d);
    }else{
      c=starlight(v);
    }
    if(stage<.8)c+=vec3(6.,5.95,5.1)*(1.-smoothstep(.0045,.0063,d));
    gl_FragColor=vec4(c,1.);
    #include <tonemapping_fragment>
    #include <colorspace_fragment>
    // At the edge of the surveyed coast the distance fog reaches the same colour as the sky.
    float horizon=1.-smoothstep(-.023,.103,v.y);
    gl_FragColor.rgb=mix(gl_FragColor.rgb,fogColor,horizon);
  }`}));d.frustumCulled=!1,d.renderOrder=-1e3,e.add(d);let f=-1,h=(p,b,g,u)=>{let[m,v,M,_,S,w,x,y,A,T,I,k]=jy[p];if(f!==p){f=p;let z=t[[0,1,3,2][p]];e.environment=z.env,c.dome.value=z.dome,c.stage.value=Hh[p],c.ray.value.set(M,_,S).normalize(),r.color.setHex(m),r.intensity=v,s.color.setHex(w),s.groundColor.setHex(x),s.intensity=y,e.environmentIntensity=A,i.toneMappingExposure=k,e.fog.color.setHex(T),e.fog.density=I,o.color.setHex(p===2?8812282:9745658),o.position.set(-.46,.56,.76),o.intensity=[.196,.342,.455,.31][p]}let E=_t.smoothstep(g.position.y,12,136);e.fog.density=I*(1-E*(p===2?.256:p===1?.507:.391)),l(p===2,g,i),a(b,Hh[p]),d.position.copy(g.position),r.position.set(M,_,S).setLength(86).add(b),r.target.position.copy(b);let L=u?6.4:29,F=r.shadow.camera;return F.top!==L&&(F.top=F.right=L,F.left=F.bottom=-L,F.updateProjectionMatrix(),r.shadow.normalBias=u?.0027:.015),Hh[p]};return h.ray=c.ray.value,h}var Xm="./assets/swarf.webp?v=4b293e6e5225ac";var Xl=new ua().load(Xm);Xl.wrapS=Xl.wrapT=bn;Xl.anisotropy=4;var Km=[[0,0,0,0],[.847,.502,.088,.078],[.488,.742,.605,.958]];function Jm(i){return Km[i]||Km[0]}function Ym(i,e,t){i.uniforms.swarf={value:Xl},i.uniforms.history=t,i.uniforms.seed={value:(e-4)*.19387},i.fragmentShader=`uniform vec4 history;
  uniform sampler2D swarf;
  uniform float seed;
  `+i.fragmentShader.replace("#include <map_fragment>",`#include <map_fragment>
   vec3 shell=pointLocal;
   float erosion=0.;
   if(dot(history,vec4(1.))>.0001){
     float side=smoothstep(-.74,.74,shell.x);
     float frontExposure=1.-smoothstep(-2.23,-1.25,shell.z);
     float furrow=mix(history.z,history.w,side);
     vec3 spray=texture2D(swarf,vec2((shell.x+.055*shell.z)/2.56+.5+seed,(shell.y-.45*shell.z)/1.28)).rgb;
     vec3 flank=texture2D(swarf,vec2(shell.z/2.56+.48*side-seed,(shell.y-.044*shell.z)/1.28)).rgb;
     vec3 marks=mix(flank,spray,frontExposure);
     float low=1.-smoothstep(.18,.97,shell.y);
     float edge=low*.6+pow(max(.0,frontExposure),2.)*.81;
     float rubber=marks.r*clamp(history.x*edge*1.6,0.,.931);
     float chips=marks.g*clamp(history.y*(.23+1.072*frontExposure+.19*low),0.,1.);
     float fines=furrow*(marks.b*.82+.235)*low;
     diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.008,.007,.009),rubber);
     diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.569,.505,.442),chips);
     diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.234,.164,.091),fines);
     erosion=min(1.,rubber+.7*chips+fines);
   }`).replace("#include <roughnessmap_fragment>",`#include <roughnessmap_fragment>
   roughnessFactor=mix(roughnessFactor,.81,erosion);`).replace("#include <metalnessmap_fragment>",`#include <metalnessmap_fragment>
   metalnessFactor*=1.-erosion;`).replace("#include <lights_physical_fragment>",`#include <lights_physical_fragment>
   #ifdef USE_CLEARCOAT
     material.clearcoat*=1.-erosion;
   #endif`)}var qy=`
varying vec3 port;
varying vec3 eye;
void main(){
  port=position;
  eye=(inverse(modelViewMatrix)*vec4(0.,0.,0.,1.)).xyz;
  gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);
}`,Xy=`
varying vec3 port;
varying vec3 eye;
uniform float phase;
uniform float seed;
uniform vec3 hot, body, veil;
uniform float strength;
uniform float burst;
uniform float rake;
uniform float slender;
float hash(vec3 p) {
  p=fract(p*vec3(.1277,.161,.119));
  p+=dot(p,p.yzx+19.19);
  return fract((p.x+p.y)*p.z);
}
float vapour(vec3 p){
  vec3 i=floor(p),f=fract(p);
  f=f*f*(3.-2.*f);
  vec2 e=vec2(0.,1.);
  return mix(mix(mix(hash(i),hash(i+e.yxx),f.x),mix(hash(i+e.xyx),hash(i+e.yyx),f.x),f.y),
             mix(mix(hash(i+e.xxy),hash(i+e.yxy),f.x),mix(hash(i+e.xyy),hash(i+e.yyy),f.x),f.y),f.z);
}
void main(){
  vec3 ray=normalize(port-eye);
  vec3 f=(mix(vec3(-1.,-1.,0.),vec3(1.),step(vec3(.0),ray))-port)/(ray+vec3(.0000001));
  float exitD=max(.001,min(f.x,min(f.y,f.z)));
  float rate=phase*(2.26+seed*.3);
  float stretch=.87+.035*sin(rate*13.7+seed)+.053*cos(rate*6.3+seed*2.);
  float stepD=exitD/float(SLICES);
  float jitter=fract(52.982*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))));
  vec3 pos=port+ray*(jitter*stepD);
  vec3 light=vec3(0.);
  float dt=stepD*mix(1.,slender,abs(ray.z));
  float thru=1.;
  for(int i=0;i<SLICES;i++){
    float t=pos.z/stretch;
    vec2 q=pos.xy;
    q.x-=rake*t*t;
    q.y-=.075*t*t;
    vec2 sway=vec2(sin(t*11.5-rate*3.3+seed),cos(t*16.3-rate*3.9+seed));
    q-=sway*(.014+.064*t);
    float r=length(q);
    float waist=(.23+.36*sin(min(1.,t)*2.68))*(1.-.84*smoothstep(.22,1.13,t));
    if(t<1.12 && r<waist*1.71){
      vec3 coord=vec3(q*vec2(6.95,6.54),t*5.17-rate*2.35)+seed;
      coord.xy+=.182*vec2(cos(t*12.74+rate*.56),sin(t*17.05-rate*.36));
      float n=vapour(coord)*.65+vapour(coord*2.48+vec3(-rate*.6,0.,0.))*.26+vapour(coord*4.7)*.09;
      float edge=(n-.48)*(.92+1.41*t);
      float flare=vapour(vec3(q*14.,t*3.-rate*3.4)+seed*.63);
      float seam=abs(fract(flare*2.41+edge*.73+t*.14)-.5);
      float streak=exp(-51.4*seam)*smoothstep(.025,.315,t)*step(flare,.721);
      float shell=r/waist+edge;
      float fade=(1.-smoothstep(.243,1.052,t+.29*edge))*(.784+.349*n);
      float shock=.1*cos(t*33.-rate*3.)*exp(-t*4.);
      float inner=(1.-smoothstep(.31,.78+shock,shell))*(1.-smoothstep(.035,.38,t+.076*edge));
      float tongue=smoothstep(.48,.87,flare)*smoothstep(.038,.31,t);
      float outer=1.-smoothstep(.105,1.21,shell);
      float wisp=exp(-abs(shell-.751)*17.6)*(1.-t*.375);
      float disk=smoothstep(.15,.53,n);
      vec3 gas=body*(outer*.117+disk*wisp*.65)+veil*(.01*outer+.32*wisp+.167*outer*t+1.69*tongue*outer)*disk;
      gas*=.342+smoothstep(.23,.63,n)*.939;
      gas+=hot*inner*(.72+disk*1.37);
      gas+=veil*outer*(streak*(.717+2.38*t)+.69*wisp)*burst;
      gas+=mix(veil,hot,.457)*smoothstep(.63,.91,flare)*(.36+.792*disk)*outer;
      // Keep a blue, nearly cylindrical injection cone just past the lip.
      gas+=hot*.911*(1.-smoothstep(.151,.206,r))*(1.-smoothstep(.079,.26,t));
      light+=thru*dt*gas*fade*.79;
      thru*=exp(-dt*fade*outer*1.63);
    }
    pos+=ray*stepD;
  }
  gl_FragColor=vec4(light*strength,1.);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
}`,Ky=[[[.009,1.33,6.7],[1.19,.019,3.4],[3.93,.067,5]],[[.186,3.4,6.5],[.007,.43,4.15],[.037,3.14,5.78]],[[.021,3.58,4.8],[.066,3.83,.083],[1.06,4.57,.018]],[[8.1,7.9,4.69],[4.6,.714,.008],[5.1,2.14,.018]]],_s=N,Jy=new _s(0,0,1);function Zm(i,e,t,n){let[a,r,s,o,c,l,d,f,h]=n,[p,b,g]=Ky[e],u=new _s(a,r,s),m={burst:{value:e===2?1.816:e===0?1.12:.731},phase:{value:0},seed:{value:t*2.193+e*.528},strength:{value:1},rake:{value:0},slender:{value:1},hot:{value:new _s(...p)},body:{value:new _s(...b)},veil:{value:new _s(...g)}},v=new Pt({transparent:!0,depthWrite:!1,blending:mo,uniforms:m,vertexShader:qy,fragmentShader:Xy,defines:{SLICES:e===3?18:26}}),M=new Tt(new La(2,2,1).translate(0,0,.5),v),_=new _s(o,c,l).normalize(),S=_.clone();return M.name="Plume "+t,M.visible=!1,M.position.copy(u).addScaledVector(_,-.012),M.renderOrder=3,i.add(M),function(w,x,y,A){if(M.visible=x>.022,!M.visible)return;let T=t*1.227,I=1+.058*Math.sin(w*56.37+T)+.101*Math.sin(w*29.62-T*.32),k=e===3,E=f*Math.pow(x,.729)*I*[1.11,1.04,1.25,1.147][e],L=d*[4.65,3.12,5.83,3.69][e]*(.52+.48*Math.sqrt(x));M.scale.set(L*h,L,E),m.slender.value=Math.min(5.9,E/L),m.phase.value=w,m.strength.value=(.537+x*.426)*(1-.331*A)*(1+.11*Math.cos(w*31+T)),k&&(S.copy(_),S.z+=.0131*y,S.normalize(),m.rake.value=Math.sign(-o)*Math.min(.26,y*.0069)),M.quaternion.setFromUnitVectors(Jy,S)}}var Qm=[[["Full beam",423,395,-2050,76,1,6,158,1],["Fog lamp",585,396,-2014,61,1,13,148,1],["Brake",527,631,2078,61,-1,-11,140,1],["Tail and brake",687,627,2029,65,-2,-30,146,1],["Reverse",527,712,2068,61,-1,-11,140,1],["Headlamps",526,705,-1972,0,0,0,175,1]],[["Headlamps",613,670,-1819,0,0,0,186,1],["Fog lamp",517,279,-1986,67,0,14,135,1],["Dual",514,587,2119,0,0,0,145,1],["Reverse",605,589,2107,0,0,0,115,1],["Plate lamp",292,423,2177,0,0,0,116,1]],[["Headlamps",649,680,-1808,0,0,0,184,1],["Position",650,519,-1921,0,0,0,120,1],["Tail and brake",633,714,2478,0,0,0,141,1],["Reverse",633,622,2467,0,0,0,141,1],["Plate lamp",93,729,2493,0,0,0,117,1]],[["Headlamps",684,590,-2080,0,0,0,168,1],["Full beam",325,585,-2178,60,0,2,171,1],["Position",715,336,-2073,0,0,0,97,1],["Fog lamp",430,319,-2126,68,0,4,143,1],["Reverse",451,698,2480,0,0,0,129,1],["Brake",627,701,2468,0,0,0,135,1],["Tail and brake",735,703,2437,44,1,-21,150,1],["Plate lamp",259,355,2431,0,0,0,103,1]],[["Headlamps",644,637,-1920,0,0,0,128,1],["Full beam",735,663,-1839,34,-1,5,120,1],["Position",534,598,-2016,64,2,14,105,1],["Position",705,622,-1941,67,20,49,104,1],["Brake",54,941,2287,49,1,-1,90,2],["Brake",482,885,2242,84,-12,-17,126,1],["Brake",686,859,2132,83,-11,-81,135,1],["Reverse",446,769,2257,54,0,-7,106,1],["Rear guides",580,771,2221,52,1,-23,119,1],["Rear guides",705,777,2126,52,4,-55,129,1],["Rear guides",768,806,2035,0,0,0,106,1],["Rear guides",484,870,2242,78,-12,-16,103,1],["Rear guides",679,845,2139,78,-9,-73,110,1]],[["Full beam",637,660,-2076,0,0,0,88,1],["Headlamps",745,676,-2046,0,0,0,86,1],["Daylight",657,732,-1964,45,19,28,152,1],["Daylight",755,764,-1924,51,9,13,166,1],["Plate lamp",175,523,2170,0,0,0,96,1],["Tail and brake",413,887,2211,83,-34,-19,134,1],["Tail and brake",595,805,2159,83,-10,-22,132,1],["Tail and brake",777,814,2088,79,11,-42,123,1],["Brake",633,815,2152,56,3,-18,100,1],["Brake",765,827,2091,56,7,-33,102,1],["Reverse",646,783,2142,47,3,-13,89,1]],[["Headlamps",646,702,-2325,0,0,0,95,1],["Daylight",603,705,-2326,85,-11,22,129,1],["Daylight",792,737,-2207,81,30,83,155,1],["Full beam",782,711,-2241,0,0,0,96,1],["Fog lamp",716,411,-2313,59,-3,27,80,1],["Rear guides",610,873,2574,89,-11,-19,176,1],["Rear guides",841,884,2444,78,22,-88,186,1],["Brake",698,861,2556,49,-1,-17,96,1],["Brake",824,863,2486,49,3,-42,102,1],["Reverse",564,919,2594,45,-4,-8,102,1]]];var Zy=`
uniform mat4 lensSpace;
uniform int sourceCount;
uniform vec4 lensCentre[14],lensAxis[14],ownBrake;
uniform vec3 lensEnergy[14];
vec3 lampReturn(vec3 toEye,vec3 normalView,vec3 pigment,float metal,float rough){
 if(sourceCount==0)return vec3(0.);
 vec3 world=cameraPosition-toEye*mat3(viewMatrix);
 vec3 P=(lensSpace*vec4(world,1.)).xyz;
 // Even the largest light cannot reach the middle of the passenger cell.
 if(abs(P.z)<1.06)return vec3(0.);
 vec3 N=normalize(mat3(lensSpace)*(normalView*mat3(viewMatrix)));
 vec3 V=normalize(mat3(lensSpace)*(toEye*mat3(viewMatrix)));
 if(P.x<0.){P.x=-P.x;N.x=-N.x;V.x=-V.x;}
 vec3 reflected=reflect(-V,N);
 float gloss=1.-.72*rough;
 vec3 base=vec3(.041)+min(pigment*1.18,vec3(.82))*(1.-.48*metal);
 vec3 bounce=vec3(0.);
 for(int i=0;i<14;i++){
    if(i>=sourceCount)break;
    vec4 C=lensCentre[i],span=lensAxis[i];
    if(P.z*C.z<0.)continue;
    vec3 D=C.xyz-P;
    // Closest point on the mirrored light segment. A zero half-vector
    // makes a circular bulb. span.w holds the guarded inverse square length.
    D+=span.xyz*clamp(-dot(D,span.xyz)*span.w,-1.,1.);
    float r2=dot(D,D);
    float d=r2*C.w;
    if(d>=2.6)continue;
    float attenuation=(1.-smoothstep(.16,2.6,d))/(1.+3.38*d);
    vec3 L=D*inversesqrt(.000048+r2);
    float incident=clamp(.147+.861*dot(N,L),.016,1.);
    // A strip has a broader highlight than a point. Use the intersection
    // closest to the reflection ray, then integrate a finite apparent width.
    vec3 perp=span.xyz-reflected*dot(span.xyz,reflected);
    vec3 toCentre=C.xyz-P;
    float t=clamp(-dot(perp,toCentre)/(dot(perp,perp)+.00008),-1.,1.);
    vec3 R=toCentre+t*span.xyz;
    float lobe=max(0.,dot(reflected,R)*inversesqrt(.00024+dot(R,R)));
    float spec=gloss*pow(lobe,4.+8.*gloss)*(.37+.45*metal);
    bounce+=lensEnergy[i]*(base*incident+vec3(spec))*attenuation;
 }
 return bounce;
}
`,Vh="getPointLightInfo( pointLight, geometryPosition, directLight );",$m=Qe.lights_fragment_begin;if(!$m.includes(Vh))throw Error("Check light integration against the installed Three.js revision");var Qy=$m.replace(Vh,Vh+`
  if(ownBrake.w>.0 && distance(pointLight.position,(viewMatrix*vec4(ownBrake.xyz,1.)).xyz)<.005){
    directLight.visible=false;
    directLight.color=vec3(0.);
  }`),Gh=i=>({value:Array.from({length:14},()=>new i)});function jh(i,e){let t=i.stops[0];return e.set(0,t[1]-.141,t[2]+.851)}function e0(i,e){let t=i.userData.rig,n={lensSpace:{value:new Ue},ownBrake:{value:new je(0,0,0,0)},sourceCount:{value:0},lensCentre:Gh(je),lensAxis:Gh(je),lensEnergy:Gh(N)},a=Qm[e-8].map(([l,d,f,h,p,b,g,u,m])=>{let v=new je(d*.001,f*.001,h*.001,1e6/(u*u)),M=new je(p*.001,b*.001,g*.001,1e6/Math.max(16,p*p+b*b+g*g));return{name:l,mid:v,dir:M,mat:null,gain:(m===2?.66:1)*(l==="Plate lamp"?.042:l==="Brake"?.207:.158)}}),r=jh(t,new N),s=new N;function o(l){for(let h of a)h.name===l.name&&(h.mat=l);if(!l.isMeshStandardMaterial)return;let d=l.onBeforeCompile.bind(l),f=l.customProgramCacheKey();l.customProgramCacheKey=()=>f+"-strip-lights-1",l.onBeforeCompile=(h,p)=>{d(h,p),Object.assign(h.uniforms,n),h.fragmentShader=Zy+h.fragmentShader.replace("#include <lights_fragment_begin>",Qy).replace("#include <opaque_fragment>",`
        outgoingLight+=lampReturn(vViewPosition,normal,diffuseColor.rgb,metalnessFactor,roughnessFactor);
        #include <opaque_fragment>`)}}function c(l,d,f,h){let p=0;if(n.ownBrake.value.w=0,d){n.lensSpace.value.copy(i.matrixWorld).invert(),f.z>.013&&(s.copy(r).applyMatrix4(i.matrixWorld),n.ownBrake.value.set(s.x,s.y,s.z,1));for(let b of a){let g=b.mat;if(!g?.emissive||g.emissiveIntensity<=1e-4)continue;let u=g.emissive,m=b.gain*(.28+.86*h)*Math.sqrt(g.emissiveIntensity);n.lensEnergy.value[p].set(u.r*m,u.g*m,u.b*m),n.lensCentre.value[p].copy(b.mid),n.lensAxis.value[p].copy(b.dir),p++}}n.sourceCount.value=p}return{attach:o,update:c}}var $y=`
 uniform mat4 shellSpace;
 uniform int fixtureCount;
 uniform vec4 fixturePos[14],fixtureTint[14],fixturePower;
 vec3 reflectedLamps(vec3 posV,vec3 nV,vec3 pigment,float metal,float r){
   if(fixtureCount==0)return vec3(.0);
   vec3 posW=cameraPosition-posV*mat3(viewMatrix);
   vec3 Q=(shellSpace*vec4(posW,1.)).xyz;
   vec3 N=normalize(mat3(shellSpace)*(nV*mat3(viewMatrix)));
   vec3 V=normalize(mat3(shellSpace)*(posV*mat3(viewMatrix)));
   float side=Q.x>=0.?1.:-1.;
   vec3 rays=vec3(0.);
   vec3 bounce=vec3(.07)+min(pigment*1.24,vec3(.883));
   float finish=1.-r*.76;
   for(int k=0;k<14;k++){
      if(k>=fixtureCount)break;
      vec4 tone=fixtureTint[k];
      float power=tone.a<.5?fixturePower.x:(tone.a<1.5?fixturePower.y:(tone.a<2.5?fixturePower.z:fixturePower.w));
      if(power<.01)continue;
      vec4 mount=fixturePos[k];
      vec3 C=mount.xyz;
      if(mount.w<0.)C.x*=side;
      vec3 d=C-Q;
      float z=dot(d,d);
      float a=z/(mount.w*mount.w);
      if(a>=2.18)continue;
      float falloff=(1.-smoothstep(.0,2.18,a))/(1.+3.26*a);
      vec3 L=d*inversesqrt(z+.0000115);
      float incidence=dot(N,L);
      float broad=clamp(.41+.72*incidence,.047,1.);
      float highlight=max(0.,dot(reflect(-V,N),L));
      float specular=falloff*finish*pow(highlight,5.+19.*finish)*(1.37+.97*metal);
      rays+=tone.rgb*(power*(bounce*broad*falloff+specular));
   }
   return rays;
 }
`,t0=()=>({value:Array.from({length:14},()=>new je)});function n0(i,e){if(e>=8)return e0(i,e);let t=i.userData.rig;if(!t.lamps.length&&!t.neon.length&&!t.stops.length&&!t.jets.length)return null;let n={fixturePower:{value:new je},fixturePos:t0(),fixtureTint:t0(),fixtureCount:{value:0},shellSpace:{value:new Ue}},a=0,r=(c,l,d,f,h,p,b=0,g=!0)=>{if(a>=14)throw Error("Vehicle emitter limit");let u=new Pe(h);n.fixtureTint.value[a].set(u.r*p,u.g*p,u.b*p,b),n.fixturePos.value[a++].set(c,l,d,g?-f:f)};for(let[c,l,d,f,h,p]of t.neon){if(c<0||Math.abs(c)<.045)continue;let b=e===1&&f==="b20efb";r(c,l,d+(d>1.1?.032:0),h*(b?1.35:1.26),"#"+f,p*(b?.846:.53))}if(e===0&&(r(.436,1.023,1.337,.575,14237183,.619),r(.603,1.238,2.176,.287,16387071,.581),r(.725,1.035,.48,.255,13306879,.44)),e===1&&(r(.037,.763,1.511,.311,12979711,.54),r(.931,1.966,1.496,.513,60159,.68)),e===2&&(r(.553,2.459,1.283,.421,3538829,.798),r(.534,1.493,1.264,.428,1834886,.828),r(.541,2.052,1.422,.365,1623944,.359),r(.426,.337,-2.14,.876,11020287,.348)),t.lamps.length){let[c,l,d,f,h,p]=t.lamps[0];r(c+f*.057,l+h*.057,d+p*.057,.249,e===3||e===6||e>=8&&e<=11?16765578:12114175,.546,1)}if(t.stops.length){let[c,l,d]=t.stops[0];r(c,l,d+.056,.325,16720905,.745,2)}if(t.jets.length){let[c,l,d]=t.jets[0];e===3?(r(c+.127,l+.17,d-.176,.918,16746026,1.75,3),r(c+.01,l-.066,d-.176,.531,16765553,.855,3)):r(c,l,d+.117,.574,[11344895,2148351,1441656][e],.973,3,t.jets.length>1)}function s(c){if(!c.isMeshStandardMaterial||c.name==="Gaze"||c.name==="Eyelid assembly"||c.name==="Windshield portrait")return;let l=c.onBeforeCompile.bind(c),d=c.customProgramCacheKey();c.customProgramCacheKey=()=>d+"-spill",c.onBeforeCompile=(f,h)=>{l(f,h),Object.assign(f.uniforms,n),f.fragmentShader=$y+f.fragmentShader.replace("#include <opaque_fragment>",`
       outgoingLight+=reflectedLamps(vViewPosition,normal,diffuseColor.rgb,metalnessFactor,roughnessFactor);
       #include <opaque_fragment>`)}}function o(c,l,d,f){n.fixtureCount.value=l?a:0,l&&(n.shellSpace.value.copy(i.matrixWorld).invert(),n.fixturePower.value.set(d.x*(.234+.962*f),d.y*(.21+.82*f),d.z*(.816+.43*f)+d.y*.23,d.w*(.963+.141*Math.sin(47*c))))}return{attach:s,update:o}}var Wh=_t.clamp,qh=i=>new Pe(i),Xh=N,e_=[13631743,52479,1441657,16740628,16728064,15001599,16771274,4701439],t_=[13230079,10998783,13819903,16764801,16777215,16054015,16768401,16777215,16767122,16766103,16762241,16767643,16775406,14741759,14871807],n_=[12261119,2255871,6553362,16740890],i0=[1.66,.463,1.45,.646,.904,1.16,.668,.857];function Kh(i,e,t){i.customProgramCacheKey=()=>e,i.onBeforeCompile=t}function i_(i,e){Kh(i,"speaker",t=>{t.uniforms.dial=e,t.vertexShader=`varying vec2 bars;
`+t.vertexShader.replace("#include <begin_vertex>",`#include <begin_vertex>
   float cell=floor(uv.y*80.);
   bars=vec2(floor(cell/16.),(mod(cell,16.)+.5)/16.);`),t.fragmentShader=`varying vec2 bars; uniform float dial;
`+t.fragmentShader.replace("#include <emissivemap_fragment>",`#include <emissivemap_fragment>
   float j=bars.x;
   float h=.44+.114*cos(dial*7.-j*1.37)+.169*sin(dial*6.71+j*1.07)+.24*pow(.5+.5*cos(dial*13.57),3.)+.13*cos(dial*11.3+j);
   float lit=step(floor(bars.y*16.),floor(h*16.));
   totalEmissiveRadiance*=lit;
   diffuseColor.rgb*=.024+.976*lit;`)})}function a_(i,e){Kh(i,"portrait",t=>{t.uniforms.look=e,t.vertexShader=`uniform vec3 look;
`+t.vertexShader.replace("#include <uv_vertex>",`#include <uv_vertex>
   vMapUv.x+=look.x+(vMapUv.y-.5)*look.y;
   vMapUv.y=.5+(vMapUv.y-.5)*look.z;`)})}function r_(i,e,t,n){Kh(i,"two-stage",a=>{a.uniforms.luminous=e,a.vertexShader=`varying vec3 pointLocal;
`+a.vertexShader.replace("#include <project_vertex>",`#include <project_vertex>
 pointLocal=position;`),a.fragmentShader=`varying vec3 pointLocal;
uniform vec4 luminous;
`+a.fragmentShader.replace("#include <aomap_fragment>",`#include <aomap_fragment>
     vec3 p=pointLocal;
     float fade=clamp(1.-length(fwidth(p))*212.,0.,1.);
     vec3 m=fract(floor(p*597.)*.1031);
     m+=dot(m,m.yzx+33.33);
     float grain=fract((m.x+m.y)*m.z);
     reflectedLight.directSpecular*=1.+fade*(grain-.5)*.237;
     reflectedLight.indirectSpecular*=1.+fade*(grain-.5)*.186;
     vec3 bounce=luminous.rgb*exp(-max(.03,p.y)*6.3);
     totalEmissiveRadiance+=bounce*(.057+diffuseColor.rgb*.46);
     float ledge=max(0.,.43-p.y)*smoothstep(1.51,2.,p.z);
     totalEmissiveRadiance+=luminous.rgb*ledge*luminous.w;
   `),Ym(a,t,n)})}function a0({body:i,id:e,wheels:t,root:n}){let a=i.userData.rig;if(!a?.jets||!a?.lamps)throw Error("Please use the matching Apex Run masters");let r=qh(t_[e]),s=qh(n_[e]||0),o=qh(e_[e]||0),c={value:new je(0,0,0,0)},l={value:0},d={value:new Xh(0,0,1)},f={value:new je},h=n0(i,e),p=[],b=new Set,g=new Map;n.traverse(k=>{if(!k.isMesh)return;k.morphTargetInfluences?.length>=2&&p.push(k.morphTargetInfluences);let E=k.material;E.name==="Eyelid assembly"&&b.add(k.morphTargetInfluences),g.has(E.name)||g.set(E.name,new Set),!g.get(E.name).has(E)&&(g.get(E.name).add(E),E.name==="Equalizer"&&i_(E,l),E.name==="Gaze"&&(a_(E,d),E.roughness=.5,E.clearcoat=0,E.specularIntensity=.38),E.name==="Pearl base and lacquer"&&r_(E,f,e,c),h?.attach(E),E.transparent&&(E.depthWrite=!1,E.forceSinglePass=!0))});let u=a.jets.map((k,E)=>Zm(i,e,E,k)),m=i.getObjectByName("Deck"),v=i.getObjectByName("Inlay"),M=i.getObjectByName("Butterflies"),_=i.getObjectByName("Blower_pulley"),S=["PodL","PodR"].map(k=>i.getObjectByName(k)).filter(Boolean),w=-1,x=-1,y=(k,E)=>{let L=g.get(k);if(L)for(let F of L)F.emissiveIntensity=E},A=new Xh,T=new je,I={trim:o,lampColor:r,jetColor:s,rig:a,amp:T,full:!1,reverse:!1,fog:!1};return I.update=(k,E,L,F,z,U,V,G,q,te=0,ie=0,Le,K=!1)=>{c.value.fromArray(Le);let ce=U?V===2?1:0:F[14],he=U?V===1?.98:V===2?.24:0:z[0],Ee=e>=4?0:U?V===1?.94+.05*Math.sin(20*E):0:z[3];I.full=q===2,I.reverse=e>=8&&(U?V===3:F[15]<0);let le=$p(e,q,L);if(S.length){let fe=+(le>0);x<0||x>E||!G?w=fe:w+=Wh(fe-w,-Math.min(.24,(E-x)/.58),Math.min(.24,(E-x)/.51)),x=E,I.moving=w!==fe,I.raised=w;for(let et of S)et.rotation.x=-.931*(1-w*w*(3-2*w)),et.visible=w>.004;le*=_t.smoothstep(w,.64,.991)}let Te=q===0?0:.52+.48*L;I.fog=!!(K&&le&&!I.full&&g.has("Fog lamp"));let ht=e<8?ce:+(ce>.013);T.set(e<3?Te:0,a.lamps.length?le:0,a.stops.length?ht:0,Ee),e>=8?em(e,q,L,le,ce,I.reverse,I.fog,y):(y("Headlamps",le*(2.8+4.3*L)*(I.full?1.39:1)),y("Tail and brake",le*(.75+1.81*L)+ce*9.8)),y("Side markers",le*3.8),y("Accent LEDs",Te*(3.4+L*2.53)),y("Cabinet lights",Te*(2.9+L*1.89)),y("Acoustic trim",Te*(1.19+2.68*L)),y("Equalizer",Te*5.8);let re=(e<3?Te:0)*(.39+1.65*L);if(f.value.set(o.r*re,o.g*re,o.b*re,Ee*1.31),l.value=E,m){let fe=_t.smoothstep(ie,.3,.85);y("Tail on deck",ce*10.76*fe),y("Tail at roof",ce*10.76*(1-fe)),m.rotation.x=.718*(1-ie),v.rotation.x=-1.14*(1-ie**1.26)}M&&(M.rotation.x=1.411*he),_&&(_.rotation.z=U?E*(11+he*38):z[5]);let ze=U?V===2?.94:V===1?.4:0:z[6],it=U?V===2?0:V===1?.22:.45:z[7],Fe=E+e*3.714,nt=Math.floor(Fe/6.643),Ce=Fe-nt*6.643-(1.561+Math.sin(nt*12.135+e*4.673)*1.42),He=te===4?1:U||!G?0:_t.smoothstep(Ce,0,.068)*(1-_t.smoothstep(Ce,.087,.201));for(let fe of p){let et=b.has(fe)?1-He:1;fe[0]=et*(te?+(te===2):ze),fe[1]=et*(te?+(te===3):it),fe[e===1?3:2]=He,e===1&&(fe[2]=Te*(.48+.434*Math.sin(48*E)*(.46+.25*he+.21*Math.sin(8.32*E))))}if(G&&e<8){A.copy(k.position),n.worldToLocal(A);let fe=Wh(A.x/(Math.abs(A.z)+.95),-1,1),et=Wh((A.y-a.gaze[1])/(Math.abs(A.z)+.96),-.16,.68),Rt=U?fe*.055:z[8];d.value.set(Rt/2.25,fe*i0[e]*.378,1+et*i0[e]*.68)}h?.update(E,G,T,L);for(let fe of u)fe(E,G?Ee:0,U?32:F[2],L)},I}function r0(i){let e=[],t=[];for(let r=0;r<2;r++){let s=new pa(16777215,0,49,.442,.67,1.67),o=new sr(16777215,0,4.21,1.88);i.add(s,s.target,o),e.push(s),t.push(o)}let n=new Xh;function a(r,s,o,c,l){r.position.set(o,c,l).applyMatrix4(s.body.matrixWorld)}return function(r,s,o,c){let l=[],d=[];for(let f of r){let{rig:h,amp:p}=f.driver,b=n.subVectors(s,f.root.position).lengthSq();b>7300||(f.body.updateWorldMatrix(!0,!1),h.lamps.length&&p.y>.001&&l.push({near:b,car:f}),p.w>.008?d.push({car:f,rank:b-24,type:1}):p.z>.01?d.push({car:f,rank:b-6,type:2}):p.x>.01&&d.push({car:f,rank:b,type:3}))}l.sort((f,h)=>f.near-h.near),d.sort((f,h)=>f.rank-h.rank);for(let f=0;f<2;f++){let h=e[f],p=t[f];if(h.intensity=p.intensity=0,l[f]){let b=l[f].car,{amp:g,rig:u,lampColor:m}=b.driver,v=u.lamps[0];a(h,b,0,v[1],v[2]-.19);let{full:M,fog:_}=b.driver;a(h.target,b,M?0:.52,M?.08:-.36,v[2]-(M?31:13)),h.angle=M?.284:_?.509:.442,h.distance=M?83:49,h.intensity=g.y*(13+c*51)*(M?2.65:1),h.color.copy(m)}if(d[f]){let{car:b,type:g}=d[f],{amp:u,rig:m,jetColor:v,trim:M}=b.driver;if(g===1){let _=b.id===3;p.color.copy(v);let S=m.jets[0],w=m.jets.length===1?S[0]:0;a(p,b,w,_?.577:S[1]+.067,_?-.227:S[2]+.727),p.intensity=u.w*(_?2.83:.719)*(1+.15*Math.sin(49*o))}else g===2?(p.color.setHex(16717571),jh(m,p.position).applyMatrix4(b.body.matrixWorld),p.intensity=u.z*.476):(p.color.copy(M),a(p,b,0,.08,0),p.intensity=u.x*(.52+c*.42))}}}}var pn=i=>document.getElementById(i),{clamp:Jh,degToRad:Yh,radToDeg:s0}=_t,s_=[-.716,.367,.59],Kl=[["Circuit","Zandvoort at night",s_,71,"18 Dec 2026   \u2022   23:00 CET   \u2022   NASA SVS and ESA Gaia"],["Moon","Waxing gibbous",za.moon.direction,.886,"NASA LRO   \u2022   67% illuminated   \u2022   376,338 km"],...za.deep.map(i=>[i.id,i.label,i.direction,i.field*1.38,(i.id==="M31"?"GALEX ultraviolet":"NASA / ESA Hubble")+"   \u2022   "+i.credit.replace(/^NASA, ESA, /,"")]),["North","Northern sky",za.basis[2],78,"North celestial pole   \u2022   XHIP and ESA Gaia"],["Milky Way","The winter Milky Way",new N().fromArray(za.basis[2]).multiplyScalar(.755).addScaledVector(new N().fromArray(za.basis[1]),.655).normalize().toArray(),67,"NASA Scientific Visualization Studio   \u2022   Gaia DR2"]];function o0(i,e,t){let n={open:!1,hidden:!1,preset:0},a=new N(0,1,0),r=pn("lookout"),s=pn("destinations"),o=pn("scene"),c=0,l=0,d=1,f=0,h,p=new Map,b=new N,g=()=>{let v=((s0(c)-.6698)%360+360)%360;pn("bearing").textContent=v.toFixed(1)+"\xB0 AZ     "+s0(l).toFixed(1)+"\xB0 ALT     "+d.toFixed(d<2?2:1)+"\xB0 FOV",pn("skyIn").disabled=d<=.07,pn("skyOut").disabled=d>=98,i()};function u(){let[,v,M,_,S]=Kl[n.preset];c=Math.atan2(M[0],-M[2]),l=Math.asin(M[1]/Math.hypot(...M)),d=_*(_<3&&innerWidth<innerHeight?Math.min(innerHeight/innerWidth*1.2,3.6):1),pn("opticName").textContent=v,pn("opticNote").textContent=S,[...s.children].forEach((w,x)=>w.setAttribute("aria-pressed",x===n.preset?"true":"false")),g()}n.select=v=>{n.preset=(v+Kl.length)%Kl.length,u()},Kl.forEach(([v],M)=>{let _=document.createElement("button");_.textContent=v,_.onclick=()=>n.select(M),s.append(_)});function m(v){d=Jh(d*v,.07,98),g()}n.enter=()=>{n.open||(f=e(),t(2),n.open=!0,n.hidden=!1,h=document.activeElement,r.hidden=!1,pn("menu").hidden=!0,o.style.cursor="grab",pn("closeSky").focus({preventScroll:!0}),n.select(0))},n.leave=()=>{n.open&&(p.clear(),n.open=n.hidden=!1,t(f),r.hidden=!0,pn("smallSky").hidden=!0,pn("menu").hidden=!1,o.style.cursor="",h?.focus?.({preventScroll:!0}),i())},n.toggle=()=>{n.hidden=r.hidden=!n.hidden,pn("smallSky").hidden=!n.hidden,i()},pn("smallSky").onclick=n.toggle,pn("skyIn").onclick=()=>m(.625),pn("skyOut").onclick=()=>m(1.6),pn("centreSky").onclick=u,pn("hideSky").onclick=n.toggle,pn("closeSky").onclick=n.leave,n.key=(v,M)=>{if((v==="Space"||v==="Enter")&&document.activeElement.tagName==="BUTTON"){document.activeElement.click();return}(v==="ArrowRight"||v==="ArrowLeft")&&n.select(n.preset+(v==="ArrowRight"?1:-1)),(v==="Equal"||v==="ArrowUp")&&m(.625),(v==="Minus"||v==="ArrowDown")&&m(1.6),v==="KeyH"&&n.toggle(),v==="KeyR"&&u(),(v==="Escape"||v==="KeyN")&&n.leave(),v!=="Tab"&&!M.ctrlKey&&!M.metaKey&&M.preventDefault()},o.addEventListener("pointerdown",v=>{n.open&&(o.setPointerCapture(v.pointerId),p.set(v.pointerId,[v.clientX,v.clientY]),o.style.cursor="grabbing")}),o.addEventListener("pointermove",v=>{if(!n.open||!p.has(v.pointerId))return;let[M,_]=p.get(v.pointerId);if(p.set(v.pointerId,[v.clientX,v.clientY]),p.size===2){let[,w]=Array.from(p.entries()).find(([A])=>A!==v.pointerId),x=Math.hypot(M-w[0],_-w[1]),y=Math.hypot(v.clientX-w[0],v.clientY-w[1]);Math.min(x,y)>6&&m(x/y);return}let S=2*Math.tan(Yh(d)*.5)/innerHeight;c-=(v.clientX-M)*S/Math.max(.011,Math.cos(l)),l=Jh(l+(v.clientY-_)*S,Yh(-16),Yh(89.95)),g()});for(let v of["lostpointercapture","pointerup","pointercancel"])o.addEventListener(v,M=>{n.open&&(p.delete(M.pointerId),p.size||(o.style.cursor="grab"))});return o.addEventListener("wheel",v=>{n.open&&(v.preventDefault(),m(Math.exp(Jh(v.deltaY*(v.deltaMode===1?.038:.00186),-.54,.54))))},{passive:!1}),n.pose=(v,M)=>{v.clearViewOffset(),v.up.copy(a),v.fov=d,v.position.copy(M.at(1.2,4.7,0));let _=Math.cos(l);b.set(_*Math.sin(c),Math.sin(l),-_*Math.cos(c)).add(v.position),v.lookAt(b),v.updateProjectionMatrix()},n}var pt=i=>document.getElementById(i),Ms=_t.clamp,o_=[[-.35,.413,2.04,2.61,.106,3.24],[0,1.107,1.51,3.05,.09,4.01],[.38,2.16,1.22,2.49,.127,5.24],[1.23,.54,-.142,1.98,.1,3.2],[-.892,.734,.645,-1.16,.078,4.36],[.6,.684,-1.86,.391,.121,2.76],[0,.719,-2.42,.193,.069,3.46],[.91,.817,-.096,1.32,.045,5.11],[.533,.627,-1.83,.491,.243,2.63],[.261,.864,1.797,2.54,.252,3.48],[.79,.382,-1.203,1.136,.111,2.41],[.15,.692,-1.97,.367,.268,3.63],[.796,.534,-.83,1.337,.124,3.28],[.713,.691,1.395,2.157,.279,3.87],[.643,.673,-2.21,.546,.171,3.57]],c_=[.712,1.03,1.26,.844,.772,.705,.803,.918,.663,.681,.733,.73,.684,.681,.743],l_=[8.57,8.28,9.58,9.01,8.47,8.16,8.6,8.97,8.32,8.01,8.52,9.08,8.18,8.65,9.33];function c0(i,e,t=()=>{}){let n={wear:0,open:!1,hidden:!1,drag:!1,lid:0,travel:0,wardrobe:0,expression:0,demo:0,lights:-1,preset:0,angle:.73,elevation:.116,zoom:1,target:new N,id:0},a=new Map,r=d=>!d.closest("button,input,summary,details,footer,header,#overlay,#hud,#load"),s=()=>{pt("hud").hidden&&(pt("menu").hidden=n.open),pt("viewer").hidden=!n.open||n.hidden,pt("reveal").hidden=!(n.hidden&&n.open),pt("finish").textContent=["Clean","Race wear","Gravel"][n.wear],pt("finish").setAttribute("aria-pressed",n.wear?"true":"false"),pt("engine").textContent=n.demo===1?"Revving":n.demo===2?"Braking":n.demo===3?"Reverse":"Idle",pt("engine").setAttribute("aria-pressed",String(n.demo!==0)),pt("expression").hidden=n.id>=8,document.querySelector('[data-view="3"]').textContent=n.id>=8?"Nose":"Face",pt("expression").textContent=["Auto face","Neutral","Focus","Smile","Blink"][n.expression],pt("deck").hidden=n.id!==5,pt("deck").textContent=n.lid?"Spoiler up":"Spoiler down",pt("deck").setAttribute("aria-pressed",String(!!n.lid)),pt("wardrobe").hidden=n.id!==6,pt("wardrobe").textContent=["Whitewalls","Red wheels","Hornet 51","Pit chief"][n.wardrobe],pt("circuit").textContent=pr[n.lights+1],pt("panelName").textContent=pt("name").textContent,pt("scene").style.cursor=n.open?"grab":"",i()};function o(d=0){let f=n.id;n.preset=d;let[h,p,b,g,u,m]=o_[f];n.target.set(0,c_[f],0),n.angle=.703,n.elevation=.123,n.zoom=1,n.base=l_[f],d===1&&(n.angle=f===3?2.13:2.61,n.elevation=.143,n.base*=f<=3?1.26:1.04,n.target.z=f<3?.76:0),d===2&&(n.target.set(h,p,b),n.angle=g,n.elevation=u,n.base=m),d===3&&(n.target.y=[.702,.944,.91,.951,.812,.783,.912,.841,.624,.64,.646,.609,.63,.632,.665][f],n.target.z=-1.14,n.angle=f===3?.342:.061,n.base=[4.59,4.54,4.71,5.01,4.88,4.55,5.09,5.04,4.67,4.64,4.76,5.27,4.87,5.23,5.36][f],n.elevation=.088),d===4&&(n.angle=1.57,n.elevation=1.569,n.base=9.71),d===5&&(n.angle=1.57,n.elevation=.04,n.base=[8.21,7.67,8.46,8.85,8.43,7.67,9.36,9.43,8.42,8.39,8.92,9.21,8.33,8.68,9.86][f]),document.querySelectorAll("[data-view]").forEach(v=>v.setAttribute("aria-pressed",String(+v.dataset.view===n.preset))),s()}n.commit=d=>{n.id=d,n.demo=0,o()},n.enter=()=>{n.open=!0,n.hidden=!1,o()},n.leave=()=>{n.open=!1,n.hidden=!1,n.demo=0,o()},n.pose=(d,f,h,p,b=0)=>{let g=p<1,u=n.target,m=n.base*n.zoom,v=Math.sin(n.angle)*Math.cos(n.elevation),M=b+u.x,_=v>0?(6.09-M)/Math.max(1e-4,v):(-10.37-M)/Math.min(-1e-4,v),S=Math.min(m,Math.max(.2,_)),w=f.at(b).addScaledVector(f.r,u.x).addScaledVector(f.u,u.y).addScaledVector(f.f,-u.z),x=Math.cos(n.angle)*Math.cos(n.elevation)*S,y=Math.max(.138-u.y,Math.sin(n.elevation)*S);d.fov=2*Math.atan(Math.min(1.57,Math.max(.26,.399/p)*m/S))*180/Math.PI,d.up.copy(f.u),d.position.copy(w).addScaledVector(f.r,v*S).addScaledVector(f.f,x).addScaledVector(f.u,y),d.lookAt(w),n.hidden||d.setViewOffset(innerWidth,innerHeight,0,-innerHeight*(g?.035:.024),innerWidth,innerHeight)},n.effects=()=>{n.demo=(n.demo+1)%(n.id>=8?4:3),s()},pt("deck").onclick=()=>{n.lid=1-n.lid,(n.preset===0||n.preset===2||n.preset===3)&&(n.target.set(.06,.813,1.964),n.base=2.43,n.angle=2.852,n.elevation=.264,n.zoom=1,n.preset=6,document.querySelectorAll("[data-view]").forEach(d=>d.setAttribute("aria-pressed","false"))),s()},n.slide=d=>{let f=n.lid-n.travel;return f?(n.travel+=Math.sign(f)*Math.min(Math.abs(f),d/(n.lid?1.26:1.54)),Math.abs(n.lid-n.travel)<1e-6&&(n.travel=n.lid),!0):!1},pt("finish").onclick=()=>{n.wear=(n.wear+1)%3,s()},pt("wardrobe").onclick=()=>{n.wardrobe=(n.wardrobe+1)%4,s()},pt("expression").onclick=()=>{n.expression=(n.expression+1)%5,s()},n.toggle=()=>{n.hidden=!n.hidden,s()},n.lamp=()=>{n.lights=(n.lights+2)%pr.length-1,t(n.lights),s()},document.querySelectorAll("[data-view]").forEach(d=>d.onclick=()=>o(+d.dataset.view)),pt("inspect").onclick=n.enter,pt("back").onclick=n.leave,pt("reveal").onclick=pt("hide").onclick=n.toggle,pt("engine").onclick=n.effects,pt("circuit").onclick=n.lamp,pt("prev").onclick=()=>e(n.id-1),pt("next").onclick=()=>e(n.id+1);function c(d){n.zoom=Ms(n.zoom*d,.28,1.64),i()}pt("in").onclick=()=>c(.84),pt("out").onclick=()=>c(1.19),addEventListener("wheel",d=>{!n.open||!r(d.target)||(d.preventDefault(),c(Math.exp(Ms(d.deltaY,-128,128)*.0017)))},{passive:!1}),addEventListener("pointerdown",d=>{!n.open||!r(d.target)||(a.set(d.pointerId,[d.clientX,d.clientY]),n.drag=!0,pt("scene").setPointerCapture(d.pointerId),pt("scene").style.cursor="grabbing")}),addEventListener("pointermove",d=>{if(!n.open||!a.has(d.pointerId))return;let[f,h]=a.get(d.pointerId);if(a.set(d.pointerId,[d.clientX,d.clientY]),a.size>1){let[p,b]=Array.from(a.entries()).find(([g])=>g!==d.pointerId)[1];c(Math.hypot(p-f,b-h)/Math.max(1,Math.hypot(p-d.clientX,b-d.clientY)))}else if(d.shiftKey||d.buttons===2){let p=n.zoom*n.base*69e-5;n.target.y=Ms(n.target.y+(d.clientY-h)*p,.12,2.93),n.target.x=Ms(n.target.x+(d.clientX-f)*Math.cos(n.angle)*p,-2,2),n.target.z=Ms(n.target.z+(d.clientX-f)*Math.sin(n.angle)*p,-3,3)}else n.angle+=(d.clientX-f)*.009,n.elevation=Ms(n.elevation+(d.clientY-h)*.007,-.18,1.569);i()}),addEventListener("contextmenu",d=>{n.open&&d.preventDefault()});function l(d){a.delete(d.pointerId),a.size||(n.drag=!1,pt("scene").style.cursor=n.open?"grab":"")}for(let d of["pointerup","pointercancel","lostpointercapture"])addEventListener(d,l);return n}var d_=new Float64Array(1),o4=new Int32Array(d_.buffer);function Zh(i,e){if(e===lh)return console.warn("THREE.BufferGeometryUtils.toTrianglesDrawMode(): Geometry already defined as triangles."),i;if(e===ps||e===To){let t=i.getIndex();if(t===null){let r=[],s=i.getAttribute("position");if(s!==void 0){for(let o=0;o<s.count;o++)r.push(o);i.setIndex(r),t=i.getIndex()}else return console.error("THREE.BufferGeometryUtils.toTrianglesDrawMode(): Undefined position attribute. Processing not possible."),i}let n=t.count-2,a=[];if(e===ps)for(let r=1;r<=n;r++)a.push(t.getX(0)),a.push(t.getX(r)),a.push(t.getX(r+1));else for(let r=0;r<n;r++)r%2===0?(a.push(t.getX(r)),a.push(t.getX(r+1)),a.push(t.getX(r+2))):(a.push(t.getX(r+2)),a.push(t.getX(r+1)),a.push(t.getX(r)));return a.length/3!==n&&console.error("THREE.BufferGeometryUtils.toTrianglesDrawMode(): Unable to generate correct amount of triangles."),i.setIndex(a),i.clearGroups(),i}else return console.error("THREE.BufferGeometryUtils.toTrianglesDrawMode(): Unknown draw mode:",e),i}var Ti=[{id:8,make:"Porsche",name:"944 Turbo S",model:"1988 \xB7 2.5 turbo",paint:"Guards Red",hex:"#c61913",power:250,unit:"PS",kW:183.87469,powerRPM:6e3,torqueNm:350,peakFrom:4e3,peakTo:4e3,weight:1360,weightUnit:"kerb",front:50.7,balanceSource:"series estimate",drivetrain:"RWD",gearbox:"AOR 5-speed",gears:[3.5,2.058824,1.4,1.03448,.82857],finalDrive:3.375,topKmh:261,zero100:6,engineRef:"c944data",gearRef:"v944share",idle:850,launch:3250,shift:6500,limiter:6820,shiftTime:.25,eff:.9,lag:.209,turboLoss:.143,coast:.017,nominalSplit:0,cdA:.582,fDown:.043,rDown:.082,cgHeight:.472,freqF:1.63,freqR:1.79,grip:1.09,rolling:.015,torqueSamples:[[0,133.51],[850,169],[2142,210],[3339,335],[4e3,350],[6e3,292.64565],[6820,238],[6920,0]],traction:.912},{id:9,make:"Porsche",name:"911 Turbo S",model:"1988 \xB7 930 WLS",paint:"Guards Red",hex:"#bb140d",power:330,unit:"PS",kW:242.71459,powerRPM:5750,torqueNm:432,peakFrom:4e3,peakTo:4e3,weight:1335,weightUnit:"kerb",front:40,balanceSource:"estimate",drivetrain:"RWD",gearbox:"930/36 4-speed",gears:[2.25,1.304,.893,.625],finalDrive:4.22,topKmh:270,zero100:5,engineRef:"b / d930d",gearRef:"g930ratio",idle:890,launch:3150,shift:6400,limiter:6700,shiftTime:.29,eff:.888,lag:.36,turboLoss:.265,coast:.018,nominalSplit:0,cdA:.693,fDown:.014,rDown:.061,cgHeight:.494,freqF:1.52,freqR:1.77,grip:1.09,rolling:.016,torqueSamples:[[0,135.88],[890,172],[2165,233],[3347,390],[4e3,432],[5750,403.08758],[6700,308],[6800,0]],traction:1.023},{id:10,make:"Aston Martin",name:"DB5",model:"1964 \xB7 4.0 straight-six",paint:"Silver Birch",hex:"#acaeae",power:282,unit:"bhp",kW:210.28736,powerRPM:5500,torqueNm:379.629,peakFrom:4500,peakTo:4500,weight:1468,weightUnit:"kerb",front:52.5,balanceSource:"estimate",drivetrain:"RWD",gearbox:"ZF 5-speed",gears:[2.907,1.76,1.226,1,.839],finalDrive:3.77,topKmh:238,zero100:6.6,engineRef:"am-db5",gearRef:"cdbdata",idle:760,launch:2670,shift:5710,limiter:6120,shiftTime:.35,eff:.887,lag:0,turboLoss:0,coast:.022,nominalSplit:0,cdA:.816,fDown:-.096,rDown:-.081,cgHeight:.541,freqF:1.35,freqR:1.5,grip:.927,rolling:.018,torqueSamples:[[0,190.39],[760,241],[2293,306],[3715,352],[4500,379.629],[5500,365.10844],[6120,316],[6220,0]],traction:1.007},{id:11,make:"Aston Martin",name:"V8 Vantage \u201977",model:"1977 \xB7 5.3 V540",paint:"Cumberland Grey",hex:"#63676b",power:375,unit:"bhp",kW:279.63745,powerRPM:5800,torqueNm:515.21,peakFrom:4e3,peakTo:4e3,weight:1727,weightUnit:"kerb",front:54,balanceSource:"estimate",drivetrain:"RWD",gearbox:"ZF 5-speed",gears:[2.97,1.84,1.33,1,.8],finalDrive:3.54,topKmh:274,zero100:5.3,engineRef:"v77",gearRef:"c77d",idle:820,launch:3250,shift:6260,limiter:6500,shiftTime:.31,eff:.894,lag:0,turboLoss:0,coast:.019,nominalSplit:0,cdA:.749,fDown:-.024,rDown:.044,cgHeight:.532,freqF:1.52,freqR:1.71,grip:1.047,rolling:.0165,torqueSamples:[[0,223.57],[820,283],[2124,384],[3332,461],[4e3,515.21],[5800,460.40361],[6500,369],[6600,0]],traction:1.103},{id:12,make:"Aston Martin",name:"V8 Vantage \u201905",model:"2005 \xB7 4.3 V8",paint:"Meteorite Silver",hex:"#737578",power:380,unit:"bhp",kW:283.36595,powerRPM:7e3,torqueNm:409.462,peakFrom:5e3,peakTo:5e3,weight:1570,weightUnit:"kerb",front:49,balanceSource:"published",drivetrain:"RWD",gearbox:"Graziano 6-speed",gears:[3.154,1.974,1.435,1.15,.935,.757],finalDrive:3.909,topKmh:282,zero100:5,engineRef:"v05b",gearRef:"v05b",idle:820,launch:3440,shift:7250,limiter:7470,shiftTime:.22,eff:.903,lag:0,turboLoss:0,coast:.017,nominalSplit:0,cdA:.722,fDown:.043,rDown:.091,cgHeight:.462,freqF:1.76,freqR:1.89,grip:1.13,rolling:.014,torqueSamples:[[0,161.16],[820,204],[2534,270],[4122,367],[5e3,409.462],[7e3,386.56364],[7470,323],[7570,0]],traction:1.012},{id:13,make:"Aston Martin",name:"Vantage",model:"4.0 V8 twin turbo",paint:"Racing Green",hex:"#006852",power:680,unit:"PS",kW:500.13915,powerRPM:6e3,torqueNm:800,peakFrom:2e3,peakTo:5e3,weight:1745,weightUnit:"EU",front:50,balanceSource:"factory",drivetrain:"RWD",gearbox:"ZF 8-speed",gears:[5,3.2,2.143,1.72,1.313,1,.823,.64],finalDrive:3.083,topKmh:325,zero100:3.5,engineRef:"am-current",gearRef:"am-current",idle:710,launch:3180,shift:6720,limiter:7080,shiftTime:.088,eff:.903,lag:.096,turboLoss:.116,coast:.011,nominalSplit:0,cdA:.873,fDown:.093,rDown:.172,cgHeight:.467,freqF:1.87,freqR:1.98,grip:1.231,rolling:.013,torqueSamples:[[0,277.29],[710,351],[1239,558],[1729,690],[2e3,800],[5e3,800],[6e3,795.99618],[7080,521],[7180,0]],traction:1.16},{id:14,make:"BMW",name:"730d xDrive",model:"2016 \xB7 G11 M Sport",paint:"Sophisto Grey",hex:"#505157",power:265,unit:"PS",kW:195,powerRPM:4e3,torqueNm:620,peakFrom:2e3,peakTo:2500,weight:1825,weightUnit:"DIN",front:52,balanceSource:"estimate",drivetrain:"AWD",gearbox:"Steptronic 8-speed",gears:[5,3.2,2.143,1.72,1.313,1,.823,.64],finalDrive:2.563,topKmh:250,zero100:5.8,engineRef:"g11",gearRef:"g11",idle:720,launch:1870,shift:4530,limiter:4960,shiftTime:.168,eff:.852,lag:.245,turboLoss:.223,coast:.013,nominalSplit:.4,cdA:.6025,fDown:-.025,rDown:-.054,cgHeight:.562,freqF:1.32,freqR:1.46,grip:1.03,rolling:.013,torqueSamples:[[0,182.49],[720,231],[1245,428],[1731,537],[2e3,620],[2500,620],[4e3,465.52821],[4960,302],[5060,0]],traction:.889}];var ws=globalThis.__buffers.get("packed/distance.bin");var l0=Array.from({length:8+Ti.length},()=>new Map),Qh;function d0(){return Qh||(Qh=di.ready.then(()=>{let i=new DataView(ws.buffer,ws.byteOffset,ws.byteLength),e=0,t=()=>{let n=i.getUint32(e,!0);return e+=4,n};for(;e<ws.length;){let n=l0[t()],a=t(),r=t(),s=t(),o=t(),c=t(),l=t(),d=t(),f=a*256+r,h=n.get(f);h||(h={full:l,vertices:d},n.set(f,h));let p=d<=65535?new Uint16Array(o):new Uint32Array(o);di.decodeIndexBuffer(new Uint8Array(p.buffer),o,p.BYTES_PER_ELEMENT,ws.subarray(e,e+c)),e+=c,h[s+1]=new ut(p,1)}})),Qh}function h0(i,e,t){let n=l0[e],a=[];i.traverse(o=>{if(!o.isMesh)return;let c=t.associations.get(o);if(!c)return;let l=n.get(c.meshes*256+c.primitives),d=o.geometry;!l||d.index?.count!==l.full||d.getAttribute("position").count!==l.vertices||a.push([d,d.index,l[1]||d.index,l[2]||l[1]||d.index])});let r=0;function s(o){if(o!==r){for(let c of a)c[0].setIndex(c[o+1]);r=o}}return s}var f_=[.913,1.085,1.106,.97,.749,.801,.919,.716],u_=[.982,1.228,1.177,1.318,1.221,1.102,1.306,1.13],{clamp:p_}=_t,$h=i=>new N().fromArray(i);function f0(i,e){let t=i.userData.rig,n=t?.cockpit;if(!n){let u=Math.max(t?.gaze?.[1]||0,u_[e]||1.17);return{point:new N(0,u,-(f_[e]||.935)),interior:!1}}let a=$h(n.eye),r=$h(n.steeringAxis).normalize(),s=$h(n.needleAxis).normalize(),o=i.getObjectByName("Steering"),c=i.getObjectByName("SpeedHand"),l=i.getObjectByName("TachHand");if(!(o&&c&&l))throw Error("Incomplete controls for car "+e);let d=[],f=new Set;i.traverse(u=>{if(!u.isMesh)return;let m=u.material.name;(m==="Glass"||m==="Privacy")&&d.push(u),["Needle","Ivory","Gauges","Halo"].includes(m)&&f.add(u.material)});let h=n.speed[2]==="MPH"?3600/1609.344:3.6,p=(u,m)=>-m[1]*p_(u/m[0],0,1),b=null;function g(u,m,v,M,_){if(b!==u){for(let S of d)S.visible=!u;b=u}o.quaternion.setFromAxisAngle(r,-m*n.ratio),c.quaternion.setFromAxisAngle(s,p(v*h,n.speed)),l.quaternion.setFromAxisAngle(s,p(M,n.tach));for(let S of f)S.emissiveIntensity=S.name==="Gauges"?(e>=13?.46:.2)+.74*_:S.name==="Halo"?.11+.55*_:.16+.77*_}return{point:a,interior:!0,update:g,steering:o,speed:c,tach:l}}function u0(i,e){if(e!==13&&e!==14)return null;let t;if(i.traverse(w=>{w.isMesh&&w.material.name==="Driver display"&&(t=w)}),!t)return null;let n=document.createElement("canvas");n.width=760,n.height=e===14?304:354;let a=n.getContext("2d"),r=n.height,s=e===13?"#d1e879":"#70caff",o=new Ni(n);o.anisotropy=4,o.flipY=!1,o.colorSpace=kt,t.material.dispose(),t.material=new Xn({map:o,side:yt,toneMapped:!1});let c=Ai.map(w=>w[0]),l=Ai.map(w=>w[1]),d=Math.min(...c),f=Math.min(...l),h=Math.max(...c)-d,p=Math.max(...l)-f,b=Math.min(327/h,(r-62)/p),g=([w,x])=>[195+(w-d-h*.5)*b,(x-f-p*.5)*b+r*.5],u=Ai.map(g),m=new Path2D;u.forEach(([w,x],y)=>{y?y%6===0&&m.lineTo(w,x):m.moveTo(w,x)}),m.closePath();let v=(w,x,y,A)=>{a.beginPath(),a.arc(y,A,x,0,Math.PI*2),a.fillStyle=w,a.fill()},M=(w,x,y,A,T,I=!0)=>{a.fillStyle=x,a.font=(I?"bold ":"")+y+"px sans-serif",a.fillText(w,A,T,730-A)},_=-1;function S(w,x,y,A,T=!1){let I=Math.floor(w*24);if(_===I)return;_=I;let k=a.createLinearGradient(0,0,0,r);k.addColorStop(0,"#19232d"),k.addColorStop(1,"#081017"),a.fillStyle=k,a.fillRect(0,0,760,r),a.lineCap=a.lineJoin="round",a.strokeStyle="#687580",a.lineWidth=13,a.stroke(m),a.strokeStyle="#c9d2d6",a.lineWidth=5,a.stroke(m);let E=(A%Sn+Sn)%Sn,L=Math.floor(u.length*E/Sn);v("#070f1b",18,...u[L]),v(s,11.8,...u[L]),a.fillStyle="#42505b",a.fillRect(389,27,2,r-54),M("Z A N D V O O R T",s,25,426,52);let F=zh.find(([U])=>U>E)||zh[0],z=Math.round(x*(T?2.236936:3.6));M(z,"#ffffff",89,423,r*.51),M(T?"MPH":"KM/H","#c0c9d2",21,429,r*.51+31),M(y===-1?"R":y===0?"N":y,s,86,655,r*.51),M("GEAR","#c0c9d2",21,644,r*.51+31),M(F[1],"#e2e5ec",34,426,r-53),M(Math.round((F[0]-E+Sn)%Sn)+" m","#9caebd",26,426,r-19,!1),o.needsUpdate=!0}return S(0,0,0,0),S}var p0="./assets/packed/0.webp?v=93cf1b37083eb3";var m0="./assets/packed/1.webp?v=48720106572d51";var b0="./assets/packed/2.webp?v=3ddc0f65606f8c";var g0="./assets/packed/3.webp?v=50c59146be850e";var x0="./assets/packed/4.webp?v=e3043baa2409d6";var v0="./assets/packed/5.webp?v=ca83145953b5a6";var y0="./assets/packed/6.webp?v=8b0e4e2de6fc22";var _0="./assets/packed/7.webp?v=ca8d2f48d074de";var M0="./assets/packed/8.webp?v=25947d7988aac8";var w0="./assets/packed/9.webp?v=736d3b1b851327";var S0="./assets/packed/10.webp?v=64d97d8181e373";var A0="./assets/packed/11.webp?v=cc23a4a956b765";var T0="./assets/packed/12.webp?v=582e1a1179ab22";var E0="./assets/packed/13.webp?v=d75f39c422b226";var R0="./assets/packed/14.webp?v=c49386903f4b69";function C0(i){let e=new Map,t=new Map,n=i.clone();return I0(i,n,function(a,r){e.set(r,a),t.set(a,r)}),n.traverse(function(a){if(!a.isSkinnedMesh)return;let r=a,s=e.get(a),o=s.skeleton.bones;r.skeleton=s.skeleton.clone(),r.bindMatrix.copy(s.bindMatrix),r.skeleton.bones=o.map(function(c){return t.get(c)}),r.bind(r.skeleton,r.bindMatrix)}),n}function I0(i,e,t){t(i,e);for(let n=0;n<i.children.length;n++)I0(i.children[n],e.children[n],t)}var Jl=class extends Oi{constructor(e){super(e),this.dracoLoader=null,this.ktx2Loader=null,this.meshoptDecoder=null,this.pluginCallbacks=[],this.register(function(t){return new of(t)}),this.register(function(t){return new cf(t)}),this.register(function(t){return new lf(t)}),this.register(function(t){return new xf(t)}),this.register(function(t){return new vf(t)}),this.register(function(t){return new yf(t)}),this.register(function(t){return new hf(t)}),this.register(function(t){return new ff(t)}),this.register(function(t){return new uf(t)}),this.register(function(t){return new pf(t)}),this.register(function(t){return new sf(t)}),this.register(function(t){return new mf(t)}),this.register(function(t){return new df(t)}),this.register(function(t){return new gf(t)}),this.register(function(t){return new bf(t)}),this.register(function(t){return new af(t)}),this.register(function(t){return new Yl(t,ot.EXT_MESHOPT_COMPRESSION)}),this.register(function(t){return new Yl(t,ot.KHR_MESHOPT_COMPRESSION)}),this.register(function(t){return new _f(t)})}load(e,t,n,a){let r=this,s;if(this.resourcePath!=="")s=this.resourcePath;else if(this.path!==""){let l=ma.extractUrlBase(e);s=ma.resolveURL(l,this.path)}else s=ma.extractUrlBase(e);this.manager.itemStart(e);let o=function(l){a?a(l):console.error(l),r.manager.itemError(e),r.manager.itemEnd(e)},c=new os(this.manager);c.setPriority(this.priority),c.setCache(this.cache),c.setPath(this.path),c.setResponseType("arraybuffer"),c.setRequestHeader(this.requestHeader),c.setWithCredentials(this.withCredentials),c.load(e,function(l){try{r.parse(l,s,function(d){t(d),r.manager.itemEnd(e)},o)}catch(d){o(d)}},n,o)}setDRACOLoader(e){return this.dracoLoader=e,this}setKTX2Loader(e){return this.ktx2Loader=e,this}setMeshoptDecoder(e){return this.meshoptDecoder=e,this}register(e){return this.pluginCallbacks.indexOf(e)===-1&&this.pluginCallbacks.push(e),this}unregister(e){return this.pluginCallbacks.indexOf(e)!==-1&&this.pluginCallbacks.splice(this.pluginCallbacks.indexOf(e),1),this}parse(e,t,n,a){let r,s={},o={},c=new TextDecoder;if(typeof e=="string")r=JSON.parse(e);else if(e instanceof ArrayBuffer)if(c.decode(new Uint8Array(e,0,4))===F0){try{s[ot.KHR_BINARY_GLTF]=new Mf(e)}catch(f){a&&a(f);return}r=JSON.parse(s[ot.KHR_BINARY_GLTF].content)}else r=JSON.parse(c.decode(e));else r=e;if(r.asset===void 0||r.asset.version[0]<2){a&&a(new Error("THREE.GLTFLoader: Unsupported asset. glTF versions >=2.0 are supported."));return}let l=new Cf(r,{path:t||this.resourcePath||"",crossOrigin:this.crossOrigin,priority:this.priority,cache:this.cache,withCredentials:this.withCredentials,requestHeader:this.requestHeader,manager:this.manager,ktx2Loader:this.ktx2Loader,meshoptDecoder:this.meshoptDecoder});l.fileLoader.setRequestHeader(this.requestHeader);for(let d=0;d<this.pluginCallbacks.length;d++){let f=this.pluginCallbacks[d](l);f.name||console.error("THREE.GLTFLoader: Invalid plugin found: missing name"),o[f.name]=f,s[f.name]=!0}if(r.extensionsUsed)for(let d=0;d<r.extensionsUsed.length;++d){let f=r.extensionsUsed[d],h=r.extensionsRequired||[];switch(f){case ot.KHR_MATERIALS_UNLIT:s[f]=new rf;break;case ot.KHR_DRACO_MESH_COMPRESSION:s[f]=new wf(r,this.dracoLoader);break;case ot.KHR_TEXTURE_TRANSFORM:s[f]=new Sf;break;case ot.KHR_MESH_QUANTIZATION:s[f]=new Af;break;default:h.indexOf(f)>=0&&o[f]===void 0&&console.warn('THREE.GLTFLoader: Unknown extension "'+f+'".')}}l.setExtensions(s),l.setPlugins(o),l.parse(n,a)}parseAsync(e,t){let n=this;return new Promise(function(a,r){n.parse(e,t,a,r)})}};function m_(){let i={};return{get:function(e){return i[e]},add:function(e,t){i[e]=t},remove:function(e){delete i[e]},removeAll:function(){i={}}}}function qt(i,e,t){let n=i.json.materials[e];return n.extensions&&n.extensions[t]?n.extensions[t]:null}var ot={KHR_BINARY_GLTF:"KHR_binary_glTF",KHR_DRACO_MESH_COMPRESSION:"KHR_draco_mesh_compression",KHR_LIGHTS_PUNCTUAL:"KHR_lights_punctual",KHR_MATERIALS_CLEARCOAT:"KHR_materials_clearcoat",KHR_MATERIALS_DIFFUSE_ROUGHNESS:"KHR_materials_diffuse_roughness",KHR_MATERIALS_DISPERSION:"KHR_materials_dispersion",KHR_MATERIALS_IOR:"KHR_materials_ior",KHR_MATERIALS_SHEEN:"KHR_materials_sheen",KHR_MATERIALS_SPECULAR:"KHR_materials_specular",KHR_MATERIALS_TRANSMISSION:"KHR_materials_transmission",KHR_MATERIALS_IRIDESCENCE:"KHR_materials_iridescence",KHR_MATERIALS_ANISOTROPY:"KHR_materials_anisotropy",KHR_MATERIALS_UNLIT:"KHR_materials_unlit",KHR_MATERIALS_VOLUME:"KHR_materials_volume",KHR_TEXTURE_BASISU:"KHR_texture_basisu",KHR_TEXTURE_TRANSFORM:"KHR_texture_transform",KHR_MESH_QUANTIZATION:"KHR_mesh_quantization",KHR_MATERIALS_EMISSIVE_STRENGTH:"KHR_materials_emissive_strength",EXT_MATERIALS_BUMP:"EXT_materials_bump",EXT_TEXTURE_WEBP:"EXT_texture_webp",EXT_TEXTURE_AVIF:"EXT_texture_avif",EXT_MESHOPT_COMPRESSION:"EXT_meshopt_compression",KHR_MESHOPT_COMPRESSION:"KHR_meshopt_compression",EXT_MESH_GPU_INSTANCING:"EXT_mesh_gpu_instancing"},af=class{constructor(e){this.parser=e,this.name=ot.KHR_LIGHTS_PUNCTUAL,this.cache={refs:{},uses:{}}}_markDefs(){let e=this.parser,t=this.parser.json.nodes||[];for(let n=0,a=t.length;n<a;n++){let r=t[n];r.extensions&&r.extensions[this.name]&&r.extensions[this.name].light!==void 0&&e._addNodeRef(this.cache,r.extensions[this.name].light)}}_loadLight(e){let t=this.parser,n="light:"+e,a=t.cache.get(n);if(a)return a;let r=t.json,c=((r.extensions&&r.extensions[this.name]||{}).lights||[])[e],l,d=new Pe(16777215);c.color!==void 0&&d.setRGB(c.color[0],c.color[1],c.color[2],Bn);let f=c.range!==void 0?c.range:0;switch(c.type){case"directional":l=new Fa(d),l.target.position.set(0,0,-1),l.add(l.target);break;case"point":l=new sr(d),l.distance=f;break;case"spot":l=new pa(d),l.distance=f,c.spot=c.spot||{},c.spot.innerConeAngle=c.spot.innerConeAngle!==void 0?c.spot.innerConeAngle:0,c.spot.outerConeAngle=c.spot.outerConeAngle!==void 0?c.spot.outerConeAngle:Math.PI/4,l.angle=c.spot.outerConeAngle,l.penumbra=1-c.spot.innerConeAngle/c.spot.outerConeAngle,l.target.position.set(0,0,-1),l.add(l.target);break;default:throw new Error("THREE.GLTFLoader: Unexpected light type: "+c.type)}return l.position.set(0,0,0),Xi(l,c),c.intensity!==void 0&&(l.intensity=c.intensity),l.name=t.createUniqueName(c.name||"light_"+e),a=Promise.resolve(l),t.cache.add(n,a),a}getDependency(e,t){if(e==="light")return this._loadLight(t)}createNodeAttachment(e){let t=this,n=this.parser,r=n.json.nodes[e],o=(r.extensions&&r.extensions[this.name]||{}).light;return o===void 0?null:this._loadLight(o).then(function(c){return n._getNodeRef(t.cache,o,c)})}},rf=class{constructor(){this.name=ot.KHR_MATERIALS_UNLIT}getMaterialType(){return Xn}extendParams(e,t,n){let a=[];e.color=new Pe(1,1,1),e.opacity=1;let r=t.pbrMetallicRoughness;if(r){if(Array.isArray(r.baseColorFactor)){let s=r.baseColorFactor;e.color.setRGB(s[0],s[1],s[2],Bn),e.opacity=s[3]}r.baseColorTexture!==void 0&&a.push(n.assignTexture(e,"map",r.baseColorTexture,kt))}return Promise.all(a)}},sf=class{constructor(e){this.parser=e,this.name=ot.KHR_MATERIALS_EMISSIVE_STRENGTH}extendMaterialParams(e,t){let n=qt(this.parser,e,this.name);return n===null||n.emissiveStrength!==void 0&&(t.emissiveIntensity=n.emissiveStrength),Promise.resolve()}},of=class{constructor(e){this.parser=e,this.name=ot.KHR_MATERIALS_CLEARCOAT}getMaterialType(e){return qt(this.parser,e,this.name)!==null?Vn:null}extendMaterialParams(e,t){let n=qt(this.parser,e,this.name);if(n===null)return Promise.resolve();let a=[];if(n.clearcoatFactor!==void 0&&(t.clearcoat=n.clearcoatFactor),n.clearcoatTexture!==void 0&&a.push(this.parser.assignTexture(t,"clearcoatMap",n.clearcoatTexture)),n.clearcoatRoughnessFactor!==void 0&&(t.clearcoatRoughness=n.clearcoatRoughnessFactor),n.clearcoatRoughnessTexture!==void 0&&a.push(this.parser.assignTexture(t,"clearcoatRoughnessMap",n.clearcoatRoughnessTexture)),n.clearcoatNormalTexture!==void 0&&(a.push(this.parser.assignTexture(t,"clearcoatNormalMap",n.clearcoatNormalTexture)),n.clearcoatNormalTexture.scale!==void 0)){let r=n.clearcoatNormalTexture.scale;t.clearcoatNormalScale=new Be(r,r)}return Promise.all(a)}},cf=class{constructor(e){this.parser=e,this.name=ot.KHR_MATERIALS_DIFFUSE_ROUGHNESS}getMaterialType(e){return qt(this.parser,e,this.name)!==null?Vn:null}extendMaterialParams(e,t){let n=qt(this.parser,e,this.name);if(n===null)return Promise.resolve();let a=[];return t.diffuseRoughness=n.diffuseRoughnessFactor!==void 0?n.diffuseRoughnessFactor:0,n.diffuseRoughnessTexture!==void 0&&a.push(this.parser.assignTexture(t,"diffuseRoughnessMap",n.diffuseRoughnessTexture)),Promise.all(a)}},lf=class{constructor(e){this.parser=e,this.name=ot.KHR_MATERIALS_DISPERSION}getMaterialType(e){return qt(this.parser,e,this.name)!==null?Vn:null}extendMaterialParams(e,t){let n=qt(this.parser,e,this.name);return n===null||(t.dispersion=n.dispersion!==void 0?n.dispersion:0),Promise.resolve()}},df=class{constructor(e){this.parser=e,this.name=ot.KHR_MATERIALS_IRIDESCENCE}getMaterialType(e){return qt(this.parser,e,this.name)!==null?Vn:null}extendMaterialParams(e,t){let n=qt(this.parser,e,this.name);if(n===null)return Promise.resolve();let a=[];return n.iridescenceFactor!==void 0&&(t.iridescence=n.iridescenceFactor),n.iridescenceTexture!==void 0&&a.push(this.parser.assignTexture(t,"iridescenceMap",n.iridescenceTexture)),n.iridescenceIor!==void 0&&(t.iridescenceIOR=n.iridescenceIor),n.iridescenceThicknessMinimum!==void 0&&(t.iridescenceThicknessMinimum=n.iridescenceThicknessMinimum),n.iridescenceThicknessMaximum!==void 0&&(t.iridescenceThicknessMaximum=n.iridescenceThicknessMaximum),n.iridescenceThicknessTexture!==void 0&&a.push(this.parser.assignTexture(t,"iridescenceThicknessMap",n.iridescenceThicknessTexture)),Promise.all(a)}},hf=class{constructor(e){this.parser=e,this.name=ot.KHR_MATERIALS_SHEEN}getMaterialType(e){return qt(this.parser,e,this.name)!==null?Vn:null}extendMaterialParams(e,t){let n=qt(this.parser,e,this.name);if(n===null)return Promise.resolve();let a=[];if(t.sheenColor=new Pe(0,0,0),t.sheenRoughness=0,t.sheen=1,n.sheenColorFactor!==void 0){let r=n.sheenColorFactor;t.sheenColor.setRGB(r[0],r[1],r[2],Bn)}return n.sheenRoughnessFactor!==void 0&&(t.sheenRoughness=n.sheenRoughnessFactor),n.sheenColorTexture!==void 0&&a.push(this.parser.assignTexture(t,"sheenColorMap",n.sheenColorTexture,kt)),n.sheenRoughnessTexture!==void 0&&a.push(this.parser.assignTexture(t,"sheenRoughnessMap",n.sheenRoughnessTexture)),Promise.all(a)}},ff=class{constructor(e){this.parser=e,this.name=ot.KHR_MATERIALS_TRANSMISSION}getMaterialType(e){return qt(this.parser,e,this.name)!==null?Vn:null}extendMaterialParams(e,t){let n=qt(this.parser,e,this.name);if(n===null)return Promise.resolve();let a=[];return n.transmissionFactor!==void 0&&(t.transmission=n.transmissionFactor),n.transmissionTexture!==void 0&&a.push(this.parser.assignTexture(t,"transmissionMap",n.transmissionTexture)),Promise.all(a)}},uf=class{constructor(e){this.parser=e,this.name=ot.KHR_MATERIALS_VOLUME}getMaterialType(e){return qt(this.parser,e,this.name)!==null?Vn:null}extendMaterialParams(e,t){let n=qt(this.parser,e,this.name);if(n===null)return Promise.resolve();let a=[];t.thickness=n.thicknessFactor!==void 0?n.thicknessFactor:0,n.thicknessTexture!==void 0&&a.push(this.parser.assignTexture(t,"thicknessMap",n.thicknessTexture)),t.attenuationDistance=n.attenuationDistance||1/0;let r=n.attenuationColor||[1,1,1];return t.attenuationColor=new Pe().setRGB(r[0],r[1],r[2],Bn),Promise.all(a)}},pf=class{constructor(e){this.parser=e,this.name=ot.KHR_MATERIALS_IOR}getMaterialType(e){return qt(this.parser,e,this.name)!==null?Vn:null}extendMaterialParams(e,t){let n=qt(this.parser,e,this.name);return n===null||(t.ior=n.ior!==void 0?n.ior:1.5,t.ior===0&&(t.ior=1e3)),Promise.resolve()}},mf=class{constructor(e){this.parser=e,this.name=ot.KHR_MATERIALS_SPECULAR}getMaterialType(e){return qt(this.parser,e,this.name)!==null?Vn:null}extendMaterialParams(e,t){let n=qt(this.parser,e,this.name);if(n===null)return Promise.resolve();let a=[];t.specularIntensity=n.specularFactor!==void 0?n.specularFactor:1,n.specularTexture!==void 0&&a.push(this.parser.assignTexture(t,"specularIntensityMap",n.specularTexture));let r=n.specularColorFactor||[1,1,1];return t.specularColor=new Pe().setRGB(r[0],r[1],r[2],Bn),n.specularColorTexture!==void 0&&a.push(this.parser.assignTexture(t,"specularColorMap",n.specularColorTexture,kt)),Promise.all(a)}},bf=class{constructor(e){this.parser=e,this.name=ot.EXT_MATERIALS_BUMP}getMaterialType(e){return qt(this.parser,e,this.name)!==null?Vn:null}extendMaterialParams(e,t){let n=qt(this.parser,e,this.name);if(n===null)return Promise.resolve();let a=[];return t.bumpScale=n.bumpFactor!==void 0?n.bumpFactor:1,n.bumpTexture!==void 0&&a.push(this.parser.assignTexture(t,"bumpMap",n.bumpTexture)),Promise.all(a)}},gf=class{constructor(e){this.parser=e,this.name=ot.KHR_MATERIALS_ANISOTROPY}getMaterialType(e){return qt(this.parser,e,this.name)!==null?Vn:null}extendMaterialParams(e,t){let n=qt(this.parser,e,this.name);if(n===null)return Promise.resolve();let a=[];return n.anisotropyStrength!==void 0&&(t.anisotropy=n.anisotropyStrength),n.anisotropyRotation!==void 0&&(t.anisotropyRotation=n.anisotropyRotation),n.anisotropyTexture!==void 0&&a.push(this.parser.assignTexture(t,"anisotropyMap",n.anisotropyTexture)),Promise.all(a)}},xf=class{constructor(e){this.parser=e,this.name=ot.KHR_TEXTURE_BASISU}loadTexture(e){let t=this.parser,n=t.json,a=n.textures[e];if(!a.extensions||!a.extensions[this.name])return null;let r=a.extensions[this.name],s=t.options.ktx2Loader;if(!s){if(n.extensionsRequired&&n.extensionsRequired.indexOf(this.name)>=0)throw new Error("THREE.GLTFLoader: setKTX2Loader must be called before loading KTX2 textures");return null}return t.loadTextureImage(e,r.source,s)}},vf=class{constructor(e){this.parser=e,this.name=ot.EXT_TEXTURE_WEBP}loadTexture(e){let t=this.name,n=this.parser,a=n.json,r=a.textures[e];if(!r.extensions||!r.extensions[t])return null;let s=r.extensions[t],o=a.images[s.source],c=n.textureLoader;if(o.uri){let l=n.options.manager.getHandler(o.uri);l!==null&&(c=l)}return n.loadTextureImage(e,s.source,c)}},yf=class{constructor(e){this.parser=e,this.name=ot.EXT_TEXTURE_AVIF}loadTexture(e){let t=this.name,n=this.parser,a=n.json,r=a.textures[e];if(!r.extensions||!r.extensions[t])return null;let s=r.extensions[t],o=a.images[s.source],c=n.textureLoader;if(o.uri){let l=n.options.manager.getHandler(o.uri);l!==null&&(c=l)}return n.loadTextureImage(e,s.source,c)}},Yl=class{constructor(e,t){this.name=t,this.parser=e}loadBufferView(e){let t=this.parser.json,n=t.bufferViews[e];if(n.extensions&&n.extensions[this.name]){let a=n.extensions[this.name],r=this.parser.getDependency("buffer",a.buffer),s=this.parser.options.meshoptDecoder;if(!s||!s.supported){if(t.extensionsRequired&&t.extensionsRequired.indexOf(this.name)>=0)throw new Error("THREE.GLTFLoader: setMeshoptDecoder must be called before loading compressed files");return null}return r.then(function(o){let c=a.byteOffset||0,l=a.byteLength||0,d=a.count,f=a.byteStride,h=new Uint8Array(o,c,l);return s.decodeGltfBufferAsync?s.decodeGltfBufferAsync(d,f,h,a.mode,a.filter).then(function(p){return p.buffer}):s.ready.then(function(){let p=new ArrayBuffer(d*f);return s.decodeGltfBuffer(new Uint8Array(p),d,f,h,a.mode,a.filter),p})})}else return null}},_f=class{constructor(e){this.name=ot.EXT_MESH_GPU_INSTANCING,this.parser=e}createNodeMesh(e){let t=this.parser.json,n=t.nodes[e];if(!n.extensions||!n.extensions[this.name]||n.mesh===void 0)return null;let a=t.meshes[n.mesh];for(let l of a.primitives)if(l.mode!==hi.TRIANGLES&&l.mode!==hi.TRIANGLE_STRIP&&l.mode!==hi.TRIANGLE_FAN&&l.mode!==void 0)return null;let s=n.extensions[this.name].attributes,o=[],c={};for(let l in s)o.push(this.parser.getDependency("accessor",s[l]).then(d=>(c[l]=d,c[l])));return o.length<1?null:(o.push(this.parser.createNodeMesh(e)),Promise.all(o).then(l=>{let d=l.pop(),f=d.isGroup?d.children:[d],h=l[0].count,p=[];for(let b of f){let g=new Ue,u=new N,m=new zn,v=new N(1,1,1),M=new nr(b.geometry,b.material,h);for(let S=0;S<h;S++)c.TRANSLATION&&u.fromBufferAttribute(c.TRANSLATION,S),c.ROTATION&&m.fromBufferAttribute(c.ROTATION,S),c.SCALE&&v.fromBufferAttribute(c.SCALE,S),M.setMatrixAt(S,g.compose(u,m,v));let _=null;for(let S in c)if(S==="_COLOR_0"){let w=c[S];M.instanceColor=new ca(w.array,w.itemSize,w.normalized)}else if(S!=="TRANSLATION"&&S!=="ROTATION"&&S!=="SCALE"){if(_===null){let x=M.geometry;_=new St,_.name=x.name;for(let y in x.attributes)_.setAttribute(y,x.attributes[y]);for(let y in x.morphAttributes)_.morphAttributes[y]=x.morphAttributes[y];x.index!==null&&_.setIndex(x.index),_.morphTargetsRelative=x.morphTargetsRelative;for(let y of x.groups)_.addGroup(y.start,y.count,y.materialIndex);x.boundingBox!==null&&(_.boundingBox=x.boundingBox.clone()),x.boundingSphere!==null&&(_.boundingSphere=x.boundingSphere.clone()),_.drawRange.start=x.drawRange.start,_.drawRange.count=x.drawRange.count,_.userData=Object.assign({},x.userData),M.geometry=_}let w=c[S];_.setAttribute(S,new ca(w.array,w.itemSize,w.normalized))}Zt.prototype.copy.call(M,b),this.parser.assignFinalMaterial(M),p.push(M)}return d.isGroup?(d.clear(),d.add(...p),d):p[0]}))}},F0="glTF",Oo=12,k0={JSON:1313821514,BIN:5130562},Mf=class{constructor(e){this.name=ot.KHR_BINARY_GLTF,this.content=null,this.body=null;let t=new DataView(e,0,Oo),n=new TextDecoder;if(this.header={magic:n.decode(new Uint8Array(e.slice(0,4))),version:t.getUint32(4,!0),length:t.getUint32(8,!0)},this.header.magic!==F0)throw new Error("THREE.GLTFLoader: Unsupported glTF-Binary header.");if(this.header.version<2)throw new Error("THREE.GLTFLoader: Legacy binary file detected.");let a=this.header.length-Oo,r=new DataView(e,Oo),s=0;for(;s<a;){let o=r.getUint32(s,!0);s+=4;let c=r.getUint32(s,!0);if(s+=4,c===k0.JSON){let l=new Uint8Array(e,Oo+s,o);this.content=n.decode(l)}else if(c===k0.BIN){let l=Oo+s;this.body=e.slice(l,l+o)}s+=o}if(this.content===null)throw new Error("THREE.GLTFLoader: JSON content not found.")}},wf=class{constructor(e,t){if(!t)throw new Error("THREE.GLTFLoader: No DRACOLoader instance provided.");this.name=ot.KHR_DRACO_MESH_COMPRESSION,this.json=e,this.dracoLoader=t,this.dracoLoader.preload()}decodePrimitive(e,t){let n=this.json,a=this.dracoLoader,r=e.extensions[this.name].bufferView,s=e.extensions[this.name].attributes,o={},c={},l={};for(let d in s){let f=Ef[d]||d.toLowerCase();o[f]=s[d]}for(let d in e.attributes){let f=Ef[d]||d.toLowerCase();if(s[d]!==void 0){let h=n.accessors[e.attributes[d]],p=Ss[h.componentType];l[f]=p.name,c[f]=h.normalized===!0}}return t.getDependency("bufferView",r).then(function(d){return new Promise(function(f,h){a.decodeDracoFile(d,function(p){for(let b in p.attributes){let g=p.attributes[b],u=c[b];u!==void 0&&(g.normalized=u)}f(p)},o,l,Bn,h)})})}},Sf=class{constructor(){this.name=ot.KHR_TEXTURE_TRANSFORM}extendTexture(e,t){if((t.texCoord===void 0||t.texCoord===e.channel)&&t.offset===void 0&&t.rotation===void 0&&t.scale===void 0)return e;if(e=e.clone(),t.texCoord!==void 0&&(e.channel=t.texCoord),t.offset!==void 0&&e.offset.fromArray(t.offset),t.rotation!==void 0&&(e.rotation=t.rotation),t.scale!==void 0&&e.repeat.fromArray(t.scale),t.rotation!==void 0){let n=Math.cos(e.rotation),a=Math.sin(e.rotation);e.matrix.set(e.repeat.x*n,e.repeat.y*a,e.offset.x,-e.repeat.x*a,e.repeat.y*n,e.offset.y,0,0,1),e.matrixAutoUpdate=!1}return e.needsUpdate=!0,e}},Af=class{constructor(){this.name=ot.KHR_MESH_QUANTIZATION}},Zl=class extends Ui{constructor(e,t,n,a){super(e,t,n,a)}copySampleValue_(e){let t=this.resultBuffer,n=this.sampleValues,a=this.valueSize,r=e*a*3+a;for(let s=0;s!==a;s++)t[s]=n[r+s];return t}interpolate_(e,t,n,a){let r=this.resultBuffer,s=this.sampleValues,o=this.valueSize,c=o*2,l=o*3,d=a-t,f=(n-t)/d,h=f*f,p=h*f,b=e*l,g=b-l,u=-2*p+3*h,m=p-h,v=1-u,M=m-h+f;for(let _=0;_!==o;_++){let S=s[g+_+o],w=s[g+_+c]*d,x=s[b+_+o],y=s[b+_]*d;r[_]=v*S+M*w+u*x+m*y}return r}},b_=new zn,Tf=class extends Zl{interpolate_(e,t,n,a){let r=super.interpolate_(e,t,n,a);return b_.fromArray(r).normalize().toArray(r),r}},hi={FLOAT:5126,FLOAT_MAT3:35675,FLOAT_MAT4:35676,FLOAT_VEC2:35664,FLOAT_VEC3:35665,FLOAT_VEC4:35666,LINEAR:9729,REPEAT:10497,SAMPLER_2D:35678,POINTS:0,LINES:1,LINE_LOOP:2,LINE_STRIP:3,TRIANGLES:4,TRIANGLE_STRIP:5,TRIANGLE_FAN:6,UNSIGNED_BYTE:5121,UNSIGNED_SHORT:5123},Ss={5120:Int8Array,5121:Uint8Array,5122:Int16Array,5123:Uint16Array,5125:Uint32Array,5126:Float32Array},P0={9728:bt,9729:Vt,9984:hs,9985:Kc,9986:vo,9987:si},L0={33071:ii,33648:Kr,10497:bn},ef={SCALAR:1,VEC2:2,VEC3:3,VEC4:4,MAT2:4,MAT3:9,MAT4:16},Ef={POSITION:"position",NORMAL:"normal",TANGENT:"tangent",TEXCOORD_0:"uv",TEXCOORD_1:"uv1",TEXCOORD_2:"uv2",TEXCOORD_3:"uv3",COLOR_0:"color",WEIGHTS_0:"skinWeight",JOINTS_0:"skinIndex"},Ha={scale:"scale",translation:"position",rotation:"quaternion",weights:"morphTargetInfluences"},g_={CUBICSPLINE:void 0,LINEAR:$a,STEP:Qa},tf={OPAQUE:"OPAQUE",MASK:"MASK",BLEND:"BLEND"};function x_(i){return i.DefaultMaterial===void 0&&(i.DefaultMaterial=new xn({color:16777215,emissive:0,metalness:1,roughness:1,transparent:!1,depthTest:!0,side:Bi})),i.DefaultMaterial}function br(i,e,t){for(let n in t.extensions)i[n]===void 0&&(e.userData.gltfExtensions=e.userData.gltfExtensions||{},e.userData.gltfExtensions[n]=t.extensions[n])}function Xi(i,e){e.extras!==void 0&&(typeof e.extras=="object"?Object.assign(i.userData,e.extras):console.warn("THREE.GLTFLoader: Ignoring primitive type .extras, "+e.extras))}function v_(i,e,t){let n=!1,a=!1,r=!1;for(let l=0,d=e.length;l<d;l++){let f=e[l];if(f.POSITION!==void 0&&(n=!0),f.NORMAL!==void 0&&(a=!0),f.COLOR_0!==void 0&&(r=!0),n&&a&&r)break}if(!n&&!a&&!r)return Promise.resolve(i);let s=[],o=[],c=[];for(let l=0,d=e.length;l<d;l++){let f=e[l];if(n){let h=f.POSITION!==void 0?t.getDependency("accessor",f.POSITION):i.attributes.position;s.push(h)}if(a){let h=f.NORMAL!==void 0?t.getDependency("accessor",f.NORMAL):i.attributes.normal;o.push(h)}if(r){let h=f.COLOR_0!==void 0?t.getDependency("accessor",f.COLOR_0):i.attributes.color;c.push(h)}}return Promise.all([Promise.all(s),Promise.all(o),Promise.all(c)]).then(function(l){let d=l[0],f=l[1],h=l[2];return n&&(i.morphAttributes.position=d),a&&(i.morphAttributes.normal=f),r&&(i.morphAttributes.color=h),i.morphTargetsRelative=!0,i})}function y_(i,e){if(i.updateMorphTargets(),e.weights!==void 0)for(let t=0,n=e.weights.length;t<n;t++)i.morphTargetInfluences[t]=e.weights[t];if(e.extras&&Array.isArray(e.extras.targetNames)){let t=e.extras.targetNames;if(i.morphTargetInfluences.length===t.length){i.morphTargetDictionary={};for(let n=0,a=t.length;n<a;n++)i.morphTargetDictionary[t[n]]=n}else console.warn("THREE.GLTFLoader: Invalid extras.targetNames length. Ignoring names.")}}function __(i){let e,t=i.extensions&&i.extensions[ot.KHR_DRACO_MESH_COMPRESSION];if(t?e="draco:"+t.bufferView+":"+t.indices+":"+nf(t.attributes):e=i.indices+":"+nf(i.attributes)+":"+i.mode,i.targets!==void 0)for(let n=0,a=i.targets.length;n<a;n++)e+=":"+nf(i.targets[n]);return e}function nf(i){let e="",t=Object.keys(i).sort();for(let n=0,a=t.length;n<a;n++)e+=t[n]+":"+i[t[n]]+";";return e}function Rf(i){switch(i){case Int8Array:return 1/127;case Uint8Array:return 1/255;case Int16Array:return 1/32767;case Uint16Array:return 1/65535;default:throw new Error("THREE.GLTFLoader: Unsupported normalized accessor component type.")}}function M_(i){return i.search(/\.jpe?g($|\?)/i)>0||i.search(/^data\:image\/jpeg/)===0?"image/jpeg":i.search(/\.webp($|\?)/i)>0||i.search(/^data\:image\/webp/)===0?"image/webp":i.search(/\.ktx2($|\?)/i)>0||i.search(/^data\:image\/ktx2/)===0?"image/ktx2":"image/png"}var w_=new Ue,Cf=class{constructor(e={},t={}){this.json=e,this.extensions={},this.plugins={},this.options=t,this.cache=new m_,this.associations=new Map,this.primitiveCache={},this.nodeCache={},this.meshCache={refs:{},uses:{}},this.cameraCache={refs:{},uses:{}},this.lightCache={refs:{},uses:{}},this.sourceCache={},this.textureCache={},this.nodeNamesUsed=new Map;let n=!1,a=-1,r=!1,s=-1;if(typeof navigator<"u"&&typeof navigator.userAgent<"u"){let o=navigator.userAgent;n=/^((?!chrome|android).)*safari/i.test(o)===!0;let c=o.match(/Version\/(\d+)/);a=n&&c?parseInt(c[1],10):-1,r=o.indexOf("Firefox")>-1,s=r?o.match(/Firefox\/([0-9]+)\./)[1]:-1}typeof createImageBitmap>"u"||n&&a<17||r&&s<98?(this.textureLoader=new ua(this.options.manager),this.textureLoader.setPriority(this.options.priority),this.textureLoader.setCache(this.options.cache)):(this.textureLoader=new po(this.options.manager),this.textureLoader.setPriority(this.options.priority),this.textureLoader.setCache(this.options.cache)),this.textureLoader.setCrossOrigin(this.options.crossOrigin),this.textureLoader.setWithCredentials(this.options.withCredentials),this.textureLoader.setRequestHeader(this.options.requestHeader),this.fileLoader=new os(this.options.manager),this.fileLoader.setPriority(this.options.priority),this.fileLoader.setCache(this.options.cache),this.fileLoader.setResponseType("arraybuffer"),(this.options.withCredentials||this.options.crossOrigin==="use-credentials")&&this.fileLoader.setWithCredentials(!0)}setExtensions(e){this.extensions=e}setPlugins(e){this.plugins=e}parse(e,t){let n=this,a=this.json,r=this.extensions;this.cache.removeAll(),this.nodeCache={},this._invokeAll(function(s){return s._markDefs&&s._markDefs()}),Promise.all(this._invokeAll(function(s){return s.beforeRoot&&s.beforeRoot()})).then(function(){return Promise.all([n.getDependencies("scene"),n.getDependencies("animation"),n.getDependencies("camera")])}).then(function(s){let o={scene:s[0][a.scene||0],scenes:s[0],animations:s[1],cameras:s[2],asset:a.asset,parser:n,userData:{}};return br(r,o,a),Xi(o,a),Promise.all(n._invokeAll(function(c){return c.afterRoot&&c.afterRoot(o)})).then(function(){for(let c of o.scenes)c.updateMatrixWorld();e(o)})}).catch(t)}_markDefs(){let e=this.json.nodes||[],t=this.json.skins||[],n=this.json.meshes||[];for(let a=0,r=t.length;a<r;a++){let s=t[a].joints;for(let o=0,c=s.length;o<c;o++)e[s[o]].isBone=!0}for(let a=0,r=e.length;a<r;a++){let s=e[a];s.mesh!==void 0&&(this._addNodeRef(this.meshCache,s.mesh),s.skin!==void 0&&(n[s.mesh].isSkinnedMesh=!0)),s.camera!==void 0&&this._addNodeRef(this.cameraCache,s.camera)}}_addNodeRef(e,t){t!==void 0&&(e.refs[t]===void 0&&(e.refs[t]=e.uses[t]=0),e.refs[t]++)}_getNodeRef(e,t,n){if(e.refs[t]<=1)return n;let a=n.clone(),r=(s,o)=>{let c=this.associations.get(s);c!=null&&this.associations.set(o,c);for(let[l,d]of s.children.entries())r(d,o.children[l])};return r(n,a),a.name+="_instance_"+e.uses[t]++,a}_invokeOne(e){let t=Object.values(this.plugins);t.push(this);for(let n=0;n<t.length;n++){let a=e(t[n]);if(a)return a}return null}_invokeAll(e){let t=Object.values(this.plugins);t.unshift(this);let n=[];for(let a=0;a<t.length;a++){let r=e(t[a]);r&&n.push(r)}return n}getDependency(e,t){let n=e+":"+t,a=this.cache.get(n);if(!a){switch(e){case"scene":a=this.loadScene(t);break;case"node":a=this._invokeOne(function(r){return r.loadNode&&r.loadNode(t)});break;case"mesh":a=this._invokeOne(function(r){return r.loadMesh&&r.loadMesh(t)});break;case"accessor":a=this.loadAccessor(t);break;case"bufferView":a=this._invokeOne(function(r){return r.loadBufferView&&r.loadBufferView(t)});break;case"buffer":a=this.loadBuffer(t);break;case"material":a=this._invokeOne(function(r){return r.loadMaterial&&r.loadMaterial(t)});break;case"texture":a=this._invokeOne(function(r){return r.loadTexture&&r.loadTexture(t)});break;case"skin":a=this.loadSkin(t);break;case"animation":a=this._invokeOne(function(r){return r.loadAnimation&&r.loadAnimation(t)});break;case"camera":a=this.loadCamera(t);break;default:if(a=this._invokeOne(function(r){return r!=this&&r.getDependency&&r.getDependency(e,t)}),!a)throw new Error("Unknown type: "+e);break}this.cache.add(n,a)}return a}getDependencies(e){let t=this.cache.get(e);if(!t){let n=this,a=this.json[e+(e==="mesh"?"es":"s")]||[];t=Promise.all(a.map(function(r,s){return n.getDependency(e,s)})),this.cache.add(e,t)}return t}loadBuffer(e){let t=this.json.buffers[e],n=this.fileLoader;if(t.type&&t.type!=="arraybuffer")throw new Error("THREE.GLTFLoader: "+t.type+" buffer type is not supported.");if(t.uri===void 0&&e===0)return Promise.resolve(this.extensions[ot.KHR_BINARY_GLTF].body);let a=this.options;return new Promise(function(r,s){n.load(ma.resolveURL(t.uri,a.path),r,void 0,function(){s(new Error('THREE.GLTFLoader: Failed to load buffer "'+t.uri+'".'))})})}loadBufferView(e){let t=this.json.bufferViews[e];return this.getDependency("buffer",t.buffer).then(function(n){let a=t.byteLength||0,r=t.byteOffset||0;return n.slice(r,r+a)})}loadAccessor(e){let t=this,n=this.json,a=this.json.accessors[e];if(a.bufferView===void 0&&a.sparse===void 0){let s=ef[a.type],o=Ss[a.componentType],c=a.normalized===!0,l=new o(a.count*s);return Promise.resolve(new ut(l,s,c))}let r=[];return a.bufferView!==void 0?r.push(this.getDependency("bufferView",a.bufferView)):r.push(null),a.sparse!==void 0&&(r.push(this.getDependency("bufferView",a.sparse.indices.bufferView)),r.push(this.getDependency("bufferView",a.sparse.values.bufferView))),Promise.all(r).then(function(s){let o=s[0],c=ef[a.type],l=Ss[a.componentType],d=l.BYTES_PER_ELEMENT,f=d*c,h=a.byteOffset||0,p=a.bufferView!==void 0?n.bufferViews[a.bufferView].byteStride:void 0,b=a.normalized===!0,g,u;if(p&&p!==f){let m=Math.floor(h/p),v="InterleavedBuffer:"+a.bufferView+":"+a.componentType+":"+m+":"+a.count,M=t.cache.get(v);M||(g=new l(o,m*p,a.count*p/d),M=new Hn(g,p/d),t.cache.add(v,M)),u=new Qt(M,c,h%p/d,b)}else o===null?g=new l(a.count*c):g=new l(o,h,a.count*c),u=new ut(g,c,b);if(a.sparse!==void 0){let m=ef.SCALAR,v=Ss[a.sparse.indices.componentType],M=a.sparse.indices.byteOffset||0,_=a.sparse.values.byteOffset||0,S=new v(s[1],M,a.sparse.count*m),w=new l(s[2],_,a.sparse.count*c);o!==null&&(u=new ut(u.array.slice(),u.itemSize,u.normalized)),u.normalized=!1;for(let x=0,y=S.length;x<y;x++){let A=S[x];if(u.setX(A,w[x*c]),c>=2&&u.setY(A,w[x*c+1]),c>=3&&u.setZ(A,w[x*c+2]),c>=4&&u.setW(A,w[x*c+3]),c>=5)throw new Error("THREE.GLTFLoader: Unsupported itemSize in sparse BufferAttribute.")}u.normalized=b}return u})}loadTexture(e){let t=this.json,n=this.options,r=t.textures[e].source,s=t.images[r],o=this.textureLoader;if(s.uri){let c=n.manager.getHandler(s.uri);c!==null&&(o=c)}return this.loadTextureImage(e,r,o)}loadTextureImage(e,t,n){let a=this,r=this.json,s=r.textures[e],o=r.images[t],c=(o.uri||o.bufferView)+":"+s.sampler;if(this.textureCache[c])return this.textureCache[c];let l=this.loadImageSource(t,n).then(function(d){d.flipY=!1,d.name=s.name||o.name||"",d.name===""&&typeof o.uri=="string"&&o.uri.startsWith("data:image/")===!1&&(d.name=o.uri);let h=(r.samplers||{})[s.sampler]||{};return d.magFilter=P0[h.magFilter]||Vt,d.minFilter=P0[h.minFilter]||si,d.wrapS=L0[h.wrapS]||bn,d.wrapT=L0[h.wrapT]||bn,d.generateMipmaps=!d.isCompressedTexture&&d.minFilter!==bt&&d.minFilter!==Vt,a.associations.set(d,{textures:e}),d}).catch(function(){return null});return this.textureCache[c]=l,l}loadImageSource(e,t){let n=this,a=this.json,r=this.options;if(this.sourceCache[e]!==void 0)return this.sourceCache[e].then(h=>h.clone());let s=a.images[e],o=self.URL||self.webkitURL,c=s.uri||"",l=!1,d;if(t.isKTX2Loader===!0&&s.bufferView!==void 0)d=n.getDependency("bufferView",s.bufferView).then(function(h){return new Promise(function(p,b){t.parse(h,p,b)})});else{if(s.bufferView!==void 0)c=n.getDependency("bufferView",s.bufferView).then(function(h){l=!0;let p=new Blob([h],{type:s.mimeType});return c=o.createObjectURL(p),c});else if(s.uri===void 0)throw new Error("THREE.GLTFLoader: Image "+e+" is missing URI and bufferView");d=Promise.resolve(c).then(function(h){return new Promise(function(p,b){let g=p;t.isImageBitmapLoader===!0&&(g=function(u){let m=new ln(u);m.needsUpdate=!0,p(m)}),t.load(ma.resolveURL(h,r.path),g,void 0,b)})})}let f=d.then(function(h){return l===!0&&o.revokeObjectURL(c),Xi(h,s),h.userData.mimeType=s.mimeType||M_(s.uri),h}).catch(function(h){throw console.error("THREE.GLTFLoader: Couldn't load texture",c),h});return this.sourceCache[e]=f,f}assignTexture(e,t,n,a){let r=this;return this.getDependency("texture",n.index).then(function(s){if(!s)return null;if(n.texCoord!==void 0&&n.texCoord>0&&(s=s.clone(),s.channel=n.texCoord),r.extensions[ot.KHR_TEXTURE_TRANSFORM]){let o=n.extensions!==void 0?n.extensions[ot.KHR_TEXTURE_TRANSFORM]:void 0;if(o){let c=r.associations.get(s);s=r.extensions[ot.KHR_TEXTURE_TRANSFORM].extendTexture(s,o),r.associations.set(s,c)}}return a!==void 0&&(s.colorSpace=a),e[t]=s,s})}assignFinalMaterial(e){let t=e.geometry,n=e.material,a=t.attributes.tangent===void 0,r=t.attributes.color!==void 0,s=t.attributes.normal===void 0;if(e.isPoints){let o="PointsMaterial:"+n.uuid,c=this.cache.get(o);c||(c=new rs,qn.prototype.copy.call(c,n),c.color.copy(n.color),c.map=n.map,c.sizeAttenuation=!1,this.cache.add(o,c)),n=c}else if(e.isLine){let o="LineBasicMaterial:"+n.uuid,c=this.cache.get(o);c||(c=new as,qn.prototype.copy.call(c,n),c.color.copy(n.color),c.map=n.map,this.cache.add(o,c)),n=c}if(a||r||s){let o="ClonedMaterial:"+n.uuid+":";a&&(o+="derivative-tangents:"),r&&(o+="vertex-colors:"),s&&(o+="flat-shading:");let c=this.cache.get(o);c||(c=n.clone(),r&&(c.vertexColors=!0),s&&(c.flatShading=!0),a&&(c.normalScale&&(c.normalScale.y*=-1),c.clearcoatNormalScale&&(c.clearcoatNormalScale.y*=-1)),this.cache.add(o,c),this.associations.set(c,this.associations.get(n))),n=c}e.material=n}getMaterialType(){return xn}loadMaterial(e){let t=this,n=this.json,a=this.extensions,r=n.materials[e],s,o={},c=r.extensions||{},l=[];if(c[ot.KHR_MATERIALS_UNLIT]){let f=a[ot.KHR_MATERIALS_UNLIT];s=f.getMaterialType(),l.push(f.extendParams(o,r,t))}else{let f=r.pbrMetallicRoughness||{};if(o.color=new Pe(1,1,1),o.opacity=1,Array.isArray(f.baseColorFactor)){let h=f.baseColorFactor;o.color.setRGB(h[0],h[1],h[2],Bn),o.opacity=h[3]}f.baseColorTexture!==void 0&&l.push(t.assignTexture(o,"map",f.baseColorTexture,kt)),o.metalness=f.metallicFactor!==void 0?f.metallicFactor:1,o.roughness=f.roughnessFactor!==void 0?f.roughnessFactor:1,f.metallicRoughnessTexture!==void 0&&(l.push(t.assignTexture(o,"metalnessMap",f.metallicRoughnessTexture)),l.push(t.assignTexture(o,"roughnessMap",f.metallicRoughnessTexture))),s=this._invokeOne(function(h){return h.getMaterialType&&h.getMaterialType(e)}),l.push(Promise.all(this._invokeAll(function(h){return h.extendMaterialParams&&h.extendMaterialParams(e,o)})))}r.doubleSided===!0&&(o.side=yt);let d=r.alphaMode||tf.OPAQUE;if(d===tf.BLEND?(o.transparent=!0,o.depthWrite=!1):(o.transparent=!1,d===tf.MASK&&(o.alphaTest=r.alphaCutoff!==void 0?r.alphaCutoff:.5)),r.normalTexture!==void 0&&s!==Xn&&(l.push(t.assignTexture(o,"normalMap",r.normalTexture)),o.normalScale=new Be(1,1),r.normalTexture.scale!==void 0)){let f=r.normalTexture.scale;o.normalScale.set(f,f)}if(r.occlusionTexture!==void 0&&s!==Xn&&(l.push(t.assignTexture(o,"aoMap",r.occlusionTexture)),r.occlusionTexture.strength!==void 0&&(o.aoMapIntensity=r.occlusionTexture.strength)),r.emissiveFactor!==void 0&&s!==Xn){let f=r.emissiveFactor;o.emissive=new Pe().setRGB(f[0],f[1],f[2],Bn)}return r.emissiveTexture!==void 0&&s!==Xn&&l.push(t.assignTexture(o,"emissiveMap",r.emissiveTexture,kt)),Promise.all(l).then(function(){let f=new s(o);return r.name&&(f.name=r.name),Xi(f,r),t.associations.set(f,{materials:e}),r.extensions&&br(a,f,r),f})}createUniqueName(e){let t=Nt.sanitizeNodeName(e||"");if(this.nodeNamesUsed.has(t)){let n=this.nodeNamesUsed.get(t)+1;return this.nodeNamesUsed.set(t,n),t+"_"+n}else return this.nodeNamesUsed.set(t,0),t}loadGeometries(e){let t=this,n=this.extensions,a=this.primitiveCache;function r(o){return n[ot.KHR_DRACO_MESH_COMPRESSION].decodePrimitive(o,t).then(function(c){return D0(c,o,t)})}let s=[];for(let o=0,c=e.length;o<c;o++){let l=e[o],d=__(l),f=a[d];if(f)s.push(f.promise);else{let h;l.extensions&&l.extensions[ot.KHR_DRACO_MESH_COMPRESSION]?h=r(l):h=D0(new St,l,t),l.mode===hi.TRIANGLE_STRIP?h=h.then(p=>Zh(p,To)):l.mode===hi.TRIANGLE_FAN&&(h=h.then(p=>Zh(p,ps))),a[d]={primitive:l,promise:h},s.push(h)}}return Promise.all(s)}loadMesh(e){let t=this,n=this.json,a=this.extensions,r=n.meshes[e],s=r.primitives,o=[];for(let c=0,l=s.length;c<l;c++){let d=s[c].material===void 0?x_(this.cache):this.getDependency("material",s[c].material);o.push(d)}return o.push(t.loadGeometries(s)),Promise.all(o).then(async function(c){let l=c.slice(0,c.length-1),d=c[c.length-1],f=[];for(let p=0,b=d.length;p<b;p++){let g=d[p],u=s[p],m,v=l[p];if(u.mode===hi.TRIANGLES||u.mode===hi.TRIANGLE_STRIP||u.mode===hi.TRIANGLE_FAN||u.mode===void 0){let M=r.isSkinnedMesh===!0,_=g.hasAttribute("skinIndex")&&g.hasAttribute("skinWeight");M&&_===!1&&console.warn("THREE.GLTFLoader: Missing skinIndex or skinWeight attributes. Skinning disabled."),m=M&&_?new to(g,v):new Tt(g,v),m.isSkinnedMesh===!0&&m.normalizeSkinWeights()}else if(u.mode===hi.LINES)m=new io(g,v);else if(u.mode===hi.LINE_STRIP)m=new ir(g,v);else if(u.mode===hi.LINE_LOOP)m=new ao(g,v);else if(u.mode===hi.POINTS)m=new ar(g,v);else throw new Error("THREE.GLTFLoader: Primitive mode unsupported: "+u.mode);Object.keys(m.geometry.morphAttributes).length>0&&y_(m,r),m.name=t.createUniqueName(r.name||"mesh_"+e),Xi(m,r),u.extensions&&br(a,m,u),t.assignFinalMaterial(m),f.push(m)}for(let p=0,b=f.length;p<b;p++)t.associations.set(f[p],{meshes:e,primitives:p});if(f.length===1)return r.extensions&&br(a,f[0],r),f[0];let h=new $t;r.extensions&&br(a,h,r),t.associations.set(h,{meshes:e});for(let p=0,b=f.length;p<b;p++)h.add(f[p]);return h})}loadCamera(e){let t,n=this.json.cameras[e],a=n[n.type];if(!a){console.warn("THREE.GLTFLoader: Missing camera parameters.");return}return n.type==="perspective"?t=new cn(_t.radToDeg(a.yfov),a.aspectRatio||1,a.znear||1,a.zfar||2e6):n.type==="orthographic"&&(t=new _i(-a.xmag,a.xmag,a.ymag,-a.ymag,a.znear,a.zfar)),n.name&&(t.name=this.createUniqueName(n.name)),Xi(t,n),Promise.resolve(t)}loadSkin(e){let t=this.json.skins[e],n=[];for(let a=0,r=t.joints.length;a<r;a++)n.push(this._loadNodeShallow(t.joints[a]));return t.inverseBindMatrices!==void 0?n.push(this.getDependency("accessor",t.inverseBindMatrices)):n.push(null),Promise.all(n).then(function(a){let r=a.pop(),s=a,o=[],c=[];for(let l=0,d=s.length;l<d;l++){let f=s[l];if(f){o.push(f);let h=new Ue;r!==null&&h.fromArray(r.array,l*16),c.push(h)}else console.warn('THREE.GLTFLoader: Joint "%s" could not be found.',t.joints[l])}return new no(o,c)})}loadAnimation(e){let t=this.json,n=this,a=t.animations[e],r=a.name?a.name:"animation_"+e,s=[],o=[],c=[],l=[],d=[];for(let f=0,h=a.channels.length;f<h;f++){let p=a.channels[f],b=a.samplers[p.sampler],g=p.target,u=g.node,m=a.parameters!==void 0?a.parameters[b.input]:b.input,v=a.parameters!==void 0?a.parameters[b.output]:b.output;g.node!==void 0&&(s.push(this.getDependency("node",u)),o.push(this.getDependency("accessor",m)),c.push(this.getDependency("accessor",v)),l.push(b),d.push(g))}return Promise.all([Promise.all(s),Promise.all(o),Promise.all(c),Promise.all(l),Promise.all(d)]).then(function(f){let h=f[0],p=f[1],b=f[2],g=f[3],u=f[4],m=[];for(let M=0,_=h.length;M<_;M++){let S=h[M],w=p[M],x=b[M],y=g[M],A=u[M];if(S===void 0)continue;S.updateMatrix&&S.updateMatrix();let T=n._createAnimationTracks(S,w,x,y,A);if(T)for(let I=0;I<T.length;I++)m.push(T[I])}let v=new ho(r,void 0,m);return Xi(v,a),v})}createNodeMesh(e){let t=this.json,n=this,a=t.nodes[e];return a.mesh===void 0?null:n.getDependency("mesh",a.mesh).then(function(r){let s=n._getNodeRef(n.meshCache,a.mesh,r);return a.weights!==void 0&&s.traverse(function(o){if(o.isMesh)for(let c=0,l=a.weights.length;c<l;c++)o.morphTargetInfluences[c]=a.weights[c]}),s})}loadNode(e){let t=this.json,n=this,a=t.nodes[e],r=n._loadNodeShallow(e),s=[],o=a.children||[];for(let l=0,d=o.length;l<d;l++)s.push(n.getDependency("node",o[l]));let c=a.skin===void 0?Promise.resolve(null):n.getDependency("skin",a.skin);return Promise.all([r,Promise.all(s),c]).then(function(l){let d=l[0],f=l[1],h=l[2];h!==null&&d.traverse(function(p){p.isSkinnedMesh&&p.bind(h,w_)});for(let p=0,b=f.length;p<b;p++)d.add(f[p]);if(d.userData.pivot!==void 0&&f.length>0){let p=d.userData.pivot,b=f[0];d.pivot=new N().fromArray(p),d.position.x-=p[0],d.position.y-=p[1],d.position.z-=p[2],b.position.set(0,0,0),delete d.userData.pivot}return d})}_loadNodeShallow(e){let t=this.json,n=this.extensions,a=this;if(this.nodeCache[e]!==void 0)return this.nodeCache[e];let r=t.nodes[e],s=r.name?a.createUniqueName(r.name):"",o=[],c=a._invokeOne(function(l){return l.createNodeMesh&&l.createNodeMesh(e)});return c&&o.push(c),r.camera!==void 0&&o.push(a.getDependency("camera",r.camera).then(function(l){return a._getNodeRef(a.cameraCache,r.camera,l)})),a._invokeAll(function(l){return l.createNodeAttachment&&l.createNodeAttachment(e)}).forEach(function(l){o.push(l)}),this.nodeCache[e]=Promise.all(o).then(function(l){let d;if(r.isBone===!0?d=new ns:l.length>1?d=new $t:l.length===1?d=l[0]:d=new Zt,d!==l[0])for(let f=0,h=l.length;f<h;f++)d.add(l[f]);if(r.name&&(d.userData.name=r.name,d.name=s),Xi(d,r),r.extensions&&br(n,d,r),r.matrix!==void 0){let f=new Ue;f.fromArray(r.matrix),d.applyMatrix4(f)}else r.translation!==void 0&&d.position.fromArray(r.translation),r.rotation!==void 0&&d.quaternion.fromArray(r.rotation),r.scale!==void 0&&d.scale.fromArray(r.scale);if(!a.associations.has(d))a.associations.set(d,{});else if(r.mesh!==void 0&&a.meshCache.refs[r.mesh]>1){let f=a.associations.get(d);a.associations.set(d,{...f})}return a.associations.get(d).nodes=e,d}),this.nodeCache[e]}loadScene(e){let t=this.extensions,n=this.json.scenes[e],a=this,r=new $t;n.name&&(r.name=a.createUniqueName(n.name)),Xi(r,n),n.extensions&&br(t,r,n);let s=n.nodes||[],o=[];for(let c=0,l=s.length;c<l;c++)o.push(a.getDependency("node",s[c]));return Promise.all(o).then(function(c){for(let d=0,f=c.length;d<f;d++){let h=c[d];h.parent!==null?r.add(C0(h)):r.add(h)}let l=d=>{let f=new Map;for(let[h,p]of a.associations)(h instanceof qn||h instanceof ln)&&f.set(h,p);return d.traverse(h=>{let p=a.associations.get(h);p!=null&&f.set(h,p)}),f};return a.associations=l(r),r})}_createAnimationTracks(e,t,n,a,r){let s=[],o=e.name?e.name:e.uuid,c=[];function l(p){p.morphTargetInfluences&&c.push(p.name?p.name:p.uuid)}Ha[r.path]===Ha.weights?(l(e),e.isGroup&&e.children.forEach(l)):c.push(o);let d;switch(Ha[r.path]){case Ha.weights:d=da;break;case Ha.rotation:d=ha;break;case Ha.translation:case Ha.scale:d=Da;break;default:n.itemSize===1?d=da:d=Da;break}let f=a.interpolation!==void 0?g_[a.interpolation]:$a,h=this._getArrayFromAccessor(n);for(let p=0,b=c.length;p<b;p++){let g=new d(c[p]+"."+Ha[r.path],t.array,h,f);a.interpolation==="CUBICSPLINE"&&this._createCubicSplineTrackInterpolant(g),s.push(g)}return s}_getArrayFromAccessor(e){let t=e.array;if(e.normalized){let n=Rf(t.constructor),a=new Float32Array(t.length);for(let r=0,s=t.length;r<s;r++)a[r]=t[r]*n;t=a}return t}_createCubicSplineTrackInterpolant(e){e.createInterpolant=function(n){let a=this instanceof ha?Tf:Zl;return new a(this.times,this.values,this.getValueSize()/3,n)},e.createInterpolant.isInterpolantFactoryMethodGLTFCubicSpline=!0}};function S_(i,e,t){let n=e.attributes,a=new _n;if(n.POSITION!==void 0){let o=t.json.accessors[n.POSITION],c=o.min,l=o.max;if(c!==void 0&&l!==void 0){if(a.set(new N(c[0],c[1],c[2]),new N(l[0],l[1],l[2])),o.normalized){let d=Rf(Ss[o.componentType]);a.min.multiplyScalar(d),a.max.multiplyScalar(d)}}else{console.warn("THREE.GLTFLoader: Missing min/max properties for accessor POSITION.");return}}else return;let r=e.targets;if(r!==void 0){let o=new N,c=new N;for(let l=0,d=r.length;l<d;l++){let f=r[l];if(f.POSITION!==void 0){let h=t.json.accessors[f.POSITION],p=h.min,b=h.max;if(p!==void 0&&b!==void 0){if(c.setX(Math.max(Math.abs(p[0]),Math.abs(b[0]))),c.setY(Math.max(Math.abs(p[1]),Math.abs(b[1]))),c.setZ(Math.max(Math.abs(p[2]),Math.abs(b[2]))),h.normalized){let g=Rf(Ss[h.componentType]);c.multiplyScalar(g)}o.max(c)}else console.warn("THREE.GLTFLoader: Missing min/max properties for accessor POSITION.")}}a.expandByVector(o)}i.boundingBox=a;let s=new gn;a.getCenter(s.center),s.radius=a.min.distanceTo(a.max)/2,i.boundingSphere=s}function D0(i,e,t){let n=e.attributes,a=[];function r(s,o){return t.getDependency("accessor",s).then(function(c){i.setAttribute(o,c)})}for(let s in n){let o=Ef[s]||s.toLowerCase();o in i.attributes||a.push(r(n[s],o))}if(e.indices!==void 0&&!i.index){let s=t.getDependency("accessor",e.indices).then(function(o){i.setIndex(o)});a.push(s)}return rt.workingColorSpace!==Bn&&"COLOR_0"in n&&console.warn(`THREE.GLTFLoader: Converting vertex colors from "srgb-linear" to "${rt.workingColorSpace}" not supported.`),Xi(i,e),S_(i,e,t),Promise.all(a).then(function(){return e.targets!==void 0?v_(i,e.targets,t):i})}var N0=[{author:"DinseyPixarCarsModels (https://sketchfab.com/DinseyPixarCarsModels)",license:"CC-BY-4.0 (http://creativecommons.org/licenses/by/4.0/)",source:"https://sketchfab.com/3d-models/boost-99ac6d58956f4bc494eb059626fd52e3",title:"Boost"},{author:"DinseyPixarCarsModels (https://sketchfab.com/DinseyPixarCarsModels)",license:"CC-BY-4.0 (http://creativecommons.org/licenses/by/4.0/)",source:"https://sketchfab.com/3d-models/dj-13f61e6a113e41deaeb4b7a33adf5d72",title:"DJ"},{author:"DinseyPixarCarsModels (https://sketchfab.com/DinseyPixarCarsModels)",license:"CC-BY-4.0 (http://creativecommons.org/licenses/by/4.0/)",source:"https://sketchfab.com/3d-models/wingo-7a877cb67d13476eb297045e3d316679",title:"Wingo"},{author:"DinseyPixarCarsModels (https://sketchfab.com/DinseyPixarCarsModels)",license:"CC-BY-4.0 (http://creativecommons.org/licenses/by/4.0/)",source:"https://sketchfab.com/3d-models/snot-rod-1fca204d9c4747f087431a7470192159",title:"Snot Rod"},{author:"DinseyPixarCarsModels (https://sketchfab.com/DinseyPixarCarsModels)",license:"CC-BY-4.0 (http://creativecommons.org/licenses/by/4.0/)",source:"https://sketchfab.com/3d-models/lightning-mcqueen-xbox-360-e81089406c504b72a6511462a5ea5a7c",title:"Lightning McQueen (Xbox 360)"},{author:"DinseyPixarCarsModels (https://sketchfab.com/DinseyPixarCarsModels)",license:"CC-BY-4.0 (http://creativecommons.org/licenses/by/4.0/)",source:"https://sketchfab.com/3d-models/sally-disney-pixar-cars-36f0d086bf7c4568be658f0d846ad223",title:"Sally | Disney-Pixar Cars"},{author:"SidewalkNZ (https://sketchfab.com/SidewalkNZ)",license:"CC-BY-4.0 (http://creativecommons.org/licenses/by/4.0/)",source:"https://sketchfab.com/3d-models/doc-hudson-ebe5462e4ea74be18367ed44b3ae2076",title:"Doc Hudson"},{author:"zairiq-123 (https://sketchfab.com/zairiq-123)",license:"CC-BY-4.0 (http://creativecommons.org/licenses/by/4.0/)",source:"https://sketchfab.com/3d-models/the-king-strip-weathers-cars-eb609516c95346a888f839b46d89d6bd",title:"the king strip weathers cars"}];var U0=()=>globalThis.__apexBuffer("./assets/packed/0.glb.ar?v=274b16c007a8c8",2909638,null,5215256);var O0=()=>globalThis.__apexBuffer("./assets/packed/1.glb.ar?v=271346921c8a84",3880890,null,6927628);var B0=()=>globalThis.__apexBuffer("./assets/packed/2.glb.ar?v=26d104115d3266",2446081,null,4904348);var z0=()=>globalThis.__apexBuffer("./assets/packed/3.glb.ar?v=5e92b38ccbe8ff",1706085,null,3391916);var H0=()=>globalThis.__apexBuffer("./assets/packed/4.glb.ar?v=fc59b59e8a95bf",3470363,null,5356440);var G0=()=>globalThis.__apexBuffer("./assets/packed/5.glb.ar?v=82432c95d0ece4",2196048,null,4129536);var V0=()=>globalThis.__apexBuffer("./assets/packed/6.glb.ar?v=c184ca2277b234",2675630,null,4486472);var j0=()=>globalThis.__apexBuffer("./assets/packed/7.glb.ar?v=b907bb3dffe9ae",1929566,null,3307688);var W0=()=>globalThis.__apexBuffer("./assets/packed/8.glb.ar?v=feda23a7235a9f",1808355,null,6605372);var q0=()=>globalThis.__apexBuffer("./assets/packed/9.glb.ar?v=3a7f1ec5c5ba46",1890808,null,6830108);var X0=()=>globalThis.__apexBuffer("./assets/packed/10.glb.ar?v=13f5cbb5817091",1828563,null,6651260);var K0=()=>globalThis.__apexBuffer("./assets/packed/11.glb.ar?v=21d7e68c009f81",1942962,null,7083312);var J0=()=>globalThis.__apexBuffer("./assets/packed/12.glb.ar?v=ed95c8a296f6cb",2145566,null,7060564);var Y0=()=>globalThis.__apexBuffer("./assets/packed/13.glb.ar?v=e8acba0c252123",2335886,null,7855736);var Z0=()=>globalThis.__apexBuffer("./assets/packed/14.glb.ar?v=090a642f5af51d",2457922,null,8501652);var vn=[["Boost","#97959f","#c056ff","Street coupe","328 kW","1,260 kg"],["DJ","#145ac9","#47efff","Sound van","296 kW","1,450 kg"],["Wingo","#873bd4","#aaff25","Aero coupe","308 kW","1,210 kg"],["Snot Rod","#f35a11","#ff812d","Supercharged V8","410 kW","1,520 kg"],["McQueen","#c81716","#ff3720","Stock car","480 kW","1,480 kg"],["Sally","#76acdc","#60d7ff","Sports coupe","268 kW","1,340 kg"],["Doc Hudson","#184480","#9ebee0","Classic racer","310 kW","1,650 kg"],["The King","#22bef7","#29cafa","Winged stock car","445 kW","1,500 kg"],...Ti.map(i=>[i.name,i.hex,["#ff3924","#ff3924","#dfe4f0","#afc4da","#d9e5ec","#2aebae","#a1b0c2"][i.id-8],i.make,i.power+" "+i.unit,i.weight.toLocaleString("en-US")+" kg"])];var Ql=[p0,m0,b0,g0,x0,v0,y0,_0,M0,w0,S0,A0,T0,E0,R0];document.getElementById("credits").textContent=N0.map(i=>[i.title,i.author,i.source,i.license].join(`
`)).join(`

`)+`
Adapted for racing: silhouette fit, bodywork, lacquer, tyres, wheel pivots and expressions.`;var If=[U0,O0,B0,z0,H0,G0,V0,j0,W0,q0,X0,K0,J0,Y0,Z0];async function kf(i,e){if(await d0(),!e){let h=typeof If[i]=="function"?await If[i]():If[i];e=h.byteOffset===0&&h.byteLength===h.buffer.byteLength?h.buffer:h.slice().buffer}let{scene:t,scenes:n,parser:a}=await new Jl().setMeshoptDecoder(di).parseAsync(e,""),r=new $t,s=t.getObjectByName("Shell"),o=[];r.add(s);let c=i===6&&n[1],l=[],d=[];if(c)for(let h of["Fabulous","Headset"]){let p=c.getObjectByName(h);s.add(p),d.push(p)}for(let h of["FL","RL","FR","RR"]){let p=t.getObjectByName(h),b=new $t,g=new $t;if(g.position.copy(p.position),p.position.set(0,0,0),b.add(p),c){let m=c.getObjectByName("Red"+h);m.position.set(0,0,0),b.add(m),l.push({red:m,original:p})}let u=s.getObjectByName("Upright"+h);u&&(u.position.set(0,0,0),g.add(u)),g.add(b),r.add(g),o.push({wh:g,rotor:b,x:g.position.x,y:g.position.y,f:h[0]==="F"?-1:1})}r.traverse(h=>{if(!h.isMesh)return;let p=a.associations.get(h);if(p?.primitives!=null&&h.morphTargetInfluences&&a.json.meshes[p.meshes].primitives[p.primitives].targets?.every(g=>Object.values(g).every(u=>!a.json.accessors[u].sparse&&!("bufferView"in a.json.accessors[u])))&&(h.geometry.morphAttributes={},delete h.morphTargetInfluences,delete h.morphTargetDictionary),h.material.map&&(h.material.map.anisotropy=8),h.material.name==="Metal and rubber"||h.material.name==="Eyelid assembly"||h.material.emissiveMap)for(let b of[h.material.map,h.material.roughnessMap,h.material.emissiveMap])b&&(b.anisotropy=1,b.generateMipmaps=!1,b.minFilter=bt);h.castShadow=h.receiveShadow=!0});let f={id:i,root:r,body:s,wheels:o,lod:h0(r,i,a)};return c&&(f.outfit=h=>{if(h!==f.suit){f.suit=h;for(let{red:p,original:b}of l)b.visible=!h,p.visible=!!h;d[0].visible=h>=2,d[1].visible=h===3}},f.outfit(0)),f.display=u0(s,i),f.driver=a0(f),f.seat=f0(s,i),f}var tb=Ag($0());var Ki=i=>document.getElementById(i),Ga=vn.map(([i],e)=>(e>=8?e:e===4?"Lightning McQueen":i)+".glb"),$l=globalThis.__apexHD,Bo=new Map,eb=i=>{let e=new Set,t=new Set,n=new Set;i.lod(0),i.root.traverse(a=>{if(a.isMesh){n.add(a.geometry),t.add(a.material);for(let r of Object.values(a.material))r?.isTexture&&e.add(r)}}),n.forEach(a=>a.dispose()),t.forEach(a=>a.dispose()),e.forEach(a=>a.dispose())};async function E_(i,e){let t=Bo.get(Ga[i]);if(t)return t.arrayBuffer();let n=$l?.[i];if(!n)throw Error("Choose "+Ga[i]);let a=await Promise.all(n.blocks.map(([s,o])=>globalThis.__apexBuffer(s,o,e))),r;if(n.codec===2){if(e.aborted)throw new DOMException("Cancelled","AbortError");let s=new Uint8Array(await new Blob(a).arrayBuffer());r=(await(await globalThis.__apexReader)(s,n.bytes)).buffer}else{let s=new Blob(a).stream().pipeThrough(new DecompressionStream("gzip"));r=await new Response(s).arrayBuffer()}if(r.byteLength!==n.bytes)throw Error("Incomplete 4K model");if(n.codec===1&&(0,tb.meshStreams)(new Uint8Array(r),!0),globalThis.crypto?.subtle){let s=await crypto.subtle.digest("SHA-256",r);if([...new Uint8Array(s)].map(o=>o.toString(16).padStart(2,"0")).join("")!==n.sha256)throw Error("4K model verification failed")}return r}function nb(i,e,t,n,a){let r=new Array(vn.length),s=new Map,o=new Map,c=[],l=Ki("quality"),d=Ki("masters"),f=-1,h=!1,p=0,b=null,g=0,u=y=>(y.root.visible=!1,e.install(y.root),t.install(y.root),i.add(y.root),r[y.id]=y,n(),y);function m(y){if(s.has(y)){let A=s.get(y);return s.delete(y),s.set(y,A),Promise.resolve(A)}if(!o.has(y)){let A=kf(y).then(T=>(s.set(y,T),u(T))).finally(()=>o.delete(y));o.set(y,A)}return o.get(y)}function v(y){if(!a)for(let[A,T]of s){if(s.size<=8)break;A===p||A===f||y.includes(A)||T.root.visible||(i.remove(T.root),s.delete(A),r[A]=void 0,c.push(T))}}function M(){if(b?.abort(),b=null,f>=0){let y=r[f];i.remove(y.root),c.push(y),r[f]=s.get(f),i.add(r[f].root),f=-1}l.disabled=!1,l.textContent="Load 4K",l.title=$l?.[p]?"Load full geometry and 4K materials":"Select "+Ga[p]+" from the Masters folder",n()}async function _(){if(!h||!s.has(p)||f===p||b)return;let y=p;if(!$l?.[y]&&!Bo.has(Ga[y]))return;let A=b=new AbortController,{signal:T}=A;l.textContent="Loading\u2026",l.title="Cancel the 4K download";try{let I=await E_(y,T);if(T.aborted)return;let k=await kf(y,I);if(T.aborted||p!==y){eb(k);return}i.remove(r[y].root),u(k),f=y,l.textContent="4K on",l.title="Return to the race model"}catch(I){if(T.aborted)return;h=!1,l.textContent="Retry 4K",l.title=I.message,console.warn(I.message)}finally{b===A&&(b=null)}}l.onclick=()=>{if(f===p||b){h=!1,M();return}!Bo.has(Ga[p])&&!$l?.[p]?d.click():(h=!0,_())},d.onchange=async y=>{for(let A of y.target.files)Ga.includes(A.name)&&Bo.set(A.name,A);if(d.value="",!Bo.has(Ga[p])){l.title="Choose "+Ga[p],l.textContent="Select GLB";return}h=!0,await _()};function S(y){let A=++g;if(p!==y&&(p=y,M()),r[y]){Ki("progress").hidden=!0,m(y),_();return}Ki("progress").hidden=!1,Ki("wait").textContent="Preparing "+vn[y][0]+"\u2026",Ki("retry").hidden=!0,l.disabled=!0,m(y).then(()=>{A===g&&(Ki("progress").hidden=!0,l.disabled=!1,_())}).catch(T=>{A===g&&(Ki("wait").textContent="Car could not load",Ki("retry").hidden=!1,Ki("retry").onclick=()=>S(y),console.warn(T.message))})}async function w(y,A,T){let I=0,k=y.slice();async function E(){for(;k.length&&!T.aborted;)await m(k.shift()),T.aborted||A(++I)}await Promise.all([E(),E(),E()])}function x(y){for(v(y);c.length;)eb(c.pop())}return{fleet:r,ready:m,prepare:w,finish:x,focus:S,get selected(){return p},get master(){return f}}}var Lt=i=>document.getElementById(i),Ei=i=>(+i.toFixed(1)).toLocaleString("en-US"),R_=["A low tuner with a high rear wing and a purple underbody glow. Hold Shift to use nitrous.","A bank of moving subwoofers and a live equalizer sit under the rear window. Try the rear view at night.","The top of the ladder wing is best seen from above. Check the green lights along the sills at dawn.","The supercharger linkage opens under throttle. Select Revving in the side view to see the exhaust flare.","Use the side view for the lightning graphic, then switch to a close-up to check the printed sponsors.","Use the spoiler control in the inspector. The wing also extends as road speed builds.","Switch between whitewalls, red wheels, racing livery and the pit headset in the inspector.","The long nose and high rear wing give this stock car its distinctive silhouette. Check the side view for the decals.","The 1988 AOR transaxle. Switch on the lights in the inspector to raise both headlamp pods.","The upright-headlamp European 930 with the factory power kit. The period four-speed car is modelled here.","The 4.0-litre straight-six with a five-speed ZF gearbox, wire wheels and a Silver Birch finish.","Early V540 specification. The period engine outputs and kerb weight are estimates for this variant.","The original 4.3-litre V8 with the manual six-speed gearbox and optional 19-inch wheels.","The current standard Vantage uses the updated 680 PS rating. The earlier launch car was rated at 665 PS.","Short-wheelbase G11 with the M Sport package. DIN weight is shown. The equivalent EU value is 1,900 kg."],ib=["Tuners","Racers","Classics","Modern"];function ab(i,e,t,n){let a=Lt("dataSheet"),r=Lt("revs"),s=Lt("groups"),o=ib.map((u,m)=>{let v=document.createElement("button");return v.textContent=u,v.onclick=()=>t(4*m),s.insertBefore(v,Lt("switch")),v});function c(u){o.forEach((m,v)=>m.setAttribute("aria-pressed",String(v===u>>2))),Lt("dataButton").title="View "+vn[u][0]+" specifications \xB7 D",a.open&&h()}let l=Lt("curve"),d=l.getContext("2d");function f(){let u=e(),m=Ti[u-8];if(!m)return;let v=Number(r.max),M=+r.value,_=Number(r.min),S=i.full_load(u,M),w=S*M*Math.PI/3e4;Lt("tacho").textContent=Ei(M)+" rpm",Lt("newtons").textContent=Ei(S)+" Nm",Lt("power").textContent=Ei(w)+" kW";let x=T=>86+942*(T-_)/(v-_);d.clearRect(0,0,1114,255),d.font="24px B,sans-serif",d.textAlign="left",d.textBaseline="middle";for(let T=0;T<=4;T++){let I=218-48*T;d.fillStyle="#ffffff28",d.fillRect(86,I,942,1.6),d.textAlign="right",d.fillStyle="#ffa275",d.fillText(String(Math.round(m.kW*T/4)),72,I),d.textAlign="left",d.fillStyle="#75dcca",d.fillText(String(Math.round(m.torqueNm*T/4)),1040,I)}let y=[_,v];for(let T=Math.ceil((_+320)/1e3)*1e3;T<v-330;T+=1e3)y.push(T);for(let T of y){let I=x(T);d.fillStyle="#ffffff16",d.fillRect(I,26,1.5,192),d.textAlign="center",d.fillStyle="#bac5d5",d.fillText(String(T),I,240)}let A=(T,I)=>{d.strokeStyle=T,d.lineWidth=4.7,d.beginPath();for(let k=0;k<=300;k++){let E=_+(v-_)*k/300,L=218-192*I(E,i.full_load(u,E));d.lineTo(x(E),L)}d.stroke(),d.beginPath(),d.arc(x(M),218-192*I(M,S),7.5,0,Math.PI*2),d.fillStyle=T,d.fill()};d.fillStyle="#ffffff88",d.fillRect(x(M)-1.25,12,2.5,207),A("#ffa275",(T,I)=>T*I*Math.PI/(3e4*m.kW)),A("#75dcca",(T,I)=>I/m.torqueNm)}function h(){let u=e(),m=Ti[u-8],[v,,M,_,S,w]=vn[u];Lt("series").textContent=m?m.make+"   /   "+m.model:"Apex Run   /   "+ib[u>>2],Lt("dataTitle").textContent=v.toUpperCase(),Lt("dataImage").src=Ql[u],Lt("dataImage").alt=v,Lt("history").textContent=R_[u],a.style.setProperty("--accent",M);let x=Lt("dataValues");x.replaceChildren();function y(T,I){let k=document.createElement("dt"),E=document.createElement("dd");k.textContent=T,E.textContent=I,x.append(k,E)}if(Lt("dyno").hidden=!m,Lt("balance").hidden=!m,!m){y("Format",_),y("Power",S),y("Mass",w),y("Power to mass",Math.round(parseInt(S)*1e3/parseFloat(w.replace(",","")))+" kW/t"),y("Nitrous",u<4?"Equipped":"\u2014"),Lt("basis").textContent="The film cars use game-specific performance estimates.";return}y("Rated power",S+"  /  "+Math.round(m.kW/.745699872)+" hp  \xB7  "+Ei(m.kW)+" kW"),y("Power peak",Ei(m.powerRPM)+" rpm");let A=Ei(m.peakFrom)+(m.peakFrom===m.peakTo?"":"\u2013"+Ei(m.peakTo));y("Torque",Ei(m.torqueNm)+" Nm at "+A+" rpm"),y("Mass",w+" "+m.weightUnit),y("Power to mass",Ei(m.kW*1e3/m.weight)+" kW/t"),y("Transmission",m.gearbox+"  \xB7  "+m.drivetrain),y("Paint",m.paint),Lt("frontLoad").style.width=m.front+"%",Lt("frontAxle").textContent="Front "+Ei(m.front)+"%",Lt("rearAxle").textContent=Ei(100-m.front)+"% rear",Lt("loadNote").textContent="Static balance  \xB7  "+m.balanceSource,Lt("basis").textContent="Full load in the simulation. The curve between published peaks is estimated.",r.min=m.idle,r.max=m.limiter,r.step=1,r.value=m.powerRPM,f()}function p(){n()&&(h(),a.showModal(),Lt("closeData").focus())}function b(){a.close()}Lt("dataButton").onclick=p,Lt("closeData").onclick=b,Lt("dataPrev").onclick=()=>t(e()-1),Lt("dataNext").onclick=()=>t(e()+1),r.oninput=f,l.onpointerdown=u=>{l.setPointerCapture(u.pointerId),g(u)},l.onpointermove=u=>{l.hasPointerCapture(u.pointerId)&&g(u)};function g(u){let m=l.getBoundingClientRect(),v=((u.clientX-m.left)/m.width*1114-86)/942;r.value=+r.min+v*(r.max-r.min),f()}return a.addEventListener("click",u=>{let m=a.getBoundingClientRect();u.target===a&&(u.clientX<m.left||u.clientY<m.top||u.clientX>m.right||u.clientY>m.bottom)&&b()}),a.addEventListener("keydown",u=>{u.target!==r&&["ArrowRight","ArrowLeft"].includes(u.code)&&(u.preventDefault(),t(e()+(u.code==="ArrowRight"?1:-1)))}),{show:p,close:b,selected:c,get open(){return a.open}}}var rb="./assets/env/first-light.webp?v=7103ef3395a3cc";var sb="./assets/env/shelter.webp?v=b130f93f3728c7";var C_=`
  vec3 atten=texture2D(terrainShelter,projectedTerrain).rgb;
  float isDusk=smoothstep(.07,.39,sunPhase.x);
  float lightsOut=smoothstep(.451,.824,sunPhase.x);
  float shadowLoss=mix(atten.g,atten.b,isDusk);
  if(sunPhase.x>.26&&sunPhase.x<.38)shadowLoss=texture2D(dawnShelter,projectedTerrain).r;
  float farCamera=smoothstep(93.,165.,length(vViewPosition));
  float coverDistance=mix(1.,farCamera,sunPhase.y);
  float direct=shadowLoss*coverDistance*(1.-lightsOut);
  vec3 warmth=mix(vec3(.473,.415,.312),vec3(.545,.397,.28),isDusk);
  diffuseColor.rgb*=1.-warmth*direct;
  diffuseColor.rgb*=1.-.47*atten.r;
`,ob=()=>Promise.all([jt(sb,!1,2),jt(rb,!1,2)]);function cb(i,[e,t]){let n=new WeakSet,a={value:[0,1]},r={value:e};return i.traverse(s=>{let o=s.material;if(!o?.userData?.road||n.has(o))return;n.add(o);let c=o.onBeforeCompile.bind(o),l=o.customProgramCacheKey();o.customProgramCacheKey=()=>l+"shelter",o.onBeforeCompile=(d,f)=>{c(d,f),d.uniforms.terrainShelter=r,d.uniforms.dawnShelter={value:t},d.uniforms.sunPhase=a;let h=`varying vec2 projectedTerrain;
`;d.vertexShader=h+d.vertexShader.replace("#include <begin_vertex>",`
        #include <begin_vertex>
        projectedTerrain=position.xz*(1./1600.);
       `),d.fragmentShader=h+`uniform sampler2D terrainShelter,dawnShelter; uniform vec2 sunPhase;
`+d.fragmentShader.replace("#include <color_fragment>",`#include <color_fragment>
`+C_)}}),(s,o)=>{a.value[0]=s,a.value[1]=o?1:0}}var ed=globalThis.__buffers.get("env/coast.bin");var lb="./assets/env/horizon.webp?v=d285a951a73866";var td=globalThis.__buffers.get("env/town.bin");var Pf=globalThis.__buffers.get("env/shore.bin");var gr=(i,e,t,n,a=!1)=>i.setAttribute(e,new ut(t,n,a)),db=new Int16Array(Pf.buffer,Pf.byteOffset,3200);function Lf(i,e){let t=_t.clamp((e+2399)*.5,0,3198.99),n=Math.floor(t);return i-.1*_t.lerp(db[n],db[n+1],t-n)}function Df(i,e,t){if(i>1220)return e;let n=Lf(i,t);return n<.01?Math.max(-1.3,n*.027)-.08:n<58?_t.lerp(Math.min(n*.027,e),e,_t.smoothstep(n,4,58)):e}var Ff=`
 vec3 district(vec2 uv){
  vec3 rgb=texture2D(ortho,(uv+2400.)/6400.).rgb;
  float value=dot(rgb,vec3(.233,.66,.107));
  vec3 matte=max(vec3(.009),rgb*1.16-value*.16);
  return matte*vec3(.963,.974,.948);
 }
`;function I_(i,e){let t=new DataView(ed.buffer,ed.byteOffset,ed.byteLength),n=t.getUint32(0,!0),a=t.getUint32(4,!0),r=t.getUint32(8,!0),s=new St,o=new Float32Array(n*3),c=new Int8Array(n*3),l=new Float32Array(n*2),d=12+a*12;for(let h=0;h<n;h++){let p=d+h*12,b=12+h*12,g=h<a?t.getFloat32(b,!0):t.getUint16(p,!0)*.1-2400,u=h<a?t.getFloat32(b+4,!0):t.getUint16(p+2,!0)*.01-10,m=h<a?t.getFloat32(b+8,!0):t.getUint16(p+4,!0)*.1-2400;o[h*3]=g,o[h*3+1]=Df(g,u,m),o[h*3+2]=m,c[h*3]=t.getInt8(p+8),c[h*3+1]=t.getInt8(p+9),c[h*3+2]=t.getInt8(p+10),l[h*2]=t.getInt16(p+6,!0)*.04,l[h*2+1]=t.getUint8(p+11)/16}gr(s,"position",o,3),gr(s,"normal",c,3,!0),gr(s,"shore",l,2),s.setIndex(new ut(new Uint16Array(t.buffer,t.byteOffset+d+12*n,r),1));let f=new xn({roughness:.944,color:16777215});return f.name="Dune reserve and beach fringe",f.customProgramCacheKey=()=>"coastland",f.onBeforeCompile=h=>{h.uniforms.ortho={value:e},h.vertexShader=`varying vec4 domain; attribute vec2 shore;
`+h.vertexShader.replace("#include <begin_vertex>",`#include <begin_vertex>
    domain=vec4(position.xz,shore);`),h.fragmentShader=`varying vec4 domain;uniform sampler2D ortho;
`+Ff+h.fragmentShader.replace("#include <map_fragment>",`
     vec3 rural=district(domain.xy);
     vec3 sand=mix(vec3(.302,.236,.163),vec3(.543,.457,.339),smoothstep(-5.,76.,domain.z));
     float wet=1.-smoothstep(22.,126.,domain.z);
     diffuseColor.rgb=mix(rural,sand,wet*(.75+.22*(1.-smoothstep(6.,116.,domain.z))));
     diffuseColor.rgb*=1.-.058*smoothstep(.15,6.5,domain.w);
   `)},Fn(i,s,f,!1,!1,"Horizon \xB7 coastal terrain")}function k_(i,e){let t=new Pt({side:yt,fog:!0,uniforms:e,name:"Zandvoort aan Zee",vertexShader:`
    #include <fog_pars_vertex>
    attribute vec3 colour;
    attribute vec2 lot;
    varying vec3 wallTint;
    varying vec4 level;
    varying float facing;
    uniform vec4 skyGrade;
    void main(){
      vec4 mvPosition=modelViewMatrix*vec4(position,1.);
      gl_Position=projectionMatrix*mvPosition;
      wallTint=colour*colour;
      facing=dot(normal,skyGrade.xyz);
      float d=normal.x*position.z-normal.z*position.x;
      level=vec4(d*.337,lot.x*.125,lot.y,normal.y);
      #include <fog_vertex>
    }`,fragmentShader:`
    #include <fog_pars_fragment>
    varying vec3 wallTint;
    varying vec4 level;
    varying float facing;
    uniform vec4 skyGrade;
    void main(){
      float timeSlot=skyGrade.w;
      float pulse=fract(level.z*7.35);
      float curtain=smoothstep(.75,1.,timeSlot);
      vec3 diffuse=mix(vec3(.497,.537,.584),vec3(.121,.132,.224),timeSlot);
      vec3 lit=mix(vec3(.938,.814,.719),vec3(.127,.136,.217),timeSlot)*max(facing,0.);
      vec3 outRGB=wallTint*(diffuse+lit);
      vec2 uv=level.xy;
      vec2 cell=floor(uv);
      vec2 aa=clamp(fwidth(uv),.015,.45);
      vec2 gate=1.-smoothstep(vec2(.29)-aa,vec2(.29)+aa,abs(fract(uv)-.5));
      float glint=fract(sin(dot(cell,vec2(2.714,11.47))+level.z)*437.211);
      float pane=gate.x*gate.y*(1.-step(.5,level.w));
      float res=smoothstep(.466,1.63,length(fwidth(uv)));
      pane=mix(pane,.31*(1.-step(.5,level.w)),res);
      outRGB*=1.-pane*(.54+.2*pulse-.187*glint);
      outRGB+=pane*mix(step(.693,glint),.208,res)*curtain*vec3(.92,.659,.293);
      gl_FragColor=vec4(outRGB,1.);
      #include <tonemapping_fragment>
      #include <colorspace_fragment>
      #include <fog_fragment>
    }`}),n=new DataView(td.buffer,td.byteOffset,td.byteLength),a=0,r=[];for(;a<n.byteLength;){let s=n.getUint32(a,!0);a+=4;let o=new St,c=new Float32Array(s*3),l=new Uint8Array(s*3),d=new Int8Array(s*3),f=new Uint8Array(s*2);for(let h=0;h<s;h++,a+=14){c[h*3]=n.getUint16(a,!0)*.1-2400,c[h*3+1]=n.getUint16(a+2,!0)*.01-10,c[h*3+2]=n.getUint16(a+4,!0)*.1-2400;for(let p=0;p<3;p++)d[h*3+p]=n.getInt8(a+6+p),l[h*3+p]=n.getUint8(a+9+p);f[h*2]=n.getUint8(a+12),f[h*2+1]=n.getUint8(a+13)}gr(o,"position",c,3),gr(o,"normal",d,3,!0),gr(o,"colour",l,3,!0),gr(o,"lot",f,2),r.push(Fn(i,o,t,!1,!1,"Beachfront \xB7 "+r.length))}return r}function P_(i,e){let t=new Gn(6070,8240);t.rotateX(-Math.PI/2),t.translate(-1830,.024,800);let n=new Pt({name:"North Sea",uniforms:e,fog:!0,vertexShader:`
     #include <fog_pars_vertex>
     varying vec3 seaPoint;
     void main(){seaPoint=position;vec4 mvPosition=viewMatrix*vec4(position,1.);gl_Position=projectionMatrix*mvPosition;
     #include <fog_vertex>
     }`,fragmentShader:`
     #include <fog_pars_fragment>
     varying vec3 seaPoint;
     uniform float tick;
     uniform vec4 skyGrade;
     float hash(vec2 p) {
        vec3 q=fract(p.xyx*vec3(.10813,.12312,.19877));
        q+=dot(q,q.yzx+19.2);return fract((q.y+q.x)*q.z);
     }
     float band(vec2 p){
       vec2 k=floor(p),f=fract(p);f=f*f*(3.-2.*f);
       return mix(mix(hash(k),hash(k+vec2(1.,0.)),f.x),mix(hash(k+vec2(0.,1.)),hash(k+vec2(1.)),f.x),f.y);
     }
     void main(){
       vec2 p=seaPoint.xz;
       vec3 look=normalize(cameraPosition-seaPoint);
       float d=length(cameraPosition-seaPoint);
       vec2 slosh=vec2(.93*p.x+.361*p.y,.93*p.y-.361*p.x);
       vec2 motion=vec2(tick*.914,tick*.54);
       float sw=band(slosh*vec2(.172,.041)-motion*.28);
       float ripple=band(slosh*vec2(.421,.194)+motion*.482);
       float deep=band(slosh*.009);
       vec3 n=normalize(vec3(.086*(sw-.5),1.,.11*(ripple-.5)));
       float sun=dot(skyGrade.xyz,reflect(-look,n));
       float highlight=pow(max(0.,sun),301.);
       float f=pow(1.-clamp(look.y,0.,1.),5.);
       vec3 a=mix(vec3(.021,.054,.091),vec3(.044,.134,.133),.26*sw+.64*deep);
       a=mix(a,vec3(.342,.471,.572),.43*f);
       vec3 tint=mix(vec3(1.),vec3(.262,.237,.363),skyGrade.w);
       vec3 colour=(a*(.821+.439*ripple)+vec3(4.21,2.35,1.235)*highlight)*tint;
       gl_FragColor=vec4(colour,1.);
       #include <tonemapping_fragment>
       #include <colorspace_fragment>
       #include <fog_fragment>
     }`});return Fn(i,t,n,!1,!1,"North Sea \xB7 swell")}var hb=()=>jt(lb,!1,2,!0);function fb(i,e){let t={...ji.clone(_e.fog),skyGrade:{value:new je},tick:{value:0}},n=I_(i,e),a=k_(i,t),r=P_(i,t),s=[...vs,No.moon.direction];return(o,c,l,d)=>{let f=s[l<.2?0:l>.8?3:l<.38?2:1];t.skyGrade.value.set(...f,l),t.tick.value=d;let h=c||o.position.y>23,p=l>.76&&o.position.y<32;n.visible=h,r.visible=h&&!p;for(let b of a){let g=b.geometry.boundingSphere;b.visible=h&&o.position.distanceTo(g.center)-g.radius<(p?665:2020)}}}function ub(i,e,t){let n=1287196945;function a(){return n=Math.imul(1664525,n)+1013904223>>>0,n/4294967296}let r=[],s=[];for(let l=0;l<17;l++){let d=Math.sqrt(a()),f=a()*6.283185,h=Math.cos(f),p=Math.sin(f),b=.57+.491*a(),g=h*d*1.043,u=p*d*1.043,m=.021+.063*a(),v=a()*6.283185,M=m*Math.cos(v),_=m*Math.sin(v),S=.091+.466*a();r.push(g-M,-.207,u-_,g+M,-.207,u+_,g+h*S,b,u+p*S);let w=.389+.19*a();s.push(w,w,.858+.417*a())}let o=new St;o.setAttribute("position",new en(r,3)),o.setAttribute("blade",new en(s,1));let c=new Pt({name:"Mown verge",side:yt,uniforms:{shade:i,sun:e,beat:t,viewRadius:{value:26}},vertexShader:`
   varying vec3 tuft;
   uniform vec3 shade,sun;
   uniform float beat,viewRadius;
   attribute vec4 seed;
   attribute vec2 info;
   attribute float blade;
   void main(){
     vec3 base=seed.xyz*vec3(.025,.001,.025);
     vec3 delta=base-cameraPosition;
     float r=dot(delta,delta)/(viewRadius*viewRadius);
     if(r>=1.){gl_Position=vec4(0.,0.,2.,1.);return;}
     float size=min(.167,seed.w*.000771);
     float spread=.071+size*.237;
     float rot=dot(base.xz,vec2(.4812,5.7343));
     float c=cos(rot),s=sin(rot);
     vec3 p=base;
     float fade=1.-smoothstep(.377,1.,r);
     p.y+=position.y*size*fade;
     p.xz+=mat2(c,s,-s,c)*position.xz*spread;
     float f=max(0.,position.y);
     p.x+=size*f*(.114+.101*sin(beat*2.31+.37*p.x+.82*p.z));
     gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);
     float tint=mod(info.y,256.)*.0039215686;
     vec3 grass=mix(vec3(.071,.101,.018),vec3(.171,.166,.064),tint);
     float bright=.76+.265*sun.y+.018*abs(s);
     tuft=grass*shade*bright*(.28+.872*blade)*(.91+floor(info.y/256.)*.001);
   }`,fragmentShader:`
   varying vec3 tuft;
   void main(){
     gl_FragColor=vec4(tuft,1.);
     #include <tonemapping_fragment>
     #include <colorspace_fragment>
   }`});return{geometry:o,material:c}}var pb="./assets/env/canopy.webp?v=dc8633d51e6ba3";var As=globalThis.__buffers.get("env/plants.bin");var mb=[[.6375,4.9091,.0392],[.8448,4.9117,.0394],[.9406,4.9033,.0391],[.6326,4.8956,.0386],[.9783,4.8918,.0388],[1.6526,1.0216,.1648],[2.3774,.9093,.1527],[1.3794,1.3204,.0964],[2.051,.9418,.1124],[1.3058,1.3655,.1744],[1.2505,.5985,.0417],[1.4751,.5679,.0407],[.9554,.5788,.0398],[1.0252,.4951,.0428],[2.6312,.2359,.0541],[.485,.4325,.0383],[.3103,.3799,.0359],[1.6372,.19,.2039],[.4538,.303,.0406],[1.9882,.1622,.1376],[.8586,.1928,.0576],[1.0064,.2511,.0554],[1.1629,.2792,.0629],[.8676,.4383,.0434],[.9792,.4245,.0437]];async function bb(i){let[e]=await Promise.all([jt(pb,!1,2,!0,!0),di.ready]),t={value:new N},n={value:new N},a={value:0},r=mb.map(([m,v,M])=>new Be(m,M)),s=[682,167,26],o=[338,78,0],c=ub(t,n,a),l=[],d=[],f=new Gn(1,1);for(let m=0;m<2;m++)d.push(new Pt({name:["Willow \xB7 thorn","Dune grass","Mown verge"][m],uniforms:{...ji.clone(_e.fog),shade:t,sun:n,beat:a,viewRadius:{value:s[m]},leaf:{value:e},form:{value:r}},fog:!0,side:yt,alphaToCoverage:!0,vertexShader:`
     #include <fog_pars_vertex>
     attribute vec4 seed;
     attribute vec2 info;
     varying vec2 coord;
     varying vec3 light;
     varying float cutoff;
     varying vec3 sward;
     uniform vec3 sun,shade;
     uniform vec2 form[25];
     uniform float viewRadius,beat;
     void main(){
      vec3 base=seed.xyz*vec3(.025,.001,.025);
      vec3 toward=cameraPosition-base;
      float z=length(toward);
      float fade=1.-smoothstep(0.731*viewRadius,viewRadius,z);
      vec2 dq=base.xz-vec2(408.71,796.778);
      vec2 gate=vec2(dot(dq,vec2(.391785,-.920057)),dot(dq,vec2(.920057,.391785)));
      if(gate.x>134. && gate.x<266. && gate.y>13.35 && gate.y<66.)fade=0.;
      if(fade<=0.){
        gl_Position=vec4(0.,0.,2.,1.);
        return;
      }
      toward/=max(.001,z);
      vec2 front=normalize(toward.xz+vec2(.00001,.0));
      vec2 lat=vec2(front.y,-front.x);
      float k=mod(info.x,256.);
      vec2 meta=form[int(k)];
      float tint=mod(info.y,256.)*.003921569;
      float size=.001*seed.w;
      float value=floor(info.y/256.)/164.;
      float width=meta.x*floor(info.x/256.)*.01*mix(.752,1.,1.-step(5.,k));
      float phase=dot(base,vec3(153.841,8.4,78.73));
      float var=fract(phase);
      vec2 u=uv;
      u.x=mix(u.x,1.-u.x,step(.5,var));
      coord=(vec2(mod(k,5.),4.-floor(k*.2))+u*.993+.0035)*.2;
      // Less vertical when looking down. Ground contact stays fixed as the camera rotates.
      float level=clamp(uv.y-meta.y*mix(.76,.94,step(5.,k)),-.18,1.);
      float along=level*size;
      float bend=smoothstep(.1,.93,uv.y)*(.031*sin(.7*base.x+.17*base.z+beat*1.98)+.018*sin(2.15*beat+phase));
      vec3 v=base;
      v.y+=along-size*.013;
      v.xz+=lat*((uv.x-.5)*size*width);
      v.xz+=vec2(.7,.3)*bend*size*clamp(1./size,.107,1.);
      v.xz-=front*(uv.y-.412)*size*smoothstep(.37,.976,toward.y)*.715;
      vec4 mvPosition=modelViewMatrix*vec4(v,1.);
      gl_Position=projectionMatrix*mvPosition;
      float tree=1.-step(5.,k);
      float straw=step(16.5,k);
      float bush=1.-step(9.5,k);
      float gold=step(9.5,k)*(1.-step(14.5,k));
      float herb=step(14.5,k)*(1.-step(16.5,k));
      vec3 tintA=mix(vec3(.774,1.13,.681),vec3(1.135,1.11,.814),tint);
      vec3 tintB=mix(vec3(.761,1.068,.568),vec3(1.116,1.177,.984),tint);
      vec3 strawColor=mix(vec3(.672,1.062,.585),vec3(1.373,1.241,.836),tint);
      vec3 soft=mix(tintB,tintA,bush);
      soft=mix(soft,strawColor,straw);
      soft=mix(soft,vec3(.918,1.57,.944),gold*.73);
      soft*=1.+.172*tree+.287*(bush-tree)+.367*gold-.26*herb;
      // Rounded crown normal approximates the broad lighting across each clump.
      vec3 normal=normalize(vec3(lat.x*(uv.x-.5)*1.86+.39*front.x,.07+level*1.13,lat.y*(uv.x-.5)*1.86+.39*front.y));
      float lit=.61+.64*max(dot(normal,sun),0.)+.22*max(dot(-toward,sun),0.);
      float shadow=mix(.421,1.093,smoothstep(.023,.81,uv.y));
      float clipped=1.-smoothstep(.104,.323,size);
      float distanceSoft=smoothstep(.014,.267,z*.001/max(.002,size));
      float dry=step(9.5,k);
      vec3 dryColor=mix(vec3(.072,.103,.029),vec3(.207,.151,.064),tint);
      vec3 living=mix(vec3(.046,.062,.021),vec3(.106,.123,.058),tint);
      vec3 velvet=mix(vec3(.066,.103,.027),vec3(.116,.137,.047),tint);
      sward=mix(mix(living,dryColor,dry),velvet,clipped);
      sward*=mix(.26,.82,clipped)*mix(.48,1.,uv.y);
      // Converge to the underlying grass albedo as the leaves become sub-pixel.
      float attenuation=1.-(.44*clipped+.18*dry+.23*distanceSoft);
      light=shade*mix(soft,vec3(1.),clipped*.9)*mix(value,1.,.71*clipped);
      light*=mix(lit*shadow,1.,clipped*.8);
      sward*=light;
      light*=attenuation;
      cutoff=.436-mix(.014,.18,distanceSoft)+.043*clipped;
      cutoff=mix(.94,cutoff,fade);
      #include <fog_vertex>
     }`,fragmentShader:`
     #include <fog_pars_fragment>
     varying vec2 coord;
     varying vec3 light;
     varying float cutoff;
     varying vec3 sward;
     uniform sampler2D leaf;
     void main(){
       vec4 g=texture2D(leaf,coord);
       if(g.a<=cutoff*.72)discard;
       float alpha=smoothstep(cutoff*.72,cutoff*1.42,g.a);
       gl_FragColor=vec4(g.rgb*light+sward,alpha);
       #include <tonemapping_fragment>
       #include <colorspace_fragment>
       #include <fog_fragment>
     }`}));d.push(c.material);let h=new DataView(As.buffer,As.byteOffset,As.byteLength),p=0,b=()=>{let m=h.getUint32(p,!0);return p+=4,m};for(;p<As.length;){let m=b(),v=b(),M=b(),_=()=>new N(b()*.025,b()*.001,b()*.025),S=new _n(_(),_()),w=b()*.001,x=new Uint16Array(M*6);di.decodeGltfBuffer(new Uint8Array(x.buffer),M,12,As.subarray(p,p+m),"ATTRIBUTES"),p+=m;let y=new or().copy(v===2?c.geometry:f),A=new cr(x,6,1);y.setAttribute("seed",new Qt(A,4,0,!1)),y.setAttribute("info",new Qt(A,2,4,!1)),y.instanceCount=M;let T=new Tt(y,d[v]);T.matrixAutoUpdate=!1,T.name=d[v].name,S.expandByScalar(w*1.72),y.boundingSphere=S.getBoundingSphere(new gn),T.visible=!1,i.add(T),l.push({box:S,obj:T,layer:v})}let g=[new N(1.45,1.43,1.39),new N(1.614,.92,.689),new N(.139,.159,.304)],u=[new N(.627,.742,.238),new N(-.958,.081,.276),new N(.54,.573,.61)];return(m,v,M,_,S)=>{let w=_<.2?0:_>.8?2:1;a.value=S,t.value.copy(g[w]),n.value.copy(u[w]);let x=M?s:o;for(let[y,A]of d.entries())A.uniforms.viewRadius.value=x[y];for(let{box:y,obj:A,layer:T}of l)A.visible=x[T]>0&&y.distanceToPoint(m.position)<x[T]}}var nd=globalThis.__buffers.get("env/ga.bin");var gb=[[617.4277,8.6819,600.7526,-.7642,-.645,3.6],[588.1273,6.3543,653.0995,-.6733,-.7394,3.1],[581.9045,5.7433,660.0473,-.4521,-.892,2.77],[577.7337,5.614,660.5502,-.4164,-.9092,2.99],[583.1551,6.2953,662.7652,-.8182,-.5749,3.85],[571.5124,4.3482,684.9659,-.9918,-.1278,4.07],[559.4053,4.1919,694.0823,-.8491,-.5282,2.88],[572.8951,4.116,700.4298,-.977,-.2134,3.26],[565.9425,3.7162,711.5307,-.6684,-.7438,4.04],[569.3312,4.5235,712.9982,-.6082,-.7938,3.6],[563.0499,3.7932,719.322,-.9224,-.3863,2.62],[547.031,3.4835,741.6359,-.5312,-.8473,3.48],[555.8679,3.1445,752.0395,-.8335,-.5525,2.71],[554.5053,3.4864,755.5345,-.8604,-.5096,3.97],[557.3221,4.4388,775.1011,-.9384,-.3455,2.7],[553.0641,4.1061,775.7005,-.9999,.0152,3.38],[543.5277,3.8443,778.0341,-.7838,-.621,3.05],[560.1662,4.7034,778.0403,-.9856,.1689,3.2],[546.2534,3.8478,778.5845,-.7815,-.6238,3.81],[560.0994,4.7864,779.4579,-.9971,-.0767,3.27],[561.5181,4.981,779.323,-.937,-.3494,2.77],[553.3427,4.9036,791.9052,-.7907,-.6122,2.57],[553.0864,4.9529,802.4666,-.955,-.2966,3.61],[549.0772,4.5971,803.1411,-.9383,-.3458,3.9],[548.271,4.9771,814.3753,-.9811,-.1933,2.57],[1103.9484,12.379,830.3515,.0391,.9992,2.87],[1052.216,11.4595,833.0167,-.5824,.8129,2.84],[1078.9777,12.0347,835.7682,-.5673,.8235,3.71],[1026.4295,10.8299,837.1351,-.6938,.7202,2.88],[1149.1619,8.8928,837.9389,-.0994,.9951,3.72],[562.9227,6.2761,838.754,-.7209,-.693,3.59],[1079.5948,11.5282,838.7323,-.1433,.9897,3.64],[1025.657,10.9219,839.5081,-.4601,.8879,3.96],[1075.204,11.4891,839.5003,-.5293,.8484,3.08],[1077.2902,11.4924,839.3119,-.6666,.7455,3.24],[564.37,6.2472,840.0074,-.9026,-.4304,3.31],[1011.7932,10.7371,840.0083,-.581,.8139,3.07],[1088.5576,11.4448,841.5932,-.6955,.7185,3.22],[1089.4251,11.4003,842.2259,.1555,.9878,3.33],[1151.3721,10.8079,842.0385,-.694,.72,2.57],[969.9216,10.3445,842.8366,-.5659,.8245,2.76],[971.2028,10.3784,842.9296,-.6674,.7447,3.19],[967.8321,10.2803,843.4492,-.6237,.7817,4.1],[1074.6058,11.2703,844.9015,-.813,.5823,3.5],[569.1367,5.5525,845.4995,-.867,-.4982,3.11],[1145.7579,11.1675,845.7882,.0383,.9993,2.55],[943.2444,9.2866,847.1625,-.5416,.8406,3.55],[583.1825,5.7556,847.7398,-.0494,.9988,3.21],[1161.3334,11.5175,847.7699,-.6841,.7294,2.73],[1178.5515,11.8282,849.9435,-.8841,.4672,2.74],[582.5753,4.6002,851.3719,-.1704,.9854,3],[564.3142,8.2838,851.8649,-.6822,-.7312,3.57],[885.3876,6.9335,868.7179,.7392,.6735,3.68],[630.6017,5.1744,870.0039,-.4203,.9074,3.87],[879.3077,4.61,876.4249,.6241,.7814,3.43],[876.9691,4.5041,878.3211,.0164,.9999,3.35],[685.1964,7.4189,886.0288,-.1551,.9879,3.46],[653.862,8.058,886.6675,-.6625,.7491,3.14],[686.5179,7.3092,887.5447,-.6999,.7142,2.89],[840.6417,3.346,889.558,.2514,.9679,2.58],[667.6824,8.634,891.7875,-.1073,.9942,2.89],[685.7496,7.9266,893.1627,-.7614,.6483,3.41],[834.4497,3.3436,893.7873,.1629,.9866,2.58],[695.4553,6.7207,894.5095,-.6724,.7402,2.5],[811.3898,5.0795,895.9034,-.1429,.9897,3.09],[832.3879,3.3158,896.0106,.5737,.8191,2.84],[723.668,4.9011,896.5334,-.7101,.7041,2.86],[821.2947,3.9867,897.3458,-.0903,.9959,3.38],[695.4837,6.7796,901.4507,-.1027,.9947,3.66],[720.0394,5.0483,901.5718,-.7055,.7087,3.09],[826.1057,3.3062,901.635,.2456,.9694,3.08],[731.9059,4.3318,902.8396,-.6088,.7933,3.97],[802.2573,4.3405,904.8718,.3821,.9241,3.08],[747.9413,3.835,907.0397,-.7112,.703,3.07],[827.6247,3.0667,908.3805,-.0703,.9975,2.93],[780.631,3.632,911.9202,-.3037,.9528,2.88],[782.7615,3.6946,912.522,.1434,.9897,2.74],[771.0032,3.3504,915.3363,-.372,.9282,4.03],[766.2346,3.1452,916.9008,-.8194,.5732,2.87],[931.525,6.9637,1004.2132,.2912,-.9567,3.05],[934.2771,6.8455,1026.5346,-.0471,.9989,2.54],[927.9999,7.8374,1029.0825,-.06,.9982,2.95],[935.8485,6.8393,1032.0333,-.0066,1,3.31],[929.5139,7.6298,1036.1915,.3368,.9416,3.91],[934.1677,6.8103,1038.2395,.1052,.9945,2.57],[914.0458,11.0139,1042.3356,-.031,.9995,3.16],[910.57,10.4524,1045.1935,.3741,.9274,2.62],[916.0812,10.5337,1047.2487,.0396,.9992,3.09],[916.7496,9.72,1049.4384,.2508,.968,2.79],[912.8545,9.7332,1052.0966,.1687,.9857,2.8],[900.0157,8.5285,1055.7512,.3749,.9271,3],[878.3665,6.918,1061.2431,.4609,.8874,3.29],[1206.6695,12.3628,1064.918,-.7571,-.6533,4.08],[1208.6141,15.6463,1069.757,-.6175,-.7866,4.03],[1202.3453,15.1096,1076.0505,-.5247,-.8513,3.92],[1192.4992,15.5072,1087.7278,-.6452,-.764,2.46],[1187.7737,14.1036,1088.5627,-.4724,-.8814,3.21],[1170.9442,14.0359,1106.0708,-.8197,-.5727,3.21],[1163.9517,15.94,1118.5643,-.2913,-.9566,3.05],[1162.677,16.752,1125.4669,-.3012,-.9536,3.78],[852.666,5.2209,1149.3036,.9672,-.2538,3.17],[856.1632,5.3456,1158.9271,.7889,-.6146,3],[1155.0523,13.2421,1165.4126,-.8655,-.5009,2.45],[865.1789,6.8666,1170.8106,.7242,-.6896,2.42],[1134.0527,15.4592,1184.3103,-.4472,-.8944,2.86],[1136.0772,16.6316,1184.237,-.5012,-.8653,2.86],[877.6563,6.3765,1185.5694,.8601,-.5101,3.42],[1118.0604,8.206,1191.8952,-.9879,-.1552,4.12],[1129.7737,14.57,1194.5683,-.8186,-.5743,3.38],[892.2936,5.2037,1196.156,.9012,-.4334,2.45],[1128.3251,13.8913,1197.5139,-.8684,-.4958,2.8],[1113.6973,6.0328,1199.5354,-.9796,-.2011,3.91],[1113.6116,6.1119,1200.2378,-.8243,-.5662,3.8],[899.3384,6.1344,1203.1408,.7104,-.7038,3.03],[900.7065,6.3113,1204.5738,.5486,-.8361,2.96],[901.4331,6.7138,1205.8483,.8995,-.4369,3.89],[1122.9431,11.7121,1205.7175,-.574,-.8188,3.53],[1124.8453,12.9657,1205.7209,-.5912,-.8065,3.93],[1114.3869,10.6475,1217.5469,-.8613,-.5081,3.7],[1113.7705,10.5727,1218.2755,-.906,-.4232,2.88],[1110.8094,9.2527,1219.071,-.9548,-.2973,2.58],[1113.0817,10.4739,1219.028,-.8639,-.5036,2.49],[1117.3323,12.4345,1220.4018,-.4458,-.8951,3.86],[1120.6103,16.1118,1225.9841,-.6153,-.7883,3.3],[1094.7973,6.1303,1233.1698,-.7336,-.6795,3.59],[1094.9009,7.4876,1235.8946,-.3606,-.9327,3.37],[955.9166,6.1178,1236.4992,.7959,-.6054,4.06],[980.9537,4.7779,1245.4986,.6274,-.7787,2.47],[427.9877,5.3374,1304.2439,-.0411,.9992,3.37],[414.5215,4.6606,1305.7759,.1091,.994,3.37],[425.7767,5.1838,1305.8046,.31,.9507,2.55],[452.288,7.327,1305.7521,.9717,-.2362,4.09],[441.9611,5.918,1306.9376,.9008,-.4341,3.82],[415.273,4.5307,1309.0734,-.0757,.9971,3.04],[459.9776,5.2548,1309.3462,.9983,-.0587,3.86],[390.8328,3.8445,1309.7439,.1596,.9872,4.13],[439.704,5.9052,1309.7578,-.0702,.9975,3.75],[415.215,4.5085,1310.4219,-.0687,.9976,3.32],[453.7195,4.7648,1316.839,.9906,.1371,3.83],[388.7885,2.9042,1318.1754,.445,.8955,2.57],[376.2723,2.0562,1319.7413,.1166,.9932,3.37],[444.0434,5.8329,1321.8727,.3351,.9422,2.93],[404.1002,3.831,1322.6012,-.1164,.9932,3.72],[376.1858,1.9658,1323.8959,-.1785,.9839,2.74],[438.3215,6.2054,1326.6047,.6225,.7826,2.76],[415.9949,6.6431,1328.0224,.107,.9943,3.51],[389.4542,2.9335,1328.5744,.4354,.9002,3.71],[445.9992,3.5424,1328.8224,.6913,.7226,2.75],[418.1376,6.6938,1329.5528,.0773,.997,3.8],[446.1583,2.4789,1332.0904,.5008,.8655,3.84],[440.4041,3.973,1332.8779,.4434,.8963,2.52],[390.3609,4.063,1333.5944,.3355,.9421,3],[376.9496,3.1312,1335.0364,.3628,.9319,3.03],[391.5828,4.8062,1336.343,.3686,.9296,2.5],[430.7828,2.4361,1338.59,-.0887,.9961,3.78],[427.3014,2.217,1343.5157,.4833,.8755,3.15],[390.1676,5.0366,1344.8793,.8165,.5773,3.86],[404.2343,4.1661,1345.402,-.3935,.9193,2.6],[402.129,3.6396,1346.8362,.8145,.5802,3.89],[386.6659,3.2537,1348.3089,.2129,.9771,2.93],[389.4156,3.334,1348.1527,-.3688,.9295,3.06]];var xr=N,Ma=i=>new xr(...i),Nf=new Map;function F_(i){return Nf.has(i)||Nf.set(i,new Pe(i)),Nf.get(i)}function Ji(i=0,e=0,t=0,n=0){let a=Jn(i),r=a.p.clone().addScaledVector(a.right,e);r.y=n;let s=a.right.clone().applyAxisAngle(new xr(0,1,0),-t);return{base:r,front:new xr(s.z,0,-s.x),right:s}}var xt=class{constructor(e=Ji(),t="Circuit"){this.name=t,this.basis=e,this.pt=[],this.faces=[],this.active=!0}at(e,t,n){let{base:a,front:r,right:s}=this.basis;return[a.x+e*r.x+n*s.x,a.y+t,a.z+e*r.z+n*s.z]}plane(e,t,n,a,r=16777215,s=0,o=0,c=!1){let l=this.pt.length/10,d=F_(r);for(let[f,h,p]of[[e,0,0],[t,1,0],[n,1,1],[a,0,1]])this.pt.push(...this.at(...f),d.r,d.g,d.b,c?1-h:h,p,s,o);this.faces.push(l,l+1,l+2,l,l+2,l+3)}face(e,t,n,a,r,s=0,o=0,c=!1){this.plane(e,t,n,a,r,s,o,c)}side(e,t,n,a,r,s,o=0,c=0,l=!1){this.plane([e,n,r],[t,n,r],[t,a,r],[e,a,r],s,o,c,l)}across(e,t,n,a,r,s,o=0,c=0,l=!1){this.plane([e,a,t],[e,a,n],[e,r,n],[e,r,t],s,o,c,l)}slab(e,t,n,a,r,s,o,c=0,l=0,d=!1){this.plane([e,r,n],[t,r,n],[t,s,a],[e,s,a],o,c,l,d)}box(e,t,n,a,r,s,o,c=0,l=0){let d=e-a*.5,f=e+a*.5,h=t-r*.5,p=t+r*.5,b=n-s*.5,g=n+s*.5;this.across(d,b,g,h,p,o,c,l),this.across(f,g,b,h,p,o,c,l),this.side(d,f,h,p,g,o,c,l),this.side(f,d,h,p,b,o,c,l),this.slab(d,f,g,b,p,p,o,c,l),this.slab(d,f,b,g,h,h,o,c,l)}beam(e,t,n,a,r,s=2,o=!1){let c=Ma(t).sub(Ma(e));if(c.lengthSq()<1e-9)return;c.normalize();let l=new xr(0,1,0);Math.abs(c.y)>.985&&l.set(1,0,0);let d=new xr().crossVectors(l,c).normalize(),f=new xr().crossVectors(c,d),h=g=>[[1,-1],[1,1],[-1,1],[-1,-1]].map(([u,m])=>Ma(g).addScaledVector(d,u*n*.5).addScaledVector(f,m*a*.5).toArray()),p=h(e),b=h(t);for(let g=0;g<4;g++){let u=g+1&3;this.plane(p[g],p[u],b[u],b[g],r,s)}o&&(this.plane(...p.slice().reverse(),r,s),this.plane(...b,r,s))}truss(e,t,n,a,r,s,o=2){let c=new xr(0,n,0),l=Math.max(1,Math.round(Ma(t).distanceTo(Ma(e))/a));this.beam(e,t,r,r,s,o),this.beam(Ma(e).add(c).toArray(),Ma(t).add(c).toArray(),r,r,s,o);let d=e;for(let f=1;f<=l;f++){let h=Ma(e).lerp(Ma(t),f/l).addScaledVector(c,f%2).toArray();this.beam(d,h,r*.58,r*.58,s,o),d=h}}finish(e,t,n=!0,a=!0){if(!this.faces.length)return;let r=new St,s=new Hn(Float32Array.from(this.pt),10);for(let[o,c,l]of[["position",3,0],["color",3,3],["uv",2,6],["style",2,8]])r.setAttribute(o,new Qt(s,c,l));return r.setIndex(this.faces),r.computeVertexNormals(),this.pt=[],this.faces=[],Fn(e,r,t,n,a,this.name)}};function xb(i){let e=[];function t(a,r,s=580,o=!0){let c=a.finish(i,r,o);return c&&e.push({mesh:c,limit:s,cast:o}),c}return{pieces:e,save:t,update:(a,r,s)=>{for(let{mesh:o,limit:c,cast:l}of e){let d=o.geometry.boundingSphere,f=a.position.distanceTo(d.center)-d.radius;o.visible=f<c*(s?1:.614),o.castShadow=l&&f<116}}}}function id(i,e,t){let n=document.createElement("canvas");n.width=i,n.height=e,t(n.getContext("2d"),i,e);let a=new Ni(n);return a.colorSpace=kt,a.anisotropy=8,a}var Uf=["#26413a","#087536","#111d31","#ffd124","#ffd320","#172342","#0072bd","#df1821","#5241db","#12151e","#fe5412","#12352c","#00173c","#f4f3e6","#131719","#123b27","#075d32","#096c43","#074535","#147468"];function Ts(i,e,t,n,a){i.beginPath();for(let r=0;r<2*a;r++){let s=r*Math.PI/a-Math.PI*.5,o=(r%2?.411:1)*n;i[r?"lineTo":"moveTo"](e+Math.cos(s)*o,t+Math.sin(s)*o)}i.closePath(),i.fill()}function Ot(i,e,t,n,a,r,s="900 166px Arial",o=0){i.save(),i.textAlign="center",i.textBaseline="alphabetic",i.font=s;let c=i.measureText(e),l=c.actualBoundingBoxLeft+c.actualBoundingBoxRight||c.width,d=c.actualBoundingBoxAscent+c.actualBoundingBoxDescent||128;i.translate(t,n),i.scale(a/l,r/d);let f=(c.actualBoundingBoxAscent-c.actualBoundingBoxDescent)*.5;i.fillText(e,0,f),o&&(i.lineWidth=o,i.strokeText(e,0,f)),i.restore()}function N_(i,e){let t=a=>i.fillStyle=a,n=a=>{let r=i.createLinearGradient(0,0,1536,0);return a.forEach((s,o)=>r.addColorStop(o/(a.length-1),s)),r};switch(t(Uf[e]),i.fillRect(0,0,1536,256),t("white"),e){case 1:i.fillStyle="#154092",i.beginPath(),i.moveTo(1010,256),i.lineTo(1140,0),i.lineTo(1536,0),i.lineTo(1536,256),i.fill(),t("white"),Ts(i,156,129,112,5),t("#f31d24"),Ts(i,156,129,100,5),t("white"),Ot(i,"Heineken",678,127,800,148,"bold 171px Georgia,serif"),Ot(i,"0.0",1292,131,282,140,"bold 175px Georgia,serif");break;case 2:Ot(i,"#DutchGP",765,127,1050,141,"bold 174px Arial");break;case 3:t("#d20825"),i.save(),i.transform(1,0,-.46,1,78,0),Ot(i,"DHL",758,128,710,151,"bold 180px Arial",12);for(let a=0;a<3;a++)i.fillRect(101,127+a*32,308,21),i.fillRect(1101,127+a*32,320,21);t("#ffd124"),i.fillRect(0,114,1536,8),i.restore();break;case 4:i.fillStyle="#db111d",i.fillRect(347,41,671,46),i.fillRect(347,43,86,165),i.fillRect(952,48,86,31),Ts(i,1017,64,26,18),i.fillStyle="#ffd320",i.fillRect(433,58,521,12),i.fillStyle="#db111d",i.strokeStyle="#db111d",Ot(i,"IRELLI",838,158,717,99,"bold 190px Arial",10);break;case 5:i.fillStyle="#fcfcfe",Ts(i,287,128,110,14),i.beginPath(),i.arc(287,128,64,0,2*Math.PI),i.fill(),i.fillStyle=Uf[e],i.beginPath(),i.arc(287,128,51,0,2*Math.PI),i.fill(),t("white"),Ot(i,"MSC",288,130,80,34,"bold 172px Georgia,serif"),Ot(i,"MSC",613,113,355,133,"167px Georgia,serif"),Ot(i,"CRUISES",1103,128,573,97,"163px Georgia,serif"),i.fillRect(438,193,365,5);break;case 6:t(n(["#48af43","#16ae90","#039fca","#0075cf"])),i.fillRect(0,0,1536,256),t("white"),Ot(i,"aramco",759,126,968,130,"bold 169px Arial");break;case 7:Ot(i,"Lenovo",771,127,860,149,"bold 172px Arial");break;case 8:i.beginPath(),i.arc(367,128,91,0,2*Math.PI),i.fill(),t(Uf[e]),Ot(i,"CM",366,129,114,51,"italic bold 165px Arial"),t("white"),Ot(i,".com",895,134,800,133,"bold 170px Arial");break;case 9:t("#ff510e"),Ot(i,"CIRCUIT",327,126,428,109,"181px Race"),t("white"),Ot(i,"ZANDVOORT",1009,127,840,121,"180px Race");break;case 10:Ot(i,"DUTCH GRAND PRIX",764,129,1253,121,"180px Race");break;case 11:Ot(i,"ZANDVOORT",763,129,950,115,"181px Race");break;case 12:Ot(i,"A   P   E   X      R   U   N",763,129,1024,92,"181px Race");break;case 13:t("#ed4212"),Ot(i,"CIRCUIT",327,123,423,98,"180px Race"),t("#161824"),Ot(i,"ZANDVOORT",996,127,819,117,"181px Race");break;case 14:t("#f04b1d"),Ot(i,"PIT",502,127,217,125,"181px Race"),t("white"),Ot(i,"LANE",943,127,547,125,"181px Race");break;case 16:t("#d0f4d7"),Ot(i,"WHEN YOU DRIVE NEVER DRINK",768,129,1450,117,"184px Race");break;case 17:i.fillStyle=n(["#087038","#09773d","#0b733e","#094b7a","#123e92"]),i.fillRect(0,0,1536,256),t("#f4fff5"),Ot(i,"Heineken",461,128,820,174,"bold 184px Georgia,serif"),t("#fff"),Ts(i,1001,129,116,5),t("#f62639"),Ts(i,1001,129,101,5),t("#dddfff"),i.fillRect(1110,117,92,35),Ot(i,"0.0",1357,129,265,157,"bold 171px Georgia,serif");break;case 18:t("#f7d55b");for(let a of[317,1219]){Ot(i,"ROLEX",a,166,497,84,"bold 192px Georgia,serif");for(let r=-2;r<=2;r++){let s=a+37*r,o=38+7*Math.abs(r);i.beginPath(),i.moveTo(a+24*r-12,106),i.lineTo(s,o),i.lineTo(a+24*r+12,106),i.fill(),i.beginPath(),i.arc(s,o,8,0,Math.PI*2),i.fill()}i.fillRect(a-58,107,116,8)}i.save(),i.translate(768,127),i.scale(1.657,1);for(let[a,r]of[[117,"#9d7325"],[113,"#ecd27b"],[105,"#f1efe1"]])t(r),i.beginPath(),i.arc(0,0,a,0,Math.PI*2),i.fill();t("#33362e");for(let a=0;a<60;a++)i.fillRect(a%5?-1:-3,-100,a%5?2:6,a%5?6:19),i.rotate(Math.PI/30);i.rotate(-.963),i.fillRect(-4,-61,8,76),i.rotate(2.008),i.fillRect(-3,-87,6,97),i.restore();break;case 19:Ot(i,"PIT    EXIT",765,127,948,149,"188px Race"),i.beginPath(),i.moveTo(1336,56),i.lineTo(1474,128),i.lineTo(1336,200),i.fill();break;case 15:Ot(i,"#DutchGP",760,128,1037,153,"bold 175px Arial");break}}var Of;async function Es(){return Of||(Of=(async()=>{await Promise.all([document.fonts.load("32px Race"),document.fonts.load("20px B")]);let i=id(1536,4e3,e=>{e.scale(1,200/256);for(let t=0;t<20;t++)e.save(),e.translate(0,t*256),N_(e,t),e.restore()});return i.name="Circuit graphics",i.wrapS=bn,i})()),Of}var Rs=`
 uniform sampler2D fascia;
 vec3 lettering(float index,vec2 guide){
   // Gradients follow the continuous panel coordinate across the repeat, even at a logo boundary.
   vec2 uv=vec2(guide.x,1.-(index+1.-clamp(guide.y,.019,.981))/20.);
   return texture2D(fascia,uv).rgb;
 }
`;var vb=globalThis.__buffers.get("env/city.bin");var H=2,Mt=3,Et=4,Tn=5,_b=6,Nn=7,Cs=8,Mb=9,tt=10,vr=11,zo=12;var zt=14,wb=15,Sb=16,Ab=17,Tb=18;function Va(i){let e=[0,0,1,1,1,2,2,2,3,3,3,4,4,4,5,6,6,6,7,7,7,8,8,8,9,9,9,10,10,10,11,11,11,11],t=["FIA","McLAREN","FERRARI","RED BULL","MERCEDES","FOM","ASTON MARTIN","ALPINE","HAAS","RACING BULLS","WILLIAMS","SAUBER"],n=[3951740,16155146,14360368,1651039,1428921,9343893,1341795,2715340,12729145,3426523,496591,5945910];return[t[e[i]],n[e[i]]]}function U_(){return id(2048,2048,i=>{for(let e=0;e<64;e++){if(i.save(),i.translate(e%4*512,Math.floor(e/4)*128),e<34){let[t,n]=Va(e);i.fillStyle="#10131b",i.fillRect(0,0,512,128),i.fillStyle="#"+n.toString(16).padStart(6,"0"),i.fillRect(4,8,505,9),i.fillRect(10,18,82,99),i.fillStyle="white",i.font="62px Race",i.textAlign="center",i.fillText(e===0?"00":e===1?"0":String(e-1).padStart(2,"0"),52,91,75),i.font="55px Race",i.fillText(t,298,87,370)}else if(e<=39)i.fillStyle="#151e31",i.fillRect(0,0,512,128),i.fillStyle="#f1efea",i.font="104px Race",i.textAlign="center",i.fillText(["PIT ENTRY","PIT EXIT","ZANDVOORT","RACE CONTROL","MEDIA CENTRE","DUTCH GP"][e-34],256,101,479);else if(e===46){i.fillStyle="#e8e8e3",i.fillRect(0,0,512,128),i.fillStyle="#907746",i.save(),i.transform(1,0,-.93,1,102,24);for(let t=0;t<3;t++)i.fillRect(42*t,0,t===2?71:35,81);i.restore(),i.fillStyle="#2d3236",i.font="bold 60px Arial",i.fillText("Paddock",278,58,222),i.fillText("Club",278,116,162)}else e<58?(i.fillStyle="#faf9f2",i.fillRect(0,0,512,128),i.fillStyle="#0d1019",i.font="bold 128px Arial",i.textAlign="center",i.fillText(["150","100","50","DRS","200","P","SC","16","17","18","20","21","22","23","24","25","26","27"][e-40],258,110,470)):e===58?(i.fillStyle="#111e49",i.fillRect(0,0,512,128),i.fillStyle="#e9e9de",i.textAlign="center",i.beginPath(),i.arc(83,56,46,0,2*Math.PI),i.fill(),i.fillStyle="#111e49",i.beginPath(),i.arc(83,56,20,0,2*Math.PI),i.fill(),i.fillStyle="#e9e9de",i.font="bold 71px Arial",i.fillText("levi nine",309,80,328),i.font="bold 23px Arial",i.fillText("technology services",310,110)):(i.fillStyle="#0f1c35",i.fillRect(0,0,512,128),i.fillStyle="#efefec",i.textAlign="center",i.font="82px Race",i.fillText(["CIRCUIT","TARZAN","SCHEIVLAK","#DutchGP","FINAL LAP"][e-59],256,93,465));i.restore()}})}var yb=`varying vec2 boardUV; varying vec2 typeID; varying vec3 landmark; uniform vec4 session;
`,O_=`
 vec2 uvP=boardUV;
 float id=typeID.x;
 float k=typeID.y;
 float night=similarHour;
 vec3 albedo=diffuseColor.rgb;
 float shine=.742;
 float metal=.037;
 vec3 lit=vec3(0.);
 vec2 ft=fwidth(uvP);
 float bar=smoothstep(.016,.092,uvP.y);
 float dotNoise=fract(52.982*fract(dot(floor(landmark.xz*39.+landmark.y*.087),vec2(.06711056,.00583715))));
 float dirt=mix(1.,.93+.1*dotNoise,1.-smoothstep(16.,92.,length(vViewPosition)));
 albedo*=dirt;
 if(id<.5){
   albedo*=1.-.083*(1.-bar);
 }else if(id<1.5){
   shine=.872;
   albedo*=.78+.19*bar;
 }else if(id<2.5){
   metal=.57;shine=.415;
 }else if(id<3.5){
   // Mirrored blue glazing with narrow coated edges and interior strips.
   metal=.39;shine=.132;
   float bay=fract(sin(k*2.091+3.22)*1634.14);
   float edge=smoothstep(.02,.04,min(min(uvP.x,1.-uvP.x),min(uvP.y,1.-uvP.y)));
   float graz=1.-abs(dot(normalize(vViewPosition),normalize(vNormal)));
   float gleam=smoothstep(.07,.96,uvP.y);
   albedo=mix(albedo,vec3(.071,.085,.099),.42)*(.45+.411*gleam+.38*graz)*(.81+.29*bay);
   float downlight=smoothstep(.64,.678,uvP.y)*(1.-smoothstep(.685,.727,uvP.y));
   lit=albedo*(.139+.49*graz)*edge*(1.-.95*night);
   lit+=vec3(1.,.694,.347)*(.222+.741*downlight)*edge*night*step(.206,bay);
 }else if(id<4.5){
   lit=albedo*mix(.272,k,night);
 }else if(id<5.5){
   albedo=lettering(k,uvP);
   shine=.633;
 }else if(id<6.5){
   // Interior behind a raised shutter, lit ceiling and two receding service bays.
   float edge=max(abs(uvP.x-.5),abs(uvP.y-.5));
   float roll=smoothstep(.69,.7,uvP.y)*(.73+.17*sin(uvP.y*202.));
   float window=step(.02,uvP.x)*step(uvP.x,.98);
   float floorBand=1.-smoothstep(.01,.14,uvP.y);
   float rail=step(.19,uvP.y)*step(uvP.y,.45);
   vec3 base=mix(vec3(.014,.016,.021),albedo*.58,rail*.84);
   base+=vec3(.13,.141,.14)*floorBand;
   base+=vec3(.056)*step(uvP.y,.69)*step(.427,edge);
   vec2 lightStrip=vec2(abs(uvP.x-.5)-.22,uvP.y-.604);
   float led=(1.-smoothstep(.006,.029,abs(lightStrip.y)))*step(abs(lightStrip.x),.155);
   lit+=vec3(.86,.903,.97)*window*(.75+night)*(led+base*.562);
   albedo=mix(base,vec3(.252,.287,.322),roll);
 }else if(id<7.5){
   vec2 row=vec2(mod(k,4.),15.-floor(k*.25));
   albedo=texture2D(markings,(row+clamp(uvP,vec2(.011,.023),vec2(.989,.977)))/vec2(4.,16.)).rgb;
   lit=albedo*night*.47;
 }else if(id<8.5){
   float circle=length(uvP-.5);
   if(circle>.498)discard;
   float on=k>=0.?step(k+.5,session.z):k< -1.5?session.w:1.;
   float pix=.81+.19*step(.2,fract(uvP.y*15.));
   lit=albedo*(2.1+2.4*on)*on*pix*(1.-smoothstep(.389,.489,circle));
   albedo*=.021+.23*on;
 }else if(id<9.5){
   albedo*=.71+.29*bar;
 }else if(id<10.5){
   albedo*=.6+.4*smoothstep(.08,.35,uvP.y);
   metal=.21;shine=.45;
 }else if(id<11.5){
   float fold=sin((uvP.x*11.+uvP.y)*1.3+session.x*4.+k*.84);
   if(k<-.5){albedo=uvP.y>.66666?vec3(.61,.018,.024):uvP.y<.33333?vec3(.013,.073,.396):vec3(.84);}
   else if(k>.5)albedo=lettering(k,uvP);
   albedo*=.871+.153*fold;
   lit=albedo*.087;
 }else if(id<12.5){
   vec2 pixel=floor(uvP*vec2(210.,110.));
   float a=mod(pixel.y,6.);
   float b=fract(sin(dot(vec2(floor(pixel.x*.25),floor(pixel.y/6.)),vec2(21.486,13.513)))*132.2515);
   lit=vec3(.054,.14,.258)*.28;
   lit+=mix(vec3(.74,.914,.92),albedo,step(.74,b))*step(.41,b)*step(1.1,a)*step(a,4.6)*.864;
   albedo*=.014;
 }else if(id<13.5){
   float bat=step(.35,uvP.x)*step(uvP.x,.61);
   albedo*=.62+.38*bat;
   shine=.51;
 }else if(id<14.5){
   float gill=fract(uvP.y*k);
   albedo*=.85+.14*cos(gill*6.283);
   shine=.42;metal=.282;
 }else if(id<15.5){
   int postNumber=clamp(int(k+.5),0,17);
   float flag=signalState[postNumber];
   albedo=vec3(.015,.018,.022);
   float c=length(fract(uvP*vec2(38.,32.))-.5);
   float aa=smoothstep(.006,.044,max(ft.x,ft.y));
   float dotP=mix(1.-smoothstep(.21,.457,c),.691,aa);
   float pattern=mod(floor(uvP.x*6.)+floor(uvP.y*5.),2.);
   vec3 lum=vec3(0.);
   if(flag>.6)lum=vec3(.007,1.,.052);
   if(flag>1.5)lum=vec3(1.,.727,.001)*step(.36,fract(session.x*3.5));
   if(flag>2.5)lum=vec3(pattern);
   lit=lum*dotP*mix(4.989,2.95,night);
   float b=step(.017,uvP.x)*step(uvP.x,.983)*step(.027,uvP.y)*step(uvP.y,.973);
   lit*=b;
   albedo*=.6+.418*dotP;
   metal=.23;shine=.59;
 }else if(id<16.5){
   vec3 tv=texture2D(telecast,uvP).rgb;
   // Screens relay the previous main-camera frame. Never sample their own render target.
   float slot=step(.5,session.w)*liveSignal;
   float stripe=mix(.742+.258*step(.16,fract(uvP.y*189.)),.813,smoothstep(.001,.018,ft.y));
   vec3 fallback=lettering(mod(k,2.)<.5?9.:10.,uvP);
   vec3 vision=mix(fallback,min(tv,vec3(1.035)),slot);
   lit=vision*stripe*1.86;
   albedo=vec3(.012,.015,.019);
   metal=.112;shine=.257;
 }else if(id>17.5){
   vec2 axle=uvP-.5;
   float radius=length(axle);
   if(radius>.5)discard;
   float slip=atan(axle.y,axle.x);
   float screw=step(abs(radius-.112),.021)*smoothstep(.12,.76,cos(9.*slip));
   float disk=smoothstep(.19,.22,radius)*(1.-smoothstep(.238,.264,radius));
   float holes=disk*smoothstep(.03,.44,cos(10.*slip));
   float rim=smoothstep(.277,.288,radius)*(1.-smoothstep(.289,.31,radius));
   vec3 chrome=vec3(.367,.375,.387)*(1.-.937*holes-.354*disk-.696*screw+rim);
   albedo=mix(chrome,albedo*(.79+.227*cos(56.*radius)),smoothstep(.273,.309,radius));
   metal=.717*(1.-smoothstep(.276,.35,radius));
   shine=.76-.358*metal;
 }else{
   float hot=1.-smoothstep(.27,.485,length(fract(uvP*vec2(6.,6.))-.5));
   float fill=mix(hot,.584,smoothstep(.032,.156,ft.y));
   lit=albedo*(.39+fill)*k*smoothstep(.26,.96,night);
   albedo*=.22;
 }
 diffuseColor.rgb=albedo;
`;async function Eb(i,e,t){let n=await Es(),a=U_(),r=new xn({vertexColors:!0,side:yt});return r.name="Circuit architecture and event infrastructure",r.customProgramCacheKey=()=>"structures",r.onBeforeCompile=s=>{Object.assign(s.uniforms,{fascia:{value:n},markings:{value:a},session:i,signalState:{value:e},telecast:t.source,liveSignal:t.live}),s.vertexShader=yb+`attribute vec2 style;
`+s.vertexShader.replace("#include <begin_vertex>",`#include <begin_vertex>
     landmark=position;
     boardUV=uv;
     typeID=style;
     if(abs(style.x-11.)<.5){
       float f=sin(position.x*.315+position.z*.459+session.x*4.3);
       transformed.x+=.266*uv.x*f;
       transformed.z+=.31*uv.x*sin(f+session.x*3.1);
       transformed.y+=.104*uv.x*cos(f+session.x*4.51);
     }`),s.fragmentShader=yb+Rs+`uniform sampler2D markings,telecast;uniform float liveSignal;uniform float signalState[18];
#define similarHour session.y
`+s.fragmentShader.replace("#include <color_fragment>",`#include <color_fragment>
`+O_).replace("#include <roughnessmap_fragment>","float roughnessFactor=shine;").replace("#include <metalnessmap_fragment>","float metalnessFactor=metal;").replace("#include <emissivemap_fragment>","totalEmissiveRadiance+=lit;")},r}async function Rb(i){let e=new xn({color:16777215,roughness:.81,vertexColors:!0,side:yt}),t=[];return await Wl(vb,12,(n,a,r,s)=>{let o=new Float32Array(a*3),c=new Pe;for(let l=0;l<a;l++){let d=r[l*12+9],f=r[l*12+10],h=f%5===2,p=d===0?h?7359552:7499369:d===1?h?13875098:12433326:d===3?12501436:d===4?4805217:9607587;c.setHex(p).multiplyScalar(.754+.011*f).toArray(o,l*3)}n.setAttribute("color",new ut(o,3)),t.push(Fn(i,n,e,!0,!0,"3DBAG "+s))}),(n,a,r)=>{for(let s of t){let o=s.geometry.boundingSphere,c=o.center.distanceTo(n.position)-o.radius;s.visible=c<(r?772:435),s.castShadow=c<96}}}function Cb(i,e,t){let n=new Uint16Array(nd.buffer,nd.byteOffset,nd.byteLength/2),a=-1,r=[];for(let c=0;c<n.length;c+=6){let l=n[c+4]>>8;l!==a&&(r.length&&t.put(r,"General admission \xB7 "+a),a=l,r=[]);let d=n[c+3]*Math.PI*2/65535;r.push(n[c]*.025,n[c+1]*.001,n[c+2]*.025,(n[c+5]&255)/192,Math.cos(d),Math.sin(d),n[c+4]&255,(n[c+5]>>8)/182)}r.length&&t.put(r,"General admission \xB7 "+a);let s=new Map,o=N;for(let[c,[l,d,f,h,p,b]]of gb.entries()){let g=Math.floor(l/116)+16*Math.floor(f/116);s.has(g)||s.set(g,new xt(void 0,"Supporters' flags"));let u=s.get(g);u.basis={base:new o(l,d,f),front:new o(.76+h*.42,0,.234+p*.31).normalize(),right:new o},u.basis.right.crossVectors(u.basis.front,new o(0,1,0)),u.box(0,b*.46,0,.022,b*1.126,.022,11975099,H);let m=.859+.42*Math.abs(Math.sin(c*.991)),v=c%3===0?[1263241,16777215,12458295]:[16149005,16746777,16472081,1383222,16076317][c%5];Array.isArray(v)?u.side(0,m,b-m*.667,b,0,16777215,vr,-1):u.side(0,m,b-m*.677,b,0,v,vr,0)}for(let c of s.values())i.save(c,e,343,!1)}var Bf=N,sn=9080466,yr=2106413,zf=1119002,ja=15461350,B_=15622171,z_=11804451;function H_(i,e=i.r){let t=new Bf(e[0],0,e[1]).normalize();return{base:new Bf(...i.xyz),front:new Bf(t.z,0,-t.x),right:t}}function G_(i,e,t){let n=t.sign,a=-n*.95,r=t.id===1?5.64:4.72;i.box(.26,r*.5,0,.169,r+.876,.162,sn,H),i.box(.26,r+.33,a/2,.11,.145,1.21,sn,H),i.beam([.26,r-.55,0],[.26,r+.36,a],.052,.073,sn),i.box(.113,r,a,.242,1.11,1.336,yr,tt),i.across(-.023,a-.582,a+.582,r-.482,r+.482,ja,wb,t.id-1),e.box(-.08,r+.52,a,.295,.049,1.418,yr);for(let s of[-1,1])e.box(-.069,r,a+s*.644,.184,1.087,.044,yr),e.box(.271,r-.741,0,.298,.241,.22,8027515,H);e.box(.011,1.21,0,.427,.551,.394,6777205)}function V_(i,e,t){let n=t.id==="DRS",a=n?2.246:2.516,r=-.772*t.sign,s=n?1.53:1.257,o=a+.187;i.box(.071,a*.5,0,.072,a+.562,.072,sn,H),i.box(.05,o+.018,r,.138,.85,s,2435121),i.across(-.027,r-s*.48,r+s*.48,o-.391,o+.391,ja,Nn,{150:40,100:41,50:42,DRS:43,200:44}[t.id]),e.beam([.092,a-1.13,0],[.094,a-.215,r*1.48],.058,.063,sn),e.box(.144,a-.217,r,.037,.05,s*.94,sn,H)}function j_(i,e,t,n){let a=t.sign,r=t.id==="0"?1.63:.373;i.box(0,r-.49,0,3.036,1.03,1.92,3158844,zt,15),i.box(0,r+.018,0,3.217,.098,2.041,10067871,H),i.box(0,r+1.24,.858*a,3.079,2.432,.105,14211542,tt),i.box(0,r+.463,-.92*a,3.071,.89,.083,2700356),i.box(0,r+2.443,0,3.474,.136,2.492,ja,H),i.box(0,r+2.332,-1.128*a,3.399,.133,.087,B_,H);for(let o of[-1.469,1.469]){for(let c of[-.891,.879])i.box(o,r+1.237,c,.094,2.422,.089,sn,H);e.box(o,r+.57,0,.039,.071,1.79,sn,H),e.box(o,r+1.021,0,.041,.068,1.79,sn,H),e.box(o,r+1.66,.619*a,.087,1.2,.524,7765378,H)}i.side(-1.478,1.478,r+.218,r+.864,-.975*a,ja,Tn,10,a===1),e.box(.888,r+2.274,0,.946,.062,.128,ja,Et,3.4);for(let o=0;o<5;o++){let c=.86+o*.086;e.beam([c,r+.954,-a*.817],[c+.172,r+1.728,-a*.786],.042,.071,[15217184,16768280,966218,19163,15819793][o],1)}e.box(-1.28,r+.452,-a*1.176,.248,.876,.24,z_),e.box(-1.28,r+.919,-a*1.176,.194,.087,.093,2697773,H),i.box(1.38,r+3.094,.67,.062,1.494,.062,sn,H),i.box(1.38,r+3.785,.67,.222,.157,.213,16757532,Et,2.01);let s=[];for(let o=0;o<3;o++){let c=i.at((o-1)*.791,r+.072,o===1?.136:-a*.402),l=i.basis.right.clone().multiplyScalar(-a).addScaledVector(i.basis.front,o===0?-.54:.42).normalize();s.push(...c,1+.052*Math.sin(5.32*t.t+o),l.x,l.z,48+(t.t*10+o&3),.861)}n.put(s,"Officials \xB7 post "+t.id)}function W_(i,e,t){let n=t.sign,a=t.h,r=8.76,s=r*9/16;i.box(0,.535,0,6.621,1.357,2.134,3158845,H),i.box(0,a-.159,0,r+.46,s+.722,.619,1382691,tt),i.side(-r/2,r/2,a-s/2,a+s/2,-n*.337,ja,Sb,t.id,n>0),i.side(-r/2,r/2,a-s/2-.631,a-s/2-.042,-n*.346,ja,Tn,t.id%2===1?2:9,n>0);for(let o of[-1,1]){let c=o*2.147;i.box(c,a*.37,0,.296,a*.74,.276,sn,H),e.beam([c,.601,0],[-c,a-s*.5,0],.106,.115,sn);for(let l=0;l<13;l++)e.box(c,1.306+.392*l,0,.847,.122,.171,sn,H)}e.box(0,a+.13,n*.419,r-.361,s-.116,.157,yr,zt,26),e.box(-r*.46,a+s*.5+.233,0,.142,.134,.164,16721924,Et,4.14)}function q_(i,e,t){let n=t.sign,a=t.h,r=-n*(.105*a),s=(t.id%2?1:-1)*a*.364,o=[10822183,15562768,1389926,15376410][t.id%4];i.box(0,.688,0,5.2,1.873,2.76,3159361,H),i.box(1.21,1.74,0,1.918,1.42,1.963,o,H),i.box(1.343,1.972,0,1.69,.659,2.031,1523292,Mt,1),i.box(-.39,1.948,0,2.22,1.415,2.355,o);for(let c of[-1,1])for(let l of[-1,1])e.beam([2.152*c,.797,0],[2.152*c,.241,l*2.325],.194,.236,sn),e.box(2.152*c,.078,l*2.325,.68,.315,.68,zf);for(let c=0;c<5;c++){let l=c*.2,d=l+.205,f=.543-.066*c,h=b=>[-.48+b*s,2+(a-2)*b,r*b];i.beam(h(l),h(d),f,f,c===4?sn:o,H);let p=h(d);e.box(...p,f+.091,.182,f+.105,zf,H),e.beam([p[0],p[1],p[2]+f*.45],[p[0],p[1],p[2]+f*.87],.113,.104,ja)}i.box(s,a,r,2.457,.317,1.729,yr,H),i.box(s,a+.487,r,2.313,.801,1.697,o);for(let c of[-1,1])e.box(s+1.03*c,a+.774,r,.061,.727,1.712,sn,H),e.box(s,a+1.192,r+.797*c,2.27,.049,.049,sn,H);i.box(s,a+1.796,r,.589,.417,.653,yr),i.box(s,a+1.51,r,.063,1.111,.153,yr),i.box(s,a+1.806,r-.523*n,.372,.257,.464,zf),i.box(s-1.067,a+1.325,r,.15,.162,.167,16723988,Et,5)}function X_(i,e,t){let n=t.sign,a=t.h,r=a*.51;i.box(0,.371,0,1.74,1.049,1.101,2435627),i.box(0,r-.06,0,.139,a,.142,8291721,H),i.box(0,a-.642,0,2.04,.163,.159,sn,H),e.beam([0,a-1.447,0],[.875,a-.648,0],.058,.063,sn),e.beam([0,a-1.447,0],[-.875,a-.648,0],.058,.063,sn);for(let s=0;s<3;s++){let o=(s-1)*.646;i.box(o,a-.337,0,.589,.615,.177,2632496,H),i.plane([o-.271,a-.578,-n*.137],[o+.271,a-.578,-n*.137],[o+.271,a-.049,-n*.351],[o-.271,a-.049,-n*.351],14872318,Ab,19)}}function Ib(i,e){let t=e.pt.length/10;for(let n of i.pt)e.pt.push(n);for(let n of i.faces)e.faces.push(t+n)}function kb(i,e,t){let n=new Map;for(let r of Vl.items){let s=r.type==="LED"||r.type==="board",o=r.type==="tower",c=Math.floor((r.t+103)/172)*2+(o?1:0),l=o?"Night \xB7 track lighting":"Marshal posts and event equipment";n.has(c)||n.set(c,[new xt(void 0,l),new xt(void 0,"Hardware \xB7 "+l)]);let d=n.get(c),f=H_(r,s?r.look:r.r),h=new xt(f),p=new xt(f);({LED:G_,board:V_,post:j_,crane:q_,screen:W_,tower:X_})[r.type](h,p,r,t),Ib(h,d[0]),Ib(p,d[1])}let a=[];for(let[r,[s,o]]of n){let c=(r&1)===1,l=i.save(s,e,c?396:426,!c),d=i.save(o,e,148,!1);c&&a.push(l,d)}return r=>{if(r<.37)for(let s of a)s&&(s.visible=!1)}}var Pb="./assets/env/supporters.webp?v=e098cab048e182";function _r(i=8307){let e=i;return()=>(e=Math.imul(16807,e)>>>0,(e&2147483647)/2147483648)}async function Lb(i,e){let t=await jt(Pb,!1,2,!0,!0),n=new Pt({name:"Supporters",side:yt,fog:!0,uniforms:{...ji.clone(_e.fog),film:{value:t},session:e},vertexShader:`
   uniform vec4 session;
   attribute vec4 seat;
   attribute vec4 heading;
   varying vec2 coord;
   varying vec3 tint;
   varying float lod;
   varying vec2 clothing;
   #include <fog_pars_vertex>
   void main(){
     vec2 toward=cameraPosition.xz-seat.xz;
     float d=max(length(toward),.01);
     toward/=d;
     vec2 side=vec2(toward.y,-toward.x);
     float angle=acos(clamp(dot(toward,heading.xy),-1.,1.));
     float pick=floor(angle*.95493+.5);
     float card=4.*mod(heading.z,64.)+pick;
     clothing=vec2(fract(sin(dot(seat.xz,vec2(22.913,85.799)))*9281.53),step(63.5,heading.z));
     vec2 lookUV=uv;
     if(dot(side,heading.xy)<0.)lookUV.x=1.-lookUV.x;
     coord=(vec2(mod(card,16.),15.-floor(card/16.))+lookUV*.988+.006)/vec2(16.,16.);
     float phase=seat.x*7.11+seat.z*.631+seat.y*.53;
     float upper=smoothstep(.315,.85,uv.y);
     float cheer=sin(4.92*session.x+phase)*.027;
     float live=sin(1.73*session.x+phase*.19)*.019;
     vec3 p=seat.xyz;
     p.xz+=side*((uv.x-.5)*seat.w+upper*(live+cheer));
     p.y+=uv.y*2.*seat.w+upper*cheer;
     vec4 mvPosition=modelViewMatrix*vec4(p,1.);
     gl_Position=projectionMatrix*mvPosition;
     tint=mix(vec3(1.09,1.054,1.),vec3(.29,.346,.493),session.y)*heading.w;
     tint*=.61+.41*smoothstep(.112,.487,uv.y);
     lod=smoothstep(50.,238.,d);
     #include <fog_vertex>
   }
  `,fragmentShader:`
   varying vec2 coord;
   varying vec3 tint;
   varying float lod;
   varying vec2 clothing;
   uniform sampler2D film;
   #include <fog_pars_fragment>
   void main(){
      vec4 body=texture2D(film,coord);
      if(body.a<mix(.423,.215,lod))discard;
      // Hospitality and public grandstands have different dress mixes.
      // Keep the faces, caps, arms, and shoes from the selected person.
      float h=fract(coord.y*16.);
      float torso=smoothstep(.385,.51,h)*(1.-smoothstep(.696,.755,h));
      float select=1.-step(mix(.339,.92,clothing.y),clothing.x);
      float hue=fract(clothing.x*3.791);
      float light=dot(body.rgb,vec3(.415,.433,.152));
      float hit=smoothstep(.037,.172,body.r-body.g)*smoothstep(.073,.298,body.r-body.b);
      vec3 cloth=hue<.264?vec3(.092,.104,.145):hue<.481?vec3(.092,.182,.361):
                 hue<.781?vec3(1.54,1.51,1.458):hue<.869?vec3(.139,.446,.357):
                 hue<.943?vec3(.881,.086,.082):vec3(.479,.487,.598);
      body.rgb=mix(body.rgb,cloth*light,torso*hit*select);
      body.rgb=mix(body.rgb,vec3(dot(body.rgb,vec3(.233,.601,.166))),.065+.061*lod);
      gl_FragColor=vec4(tint*body.rgb,1.);
      #include <tonemapping_fragment>
      #include <colorspace_fragment>
      #include <fog_fragment>
   }
  `}),a=[],r=new Gn(1,1);function s(d,f){if(!d.length)return;let h=new or().copy(r);if(f.startsWith("Hospitality"))for(let m=6;m<d.length;m+=8)d[m]<48&&(d[m]+=64);h.instanceCount=d.length/8;let p=new cr(new Float32Array(d),8,1);h.setAttribute("seat",new Qt(p,4,0)),h.setAttribute("heading",new Qt(p,4,4));let b=Fn(i,h,n,!1,!1,f),g=new _n,u=new N;for(let m=0;m<d.length;m+=8)g.expandByPoint(u.fromArray(d,m));g.expandByScalar(2.07),h.boundingSphere=g.getBoundingSphere(new gn),a.push(b)}let o=_r();function c(d,f){let{side:h,rows:p,height:b,width:g,rake:u,pitch:m,name:v}=f,{base:M,right:_,front:S}=d,w=Math.round(g/11.7),x=g/w,y=Math.max(9,Math.floor((x-1.22)/.515)),A=v==="Main",T=A||v==="Pit",I=new N,k=[];for(let E=0;E<p;E++)for(let L=0;L<w;L++){let F=L*x-g*.5+.61,z=b+u*E;for(let U=0;U<y;U++){if(o()<(T?.102:.063))continue;let V=F+(x-1.22)*(U+.5)/y+(o()-.5)*.093,G=h*(E+.569)*m,q=-h,te=o()*.716-.358,ie=q*_.x*Math.cos(te)+S.x*Math.sin(te),Le=q*_.z*Math.cos(te)+S.z*Math.sin(te),K=o()<(E>p-3?.68:.218),ce=K?32+Math.floor(16*o()):Math.floor(32*o());o()<.051&&(ce=K?39:29),I.copy(M).addScaledVector(S,V).addScaledVector(_,G);let he=(A?.347+.264*(1-E/p):.806)*(.56+.89*o());v==="Pit"&&V<-52&&(he*=.534+.427*(1-E/p)),k.push(I.x,z+(K?0:.03),I.z,.884+.174*o(),ie,Le,ce,he)}}s(k,"Crowd \xB7 "+v)}function l(d,f,h){for(let p of a){let b=p.geometry.boundingSphere;p.visible=b.center.distanceTo(d.position)-b.radius<(h?476:286)}}return{put:s,stand:c,update:l}}var Db=[{name:"Main",base:[365.5405,844.8689],r:[.9200565,.3917856],height:8.817,width:77.42,side:-1,rows:23,pitch:.762,rake:.352},{name:"Ben Pon",base:[322.5824,942.3733],r:[.9200565,.3917856],height:7.9551,width:121,side:-1,rows:28,pitch:.795,rake:.417},{name:"Pit",base:[417.9957,720.1713],r:[.9200565,.3917856],height:8.4587,width:178.8,side:-1,rows:31,pitch:.758,rake:.409},{name:"Tarzan",base:[470.6506,594.3741],r:[.9200565,.3917856],height:8.3912,width:76.93,side:-1,rows:25,pitch:.761,rake:.401},{name:"East 1",base:[1023.0497,1047.8947],r:[.3346066,.9423579],height:6.1128,width:46.1,side:-1,rows:18,pitch:.746,rake:.369},{name:"East 2",base:[1004.239,983.133],r:[.112515,-.99365],height:6.8033,width:60.1,side:-1,rows:17,pitch:.752,rake:.362},{name:"East 3",base:[751.1594,1003.6466],r:[-.2459971,-.9692706],height:9.0594,width:74.2,side:-1,rows:24,pitch:.736,rake:.412},{name:"East 4",base:[655.1147,1032.5856],r:[-.3637736,-.9314874],height:8.6973,width:91.34,side:-1,rows:23,pitch:.742,rake:.398},{name:"Arena in",base:[625.1582,1000.7324],r:[-.3781843,-.9257303],height:11.5623,width:76.33,side:1,rows:29,pitch:.741,rake:.416},{name:"Arena north",base:[490.2604,995.5104],r:[-.0327302,-.9994642],height:6.3868,width:60,side:1,rows:31,pitch:.74,rake:.428},{name:"Arena exit",base:[449.3402,1137.1774],r:[-.9875939,.1570299],height:5.3552,width:122.8,side:1,rows:31,pitch:.745,rake:.408},{name:"Arena out",base:[456.6038,1243.395],r:[-.9873794,.158373],height:7.946,width:70.47,side:1,rows:26,pitch:.752,rake:.398},{name:"East 5",base:[497.6236,1175.0975],r:[-.9878248,.1555703],height:7.5596,width:73.32,side:-1,rows:18,pitch:.743,rake:.361},{name:"Arena bend",base:[547.355,1006.765],r:[.4652276,-.8851911],height:9.2599,width:45.289656655797245,side:1,rows:27,pitch:.728,rake:.421},{name:"Arena west",base:[448.145,1021.27],r:[-.8276738,-.5612095],height:6.0987,width:38.541755279177394,side:1,rows:27,pitch:.728,rake:.421},{name:"Arena approach",base:[548.43,1084.47],r:[-.4222531,-.906478],height:8.5334,width:71.0000704225003,side:-1,rows:25,pitch:.756,rake:.406}];var Mr=9279139,Ho=12699592;function J_(i,e,t){let n=t.width*.5,a=[[-20.71,20.46],[-17.1,21.16],[-13.41,21.85],[-8.9,22.45],[-4.7,22.88],[-.19,23.26],[3.92,23.461]];for(let r=0;r<a.length-1;r++){let[s,o]=a[r],[c,l]=a[r+1];i.slab(-n-.65,n+.65,s,c,o+.384,l+.384,11777981,H),i.slab(-n-.6,n+.6,s,c,o,l,794708,tt);for(let d of[-n-.568,n+.568])i.plane([d,o-.247,s],[d,l-.22,c],[d,l+.37,c],[d,o+.39,s],1329034,H),i.beam([d,o+.393,s],[d,l+.393,c],.106,.246,15221289)}i.slab(-23,23,-15.9,-5.67,21.13,22.56,16777215,Nn,58),i.box(0,23.61,3.94,t.width+1.4,.383,.28,1524873,H),i.box(0,23.884,3.92,t.width+1.4,.093,.324,15746853),i.box(0,21,-20.737,t.width+1.324,1.277,.283,1259640,H);for(let r=0;r<=13;r++){let s=-n+r*t.width/13;i.box(s,12.57,-17.27,.37,16.19,.531,10263187,1),i.beam([s,8,.36],[s,16.3,-17.6],.491,.719,10066070,1),i.beam([s,13.1,-17.39],[s,20.445,-20.255],.329,.394,1919099,H),i.box(s,6.679,-.21,.326,4.515,.386,12104872,1);for(let o=0;o<a.length-1;o++){let[c,l]=a[o],[d,f]=a[o+1];e.beam([s,l-.127,c],[s,f-.127,d],.183,.289,1124952,H)}r%2===1&&e.box(s,23.014,2.831,2.997,.062,.207,15134975,Et,4.7)}i.side(-n,n,16.41,20.93,-17.897,1522284,tt),i.side(-n,n,4,8.451,-4.462,3422273,tt),i.box(0,8.647,.021,t.width,.431,.412,13026751,1)}function Y_(i,e,t,n){let{name:a,r,base:s,height:o,rows:c,pitch:l,rake:d,width:f,side:h}=n,p={base:new N(s[0],0,s[1]),front:new N(r[1],0,-r[0]),right:new N(r[0],0,r[1])},b=new xt(p,a+" \xB7 terraces"),g=new xt(p,a+" \xB7 supports"),u=o+(c-1)*d,m=h*c*l,v=-f/2,M=f/2,_=a==="Main",S=Math.round(f/11.7),w=f/S;if(_)J_(b,g,n);else{b.side(v,M,o-1.02,u+.91,m,3752784,tt),b.side(v,M,o-2.465,o-.228,m*.127,3422276,1);for(let A=0;A<2*S+1;A++){let T=v+A*w*.5;b.beam([T,o-.282,0],[T,u-.23,m],.173,.267,Mr,H);for(let I=0;I<=3;I++){let k=o+(u-o)*I/3;g.box(T,(k+o-5.56)*.5,m*I/3,.126,k-o+5.45,.128,Mr,H),I>0&&(g.beam([T,k-.276,m*I/3],[T,o-3.821,m*(I-1)/3],.086,.086,Mr,H),A<2*S&&g.beam([T,o-3.271,m*I/3],[T+w*.5,k-.165,m*I/3],.076,.076,Mr,H))}}for(let A of[v,M]){b.plane([A,o-1.18,0],[A,o-1.18,m],[A,u-.15,m],[A,o-.16,0],2371650,tt),b.beam([A,o+1.12,0],[A,u+1.12,m],.085,.085,Mr,H);for(let T=0;T<c;T+=4)g.box(A,o+T*d+.431,T*h*l,.065,1.434,.054,Mr,H)}b.side(v,M,o-1.32,o-.107,0,2108739);for(let A=0;A<S;A++){let T=v+A*w;b.side(T,T+w,o-1.243,o-.194,-h*.0559,16777215,Tn,A%2?2:10,h>0)}let x=a==="Pit"||a==="Tarzan",y=x?Math.round(f/3.763):S;for(let A=0;A<=y;A++){let T=v+A*f/y,I=x?5.237:4.922,k=x?2.248:2.005;b.box(T,u+I*.47,m,.081,I*1.081,.081,Ho,H),b.box(T,u+I+.129,m,.114,.122,.114,Mr,H);let E=x?15329764:[16735763,16017173,16741916,1321053,16184552][A%5];b.side(T,T+k,u+I-1.24,u+I,m,E,vr,x?A%11<7?13:10:A%4===0?10:0)}}for(let x=0;x<c;x++){let y=o+x*d,A=x*h*l,T=(x+1)*h*l;b.side(v,M,y-d,y,A,_?6317163:3490128,tt),b.slab(v,M,A,T,y,y,_?10329755:5527906,1),b.side(v,M,y+.04,y+.432,A+h*.351,_?12435386:a==="Ben Pon"?3173291:a==="Pit"?12566711:3159616,Mb)}for(let x=0;x<=S;x++){let y=v+w*x;g.slab(y-.461,y+.461,0,m,o+.081,u+.23,11382955,1),g.beam([y,o+1.101,0],[y,u+1.141,m],.074,.081,Ho,H);for(let A=0;A<c;A+=6)g.box(y,o+A*d+.526,A*l*h,.064,1.301,.064,Ho,H);if(x<S){g.box(y+w*.5,o+1.025,-.09*h,w,.081,.067,Ho,H);for(let A=0;A<5;A++)g.box(y+w*A*.2,o+.472,-.09*h,.061,1.23,.061,Ho,H)}}i.save(b,e,857),i.save(g,e,184),t.stand(p,n)}function Fb(i,e,t){for(let n of Db)Y_(i,e,t,n)}var tn=14934747,ad=15198180,Yn=9673888,fi=12500923,Nb=2765371;var Z_=16771790,Hf=3427164;var Ub=1325963;function Go(i,e,t){let n=[],{front:a,right:r}=i.basis;function s(l,d,f,h=0,p=-1,b=.77,g){let u=h*a.x+p*r.x,m=h*a.z+p*r.z,v=.56*(e()-.5),M=g??32+Math.floor(16*e());n.push(...i.at(l,d,f),.886+.141*e(),u*Math.cos(v)+m*Math.sin(v),m*Math.cos(v)-u*Math.sin(v),M,b*(.69+.51*e()))}function o(l,d,f,h,p=.79,b=-1,g=.71){for(let u=l+.411;u<d-.18;u+=.544+.145*e())e()>p||s(u,f,h+e()*.295,0,b,g)}function c(l,d,f,h,p=.74,b=1){for(let g=f+.413;g<h-.16;g+=.512+.199*e())e()<p&&s(l+e()*.313,d,g,b,0,.672)}return{person:s,row:o,end:c,finish:l=>t.put(n,"Hospitality \xB7 "+l)}}function wr(i,e,t,n,a,r,s,o,c,l=!1){let d=(a+r)*.5,f=r-a,h=l?2:8,p=b=>[a+f*b/h,s+o*(l?1-Math.abs(1-2*b/h):1-(1-2*b/h)**2)];for(let b=0;b<h;b++){let[g,u]=p(b),[m,v]=p(b+1);i.slab(t-.21,n+.2,m,g,v,u,ad);for(let M of[t,n])i.plane([M,s-.37,g],[M,s-.37,m],[M,v,m],[M,u,g],tn)}for(let b=0;b<=c;b++){let g=t+(n-t)*b/c;for(let u=0;u<h;u++){let[m,v]=p(u),[M,_]=p(u+1);e.beam([g,v+.014,m],[g,_+.014,M],.089,.048,fi)}e.beam([g,s-.481,a],[g,s-.481,r],.126,.127,fi)}for(let b of[a,r])i.box((t+n)/2,s-.21,b,n-t+.39,.479,.211,tn)}function ei(i,e,t,n,a,r=1,s=1.04,o=!1){let c=Math.ceil((t-e)/1.668),l=(d,f)=>o?[n,f,d]:[d,f,n];for(let d=0;d<=c;d++)i.box(...l(e+d*(t-e)/c,a+s*.5),.04,s,.046,Yn,H);for(let d of[1,.57,.3])i.beam(l(e,a+d*s),l(t,a+d*s),.047,.047,fi)}function Q_(i,e,t){let c=28.762999999999998,l=252.28+4.85,d=(178.44+252.28)*.5,f=(c+58.49)*.5,h=[4.843,9.75,15,20.482],p=14,b=(252.28-178.44)/p,g=6,u=(58.49-c)/g,m=14080731,v=1778214,M=2369062;i.box(d,4.224,(58.49+22.415)*.5,252.28-178.44+.46,1.214,58.49-22.415+1.54,3751490,tt),i.box(d,12.196,f,252.28-178.44-5.27,15.26,58.49-c-5.41,2303275,tt);function _(k,E,L){let F=L-4.843+.51;i.box(k,4.843-.51+F/2,E,.243,F,.245,m,H),e.box(k+.104,4.843-.51+F/2,E-.129,.112,F,.074,9937576,H);for(let z of h.slice(1,3)){e.box(k+.139,z+.131,E,.08,.635,.291,fi,H);for(let U of[0,.309])e.box(k+.192,z-.031+U,E,.026,.05,.055,v)}}function S(k,E,L,F,z,U,V=0){t.row(k+.243,E-.315,L,F+.304,.945,-1,U),t.row(k+.381,E-.523,L,F+.976,.813,-1,U*.871),t.end(E-.966,L,F+1.36,z-.832,.91),t.end(E-1.611,L,F+1.36,z-.671,.783),V&&(t.row(k+1.11,E-.963,L,F+1.671,.712,-1,U*.779),t.end(E-2.496,L,F+1.634,z-1.56,.67))}for(let k=0;k<3;k++){let E=h[k],L=h[k+1],F=k===1?l:252.28+.147;if(i.box((F+178.44)*.5,E-.227,(58.49+22.415)*.5,F-178.44+.249,.433,58.49-22.415+.248,11976128,H),i.box((F+178.44)*.5,E-.12,22.415-.086,F-178.44+.393,.42,.112,tn,H),i.box(F+.095,E-.143,(22.415+58.49)*.5,.142,.389,58.49-22.415+.433,tn,H),k>0){let z=k===1?10:11;for(let U=0;U<z;U++){let V=178.44+(F-178.44)*U/z;i.side(V,V+(F-178.44)/z,E-.028,E+.785,22.415-.15,tn,Tn,17,!0)}if(k===1)for(let U=0;U<5;U++){let V=22.415+36.075*U/5;i.across(F+.187,V,V+(58.49-22.415)/5,E-.077,E+.85,tn,Tn,17,!0)}i.box(d,E+.207,58.49+.055,252.28-178.44,.744,.185,tn),i.box(178.44-.065,E+.205,(22.415+58.49)/2,.164,.683,58.49-22.415,tn)}ei(e,178.44,F,22.415-.026,E,1,1.13),ei(e,22.415,58.49,F,E,1,1.113,!0),ei(e,22.415,58.49,178.44,E,-1,1.143,!0),e.box((178.44+F)/2,E+1.135,22.415-.01,F-178.44,.081,.054,12567229,H),k===2?(t.row(178.44+.45,252.28-.36,E,22.415+.248,.935,-1,.49),t.row(178.44+.66,252.28-.27,E,22.415+.994,.751,-1,.368),t.end(252.28-.781,E,22.415+1.62,c-.267,.866)):S(178.44,F,E,22.415,58.49,k===1?.66:.458,k===1);for(let z=0;z<p;z++){let U=178.44+z*b,V=U+b/2;for(let G of[c,58.49-.235]){let q=G===c?c:55.827000000000005;for(let te=0;te<3;te++){let ie=U+te*b/3;i.side(ie+.053,ie+b/3-.032,E+.052,L-.763,q,Hf,Mt,z*7+k+te*4),e.box(ie,E+(L-E)*.5,q-.048,.068,L-E,.098,Yn,H)}i.box(V,L-.77,q,b,1.38,.244,tn,tt)}e.box(V,L-.61,22.415+2.801,2.923,.065,.201,Z_,Et,1.04),k===1&&(e.box(V,L-.655,22.415+1.25,.308,.558,.416,1316375,tt),e.beam([V-.13,L-.403,22.415+1.32],[V+.172,L-.947,22.415+1.129],.07,.066,v))}for(let z=0;z<g;z++){let U=c+z*u;for(let V of[178.44,252.28]){let G=V===252.28?250.69:180.03;for(let te=0;te<4;te++){let ie=U+te*u/4;i.across(G,ie+.038,ie+u/4-.035,E+.128,L-.749,Hf,Mt,z*2+k+te*4),e.box(G+.01,(E+L)*.5,ie,.177,L-E,.059,fi,H)}let q=L-(k===2?3.071:1.372);i.box(V,(q+L)/2,U+u/2,.181,L-q,u-.088,tn),k===2&&e.box(V+.105,q+.133,U+u/2,.061,.043,u-.084,fi,H),k===1&&i.across(V+.128,U+.015,U+u-.015,E+.199,E+1.313,tn,Tn,17,!0),e.box(V-.414,L-1.2,U+.157,.301,.57,.268,1316896,tt)}}}let w=22.621;for(let k=0;k<=g;k++){let E=c+k*u;for(let L of[178.44,252.28])_(L,E,w+.247);if(_(l,E,10.089),k<g)for(let L of[178.44,252.28])i.box(L,21.183,E+u/2,.212,3.106,u-.069,tn,H),i.across(L+.119,E+.093,E+u-.098,19.806,22.477,tn,Tn,1,!0),e.box(L+.14,19.66,E+u/2,.092,.074,u,Yn,H)}i.box(d,20.376,f,252.28-178.44,.189,58.49-c,tn),wr(i,e,178.44+.084,252.28-.148,c-.177,58.49+.268,21.203,1.216,p);for(let k=0;k<=p;k++){let E=178.44+b*k;_(E,58.49,21.444),_(E,c,21.22);let L=22.415-.287+1.672*(1-k/p);if(i.beam([E,21.295,c],[E,21.65,L],.125,.137,tn,H),i.beam([E,19.29,c],[E,21.605,L],.136,.179,6517378,H),i.beam([E,19.42,c],[E,21.532,L+2.381],.079,.091,Yn,H),e.beam([E,21.31,c-.622],[E,20.46,L+3.529],.064,.086,Yn,H),k!==p){i.slab(E,E+b,c+.086,L,21.501,21.834,ad),e.box(E+b/2,21.58,L,b,.218,.219,fi,H),i.box(E+b/2,19.921,c-.041,b,2.798,.18,tn,H),i.box(E+b/2,17.613,c-.211,b,.073,.095,tn);for(let F of[22.415+.346,58.49-.237])_(E,F,14.885),e.beam([E+.164,9.277,F],[E+1.248,8.832,F],.079,.128,fi,H)}}for(let[k,E]of[[252.28,22.415+.345],[l,22.415+.345],[l,58.49]])_(k,E,k===252.28?14.935:9.942);i.box(l+.112,9.254,(22.415+58.49)/2,.36,.389,58.49-22.415,11120826,H);for(let k=0;k<=23;k++){let E=22.849+k*35.265/23;e.box(l+.317,9.269,E,.071,.083,.079,3621445,H)}let x=258.29,y=266.7,A=22.228,T=56.812;i.box(261.07,4.306,39.55,11.35,1.37,35.47,7303283),i.box(261.14,5.014,39.55,11.4,.056,35.56,5724251),i.box(265.539,5.063,39.55,2.635,.079,35.49,2577964),ei(e,A,T,y,5.108,1,1.155,!0),ei(e,x-1.12,y,A,5.108),t.end(y-.874,5.111,A+.088,T,.98),t.end(y-1.458,5.099,A+.193,T,.837),t.end(y-2.107,5.096,A+.093,T,.732),t.row(x,y,5.074,A+.222,.845,-1,.636);let I=[[-1.69,-1.69],[-1.69,1.69],[1.69,1.69],[1.69,-1.69],[-1.69,-1.69]];for(let k=0;k<6;k++){let E=A+3.011+k*5.677,L=261.184+.781*Math.sin(2.07*k);i.box(L,6.641,E,.064,3.295,.066,Yn,H);for(let F=0;F<4;F++){let[z,U]=I[F],[V,G]=I[F+1];i.plane([L+z,7.567,E+U],[L+V,7.567,E+G],[L+V*.084,8.32,E+G*.084],[L+z*.084,8.32,E+U*.084],(F+k)%2?ad:Ub),e.beam([L+z,7.566,E+U],[L,8.342,E],.043,.043,Yn),e.beam([L+z*.633,7.834,E+U*.633],[L,7.365,E],.028,.019,Yn)}i.box(L,8.33,E,.277,.043,.288,Ub);for(let F of[0,2.17]){let z=E+F,U=L-F*.884;e.box(U,5.593,z,.119,1.098,.107,Yn,H),e.box(U,6.138,z,.918,.097,.952,11641990),e.box(U,5.092,z,.62,.085,.621,Yn,H);for(let V=0;V<5;V++){let G=1.257*V+.508*F;t.person(U+.937*Math.cos(G),5.055,z+.928*Math.sin(G),Math.cos(G),Math.sin(G),.671)}}}}function $_(i,e,t){let o=5.523214285714286,c=12.305;i.box((-26.38+128.27)*.5,12.11,33.315,128.27- -26.38,.376,43.76-22.83+.775,10987688),i.box((-26.38+128.27)*.5,13.865,33.91,128.27- -26.38-.38,3.12,15.837,Nb,tt),wr(i,e,-26.38-.322,128.27+.321,22.83-.718,43.76+.249,16.013,1.387,28);for(let l=0;l<28;l++){let d=-26.38+o*l,f=d+o/2;for(let h of[22.83,43.76])i.box(d,13.819,h,.139,4.19,.14,fi,H),e.box(d,13.864,h-.103,.044,3.984,.054,Yn,H),e.beam([d,15.76,h],[f,15.182,h+(h===43.76?-1:1)*.431],.053,.044,Yn),e.beam([d+o,15.752,h],[f,15.182,h+(h===43.76?-1:1)*.431],.053,.049,Yn);for(let h=0;h<4;h++){let p=d+h*o/4;i.side(p+.035,p+o/4-.03,12.451,15.639,25.114,Hf,Mt,l*3+h),i.side(p+.035,p+o/4-.03,8.212,15.74,43.76-.163,2635590,Mt,l+h*3)}i.box(d,10.11,43.76,.173,11.625,.284,tn,H),e.box(f,15.602,22.83+1.465,3.42,.077,.16,16772526,Et,2.071),i.box(f,12.372,22.83-.361,o,.535,.354,Nb),i.box(f,11.982,43.76,o,.451,.293,fi,H),i.box(f,8.278,43.76,o,.451,.293,fi,H),l%4===0&&t.row(d,d+o-.15,8.514,20.988,.73,-1,.624)}for(let l of[-26.38,128.27])for(let d=0;d<7;d++){let f=22.83+20.93*d/7,h=22.83+(43.76-22.83)*(d+1)/7;i.across(l,f+.037,h-.053,c+.159,15.376,3490386,Mt,d),i.box(l,13.873,f,.101,3.23,.101,fi,H)}ei(e,-26.38,128.27,22.83-.388,c),t.row(-26.38+.41,128.27-.634,c,22.83+.08,.89,-1,.676),t.row(-26.38+.41,128.27-.634,c,22.83+1.013,.517,-1,.491)}function e8(i,e,t){for(let n=0;n<10;n++){let a=-84.6+n*16.636,r=a+16.629,s=-69.84,o=-49.92,c=17.82;i.box(a+8.31,10.79,(s+o)/2,16.64,13,19.56,3490124);for(let l=0;l<3;l++){let d=5.71+l*4.01;i.box(a+8.31,d-.139,(s+o)/2,16.638,.398,20.674,tn);for(let f=0;f<6;f++){let h=a+f*2.774;for(let p of[s,o])i.side(h+.043,h+2.71,d+.101,d+3.766,p,3622225,Mt,n*3+f)}for(let f=0;f<4;f++)i.box(a+f*4.16,d+1.795,o+.105,.166,4.11,.158,tn)}for(let l=0;l<12;l++){let d=a+l*16.635/12,f=a+(l+1)*16.635/12,h=c+2.301*Math.sin(Math.PI*l/12),p=c+2.301*Math.sin(Math.PI*(l+1)/12);i.plane([d,h,s],[f,p,s],[f,p,o],[d,h,o],tn);for(let b of[s,o])e.beam([d,h-.092,b],[f,p-.092,b],.127,.164,Yn),i.plane([d,c-.26,b],[f,c-.26,b],[f,p,b],[d,h,b],ad)}}}function Ob(i,e,t){let n=Ji(),a=_r(3371),r=(s,o,c)=>{let l=new xt(n,o),d=new xt(n,o+" \xB7 trim"),f=Go(l,a,t);s(l,d,f),i.save(l,e,628),i.save(d,e,c),f.finish(o)};r(Q_,"Tarzan \xB7 Paddock Club",183),r($_,"Pit gallery",133),r(e8,"Hospitality village",148)}var Bb=11778235,zb=1121355,wa=14869468;function Hb(i,e){let t=N,n=new t,a=Jn(0).right,r=new t(a.z,0,-a.x),s=new t(183.37,8.876,985.34),o={base:n,front:a,right:r},c=new xt({base:s,front:a,right:r},"Ferris wheel \xB7 base"),l=s.clone();l.y+=22.74;for(let _ of[-1,1])for(let S of[-1,1])c.beam([_*8.03,-2.25,S*5.01],[0,22.74,S*2.15],.562,.62,wa),c.beam([_*8.03,2.26,S*5.01],[0,2.94,3.41*S],.33,.49,Bb);c.box(0,.937,0,21,3.65,10.4,zb),c.box(0,2.65,-2.46,20.1,.426,6.27,Bb,H),c.box(0,22.74,0,1,1,6.87,wa,H);let d=new xt(o,"Ferris wheel \xB7 moving rim"),f=34,h=19.15,p=(_,S,w)=>[S*Math.cos(2*Math.PI*_/f),S*Math.sin(2*Math.PI*_/f),w];for(let _=0;_<f;_++){for(let S of[-1,1]){let w=p(_,h,1.32*S);d.beam(w,p(_+1,h,S*1.32),.185,.18,wa,H),d.beam(w,p(_+.5,h-1.61,S*1.32),.059,.079,wa,H),d.beam(p(_+.5,h-1.61,1.32*S),p(_+1,h,1.32*S),.059,.079,wa,H),d.beam(p(_+.5,h-1.61,S*1.32),p(_+1.5,h-1.61,S*1.32),.101,.099,wa,H),d.beam([0,0,1.31*S],w,.061,.048,wa),d.box(...p(_,h,1.461*S),.17,.17,.174,_%3?9428479:16750617,Et,8)}d.beam(p(_,h,-1.32),p(_,h,1.32),.108,.082,wa)}let b=d.finish(i,e,!1,!1),g=c.finish(i,e,!1,!0),u=new xt(o,"Cabins");u.box(0,-1.18,0,1.97,.631,2.067,zb),u.box(0,-.584,0,1.936,.683,2.024,5996696,Mt,3),u.box(0,-.17,0,2.055,.164,2.248,wa),u.box(0,-1.402,0,1.941,.081,2.102,16764306,Et,3);let m=u.finish(new $t,e,!1,!0),v=new nr(m.geometry,e,f);v.name="Fan zone \xB7 cabins",v.frustumCulled=!1,i.add(v);let M=new Ue;return(_,S,w)=>{let x=_.position.distanceTo(s);if(v.visible=g.visible=b.visible=x<(S?705:381),!b.visible)return;let y=.054*w;b.matrix.makeRotationAxis(r,-y).setPosition(l),b.matrixWorldNeedsUpdate=!0;for(let A=0;A<f;A++){let T=y+A*Math.PI*2/f,I=n.copy(l).addScaledVector(a,h*Math.cos(T));I.y+=h*Math.sin(T),v.setMatrixAt(A,M.makeTranslation(I.x,I.y,I.z))}v.instanceMatrix.needsUpdate=!0}}var Sr=1448222,t8=2105639,ks=3623260,Ps=3225152,Is=13422543,Gb=14674413;function Gf(i,e,t,n,a,r,s=10){let o=a*.342;for(let c=0;c<s;c++){let l=c*2*Math.PI/s,d=(c+1)*2*Math.PI/s,f=[0,t+a*Math.sin(l),n+a*Math.cos(l)],h=[0,t+a*Math.sin(d),n+a*Math.cos(d)],p=(b,g)=>[e+o*g,b[1],b[2]];i.plane(p(f,-1),p(f,1),p(h,1),p(h,-1),t8)}i.across(e+r*o,n-a,n+a,t-a,t+a,2434602,Tb,r)}function Ar(i,e,t,n,a,r,s,o=!0){let c=o?2.62:1.85,l=o?.768:.352,d=o?2.975:2.311,f=o?2.5:2.11,h=o?.984:.914,p=n+.468,b=n+c;i.box(t,n+.512,a+(f-d)*.5,1.881,.482,f+d-.179,Sr,tt),i.box(t,n+.931,a+(f-d)*.5,2*h,.888,f+d,r),i.box(t,n+(c+1.245)/2,a-(d-f+1.127)*.5,2*h-.051,c-1.193,f+d-1.187,r,H);let g=a+f+.016,u=a-d-.01,m=b-.09,v=g-1.197;i.plane([t-h+.062,n+1.235,g-.571],[t+h-.062,n+1.235,g-.571],[t+h-.085,m,v],[t-h+.085,m,v],ks,Mt,s*2+1),i.side(t-.571,t+.571,n+.683,n+1.024,g,Sr,zt,5),e.side(t-.235,t+.235,n+.515,n+.653,g+.026,16439854),i.side(t-h+.144,t+h-.144,n+1.25,b-.073,u,ks,Mt,s*2,!0),e.side(t-.262,t+.262,n+.858,n+.982,u-.024,16760359),e.box(t,(b+p)*.5,u,.021,c-.485,.018,Ps);for(let M of[-1,1]){let _=t+h*M;i.plane([_,n+1.32,g-1.848],[_,n+1.32,g-.652],[_,m,v-.113],[_,m,g-1.846],ks,Mt,s*2+5),o?(e.across(_+.02*M,u+.132,g-2.011,n+.873,n+1.188,4606804,tt),e.box(_+.016*M,n+(c+1.292)*.5,g-2.095,.018,c-1.263,.036,Ps),e.box(_+.016*M,n+(c+1.292)*.5,u+.259,.018,c-1.263,.032,Ps)):i.across(_,g-3.814,g-1.937,n+1.32,m,ks,Mt,s),e.box(_+M*.086,n+1.502,g-.734,.259,.221,.203,Sr),e.box(_,n+1.13,g-1.682,.06,.05,.189,Sr),e.box(t+M*.744,n+1.035,g,.321,.173,.055,Gb,Et,.48),e.box(t+M*.857,n+1.073,u,.146,.448,.086,13052956);for(let S of[g-.926,u+.953])Gf(e,_-.052*M,n+.345,S,.362,M)}o&&(e.box(t+.03,n+c+.124,a-.76,.763,.206,.86,Is,zt,5),e.box(t,n+c+.075,a+.834,1.23,.144,.281,15624202,Et,1.2))}function Vf(i,e,t,n,a,r,s,o,c=!0){let d=a+13.629,f=n+4.133,h=-.013,p=g=>n+h*(g-a),b=r%4!==0?o:12370885;i.box(t,n+2.437,a+6.81,1.273*2,3.211,13.63,o),i.box(t,n+.938,a+6.82,1.273*2-.098,.449,13.682,Sr,tt),i.box(t,n+4.018,a+6.81,1.273*2+.068,.14,13.727,Is,H),i.box(t,n+4.17,a+10.73,1.06,.265,1.34,10133149,zt,6),i.box(t,n+4.154,a+3.54,.611,.217,.91,7896964,zt,3),i.box(t,n+2.474,a-.026,2.473,3.05,.133,5198682,zt,24),i.box(t,n+2.668,d+.026,2.379,2.553,.121,b,H);for(let g of[-1,1]){let u=t+g*1.273;i.across(u+g*.008,a+.02,d-.02,n+.939,n+1.668,s,tt),i.across(u+g*.014,a+2.665,a+10.903,n+2.015,n+3.571,16382198,Nn,r,g>0),e.box(u,n+2.539,a+.26,.094,3.062,.069,Is,H),e.box(u,n+2.539,d-.212,.094,3.062,.069,Is,H),e.box(u,n+3.874,a+6.794,.061,.089,13.538,s),e.box(u,n+1.733,a+6.794,.055,.066,13.54,Is,H);for(let m=0;m<6;m++)e.box(u,n+1.098,a+1.039+m*2.28,.051,.042,.274,16689926,Et,.514),e.box(u,n+1.034,a+.578+m*2.28,.046,.672,.029,3422788);for(let m=0;m<3;m++){let v=a+1.22+m*1.111;Gf(e,u-g*.093,p(v)+.447,v,.489,g)}e.box(u-g*.296,n+.516,d-3.483,.184,.959,.187,Ps,H),e.box(u-g*.297,n+.045,d-3.483,.36,.074,.34,Ps)}if(c){let g=d+1.412,u=g+1.14;i.box(t,n+.728,d-.27,2.273,.514,5.175,Sr,tt),i.box(t,n+1.601,g,2.471,1.287,2.246,b),i.box(t,n+2.669,g-.179,2.376,2.247,1.979,b,H),i.box(t,n+3.82,g-.149,2.391,.256,1.977,b),i.plane([t-1.173,n+1.99,u],[t+1.173,n+1.99,u],[t+1.162,n+3.18,u-.324],[t-1.162,n+3.18,u-.324],ks,Mt,r),i.side(t-.841,t+.841,n+.596,n+1.864,u+.021,1580321,zt,9),i.side(t-1.143,t+1.143,n+3.156,n+3.674,u-.285,16316664,Nn,r,!0),e.box(t,n+1.201,u+.037,.19,.228,.035,Is,H),e.box(t,n+.458,u,.445,.13,.057,16768036);for(let m of[-1,1]){let v=t+m*1.214;i.across(v,g-.628,g+.832,n+2.19,n+3.165,ks,Mt,r+1),e.box(v+m*.132,n+2.569,g+.811,.163,.525,.287,Ps,H),e.box(v,n+1.748,g-.538,.094,.113,.12,Sr),e.box(v-m*.197,n+.966,u,.337,.298,.097,Gb,Et,.495);for(let M of[g,d-1.998,d-.947])Gf(e,v-m*.061,p(M)+.47,M,.536,m)}}}var Yi=14474975,En=11645876,ui=8490129,jf=3356735,Tr=1382687;function n8(i,e,t){let n=-45.62,a=5.623;i.box(33.01,10.117,41.748,157.31,3.506,.316,Tr),i.box(-45.339,10.022,35.756,.244,3.686,12.57,Tr);for(let r=0;r<3;r++){let s=8.533+r*1.125;for(let o=0;o<8;o++){let c=26.6+1.901*o;i.across(n-.085,c+.045,c+1.863,s,s+1.079,2438724,Mt,o*2),r||e.box(n-.179,s+1.61,c,.168,3.454,.07,En,H)}i.box(n-.17,s-.03,34.23,.181,.084,15.17,En,H)}for(let r=0;r<28;r++){let s=n+r*a,o=s+a*.5,[,c]=Va(r);i.box(o,6.487,44.086,a-.501,3.228,.086,3687242,zt,21),i.box(s,6.431,44.13,.218,3.447,.207,5594978),i.box(o,8.338,43.158,a,.315,2.474,5922915,H),i.box(o,8.117,44.41,a,.531,.132,jf),e.side(s+.296,s+a-.312,7.895,8.275,44.494,Yi,Nn,r),e.box(o,7.791,44.238,3.256,.056,.17,Yi,Et,1.51);for(let l=0;l<3;l++)i.box(s+l*a/3,12.199,42.013,.079,7.749,.102,En,H),r%4===1&&l===2&&i.side(s+3.816,s+5.438,11.193,11.61,42.019,c,Et,1.014)}for(let r of[9.501,10.697,13.248,14.53,15.778])i.box(50.99,r,43.645,154.62,.084,.18,En,H);ei(e,n,111.63,44.315,8.473,1,1.102),t.row(-44.36,108.624,8.498,42.867,.184,1,.69),i.box(-48.845,8.233,39.07,6.073,.388,9.211,ui,H),i.box(-48.813,6.49,35.884,5.353,3.57,2.861,4212045,tt);for(let r of[-44.231,-38.674]){i.box(r,6.758,44.363,.18,3.956,.185,ui,H),i.beam([r,4.669,50.002],[r,8.314,44.363],.169,.216,ui),e.beam([r,5.801,49.989],[r,9.513,44.374],.057,.061,En);for(let s=0;s<6;s++)e.box(r,5.31+s*.713,49.964-s*1.112,.056,1.164,.052,En)}for(let r=0;r<21;r++){let s=49.862-r*.264,o=4.883+r*.174;e.box(-41.448,o,s,5.725,.128,.287,ui,H),e.box(-41.448,o+.062,s+.131,5.724,.053,.021,Yi,H)}ei(e,35.861,43.423,-51.723,8.387,1,1.09,!0),i.box(-52.006,7.571,31.732,8.811,6.051,6.294,2962495,tt),i.box(-51.216,10.913,29.346,9.255,3.219,5.489,3686217),e.box(-51.482,8.552,34.917,8.935,.162,.291,En,H);for(let r=0;r<3;r++)e.side(-55.937+r*2.94,-53.238+r*2.94,5.215,7.167,34.915,2570310,Mt,r);for(let r of[119.17,128.92,138.71,148.155,156.745]){let s=40.378;i.box(r,8.663,s,2.977,.646,2.59,ui,zt,4),e.box(r,9.037,s,3.16,.104,2.846,En,H)}}function i8(i,e,t){let n=-49.811,a=-26.327,r=28.577,s=43.896,o=15263195,c=11383476,l=3685440,d=3224374,f=2304302;i.box((n+a)/2,8.414,(r+s)/2,a-n,7.535,s-r,d,tt),i.box((n+a)*.5,12.363,(r+s)/2,a-n+.061,.481,s-r+.147,f,H);for(let h of[n,a])i.box(h,12.891,(r+s)/2,.151,1.538,s-r+.24,Tr),e.box(h,13.67,(r+s)/2,.185,.066,s-r+.44,En,H);for(let h of[r,s]){i.box((n+a)*.5,13.013,h,a-n+.109,1.306,.19,Tr),i.box((n+a)*.5,11.84,h,a-n+.079,.211,.248,6647928,H),e.box((n+a)*.5,13.697,h,a-n+.242,.077,.258,En,H);for(let p=0;p<6;p++){let b=n+(p+.5)*(a-n)/6;i.side(b-.896,b+.896,9.376,10.57,h+.113,1844012,Mt,p+17),e.box(b,10.533,h+.16,1.904,.065,.157,Tr,H),e.box(b,9.949,h+.155,.052,1.173,.093,En,H),p%2===0&&i.side(b-1.512,b-.519,5.121,7.342,h+.126,1383975,Mt,2*p)}}i.box(-42.051,14.214,39.22,4.342,3.761,4.891,3358278,zt,25),e.box(-42.048,16.119,39.217,4.719,.126,5.11,6844794,H);for(let h of[-43.242,-41.053])e.box(h,16.521,38.144,1.294,.753,1.439,11644065,zt,7),e.box(h,16.957,38.144,1.13,.093,1.11,2500145);for(let h of[-45.56,-39.8])e.box(h,13.747,30.884,4.07,2.32,4.253,5396574,zt,21),e.box(h,14.962,30.887,4.15,.103,4.42,c,H);i.box(-33.577,13.544,38.03,8.829,1.987,8.61,14342609,tt),wr(i,e,-38.026,-29.187,33.677,42.371,14.669,1.347,3,!0),ei(e,-46.291,-30.44,43.738,12.705,-1),i.box(-39.671,8.372,45.54,9.913,.213,3.412,1843495,H),ei(e,-44.615,-34.774,47.212,8.445,1,1.172),ei(e,43.83,47.19,-44.583,8.445,1,1.172,!0),ei(e,43.83,47.19,-34.79,8.445,-1,1.172,!0);for(let h of[-44.38,-35.044])i.box(h,6.511,47.087,.196,4.141,.193,ui,H);for(let h of[8.61,11.477])for(let p=0;p<2;p++){let b=33.012+p*2.198;i.across(n-.105,b,b+2.096,h,h+1.135,2109493,Mt,p*3)}for(let h of[-72.346,-65.068])i.box(h,6.353,22.071,7.181,3.103,7.103,14605524,tt),wr(i,e,h-3.553,h+3.563,18.56,25.578,7.975,1.331,2,!0),e.box(h,6.566,25.688,.095,3.16,.059,ui,H),e.box(h,5.24,25.693,7.233,.088,.077,ui,H);for(let h=0;h<2;h++)t.row(-43.953,-35.566,8.438,45.651+h*.896,.42,1,.521);t.row(-71.42,-61.77,4.65,26.274,.437,1,.673)}function Vb(i,e,t,n,a,r,s,o){let c=a*.82;if(i.box(e,t+c*.5,n,a,c,r,s,tt),i.box(e,t+c,n,a+.046,.053,r+.03,ui,H),o){i.box(e,t+.119,n,a+.046,.058,r+.04,Tr,H);for(let l of[-1,1])i.box(e+l*(a/2-.016),t+c/2,n+r*.5,.041,c,.063,ui,H);i.box(e,t+c*.675,n+r*.5,a*.177,.126,.043,Tr,H)}}function jb(i,e,t,n,a,r,s,o,c,l){let d=t+r,f=a+s;i.slab(t,d,a,f,n+o+.173,n+o,13882835),i.side(t,d,n+o-.333,n+o,f,c,tt),e.side(t+.084,d-.084,n+o-.322,n+o-.014,f+.026,Yi,Nn,l);for(let h of[t,d])e.box(h,n+o/2,f,.084,o,.077,ui,H),e.beam([h,n+o-.032,f],[h,n+o+.163,a],.117,.123,ui),e.beam([h,n+o-.714,f],[h,n+o-.036,f-1.38],.061,.062,En);e.box((t+d)*.5,n+o-.137,f-1.32,r*.9,.045,.156,Yi,Et,1.959)}function a8(i,e,t,n){for(let a=0;a<8;a++){let r=2+a*3+(a>=4),s=-26.1+a*17.014,[,o]=Va(r),c=[3356995,9836324,2043461,3686469,807485,1912141,15592935,1714529][a],l=46.771+n()*.47,d=4.791;if(a===0&&(d=4.812),Vf(i,e,s,d,l,r,o,c,a!==6),a!==2&&a!==5?(Vf(i,e,s+6.63,d,l+.327,r+1,o,c,a%3===0),jb(i,e,s+1.287,d,l+1.233,4.04,9.873,3.781,c,r)):(Ar(i,e,s+6.53,4.672,56.481,a===2?Yi:3622227,a,!0),Ar(i,e,s+10.43,4.726,52.643,10791343,a,!1)),a<7){jb(i,e,s+8.22,4.78,44.412,5.974,4.083,3.418,c,r);for(let f=0;f<4;f++)Vb(e,s+8.982+1.473*f,4.837,47.57,1.007,.806,n()>.41?jf:o,!0);for(let f=0;f<4;f++){let h=s+9.551+5.427*n(),p=49.575+n()*8.33;(a===2||a===5)&&h<s+12.245||t.person(h,4.782-(p-49)*.016,p,-.5,.9,.742,52+(a*3+f)%4)}}for(let f=0;f<3;f++)t.person(s+2.189+f,4.616,61.273+n()*.8,.197,-1,.866,52+a%4)}Ar(i,e,-31.607,4.714,54.109,15461093,7),Ar(i,e,-35.206,4.757,51.561,3752795,4,!1);for(let a=0;a<5;a++)Ar(i,e,117.05+3.427*a,4.74-a*.024,49.109,[2371404,16053231,3291715,9988674,Yi][a],a,a%3!==1);for(let a=0;a<2;a++){let r=135.71+a*10.27;wr(i,e,r,r+10.25,45.191,55.177,7.785,1.725,2,!0),i.box(r+5.07,6.16,45.45,10.26,3.33,.102,Yi),i.box(r+.079,6.16,50.053,.091,3.35,10.029,Yi),e.box(r+10.118,6.16,55.106,.103,3.361,.11,En,H),e.box(r+5.134,6.16,55.104,.09,3.361,.093,En,H),e.box(r+5.134,7.549,54.185,7.79,.063,.188,16052699,Et,1.997),e.box(r+5.142,5.326,53.21,7.739,1.561,.749,jf),i.side(r+.344,r+9.893,5.332,5.839,53.62,16579833,Nn,a===0?38:39),t.row(r+1.02,r+8.896,4.571,53.977,.45,-1)}for(let a=0;a<6;a++)for(let r=0;r<(a%2?1:3);r++)Vb(e,8.456+a*1.311,4.691+.84*r,83.71,1.001,.971,11306589,!0);for(let a=0;a<10;a++){let r=-10.357+5.759*a;if(a===4||a===8)continue;let s=77.639+a%3*1.418;Ar(i,e,r,4.635,s,[14079957,3423047,4941695,Yi,5594465,15624228][a%6],a,a%3===0)}for(let a=0;a<2;a++){let r=49.12+a*8.011;i.box(r,5.87,78.428,7.18,2.43,2.815,a?1519190:3758934),i.box(r,7.112,78.428,7.278,.127,2.931,En,H);for(let s=0;s<22;s++)e.box(r-3.375+s*.317,5.963,79.882,.073,2.192,.09,a?1847635:3691605)}}function r8(i,e,t){i.box(169.615,8.613,34.56,22.18,.423,5.571,9409430,H),i.box(169.615,10.18,34.559,22.283,2.869,5.271,3752522,tt),wr(i,e,158.428,180.811,31.801,37.282,11.74,.824,5,!0);for(let n of[-1,1]){let a=34.543+n*2.696;for(let r=0;r<9;r++)i.side(158.48+2.478*r,160.86+2.478*r,9.719,11.232,a,2503488,Mt,r);e.truss([158.32,8.795,a+.087*n],[180.741,8.795,a+.087*n],.737,.843,.099,En);for(let r of[163.16,177.873])i.box(r,6.123,a,.419,4.788,.431,En,H),e.box(r,4.767,a,.638,.769,.623,14853410)}t.row(165.121,176.346,4.431,53.048,.361,-1)}function Wb(i,e,t){let n=_r(74178);for(let a of[n8,i8,a8,r8]){let r=Ji(),s=new xt(r,"Paddock \xB7 "+a.name),o=new xt(r,s.name+" \xB7 fixtures"),c=Go(s,n,t);a(s,o,c,n),i.save(s,e,512),i.save(o,e,148),c.finish(a.name)}}var Sa=2041653;var pi=8884635,Ds=15133161,Ls=13619143;function s8(i,e){i.box(-51.56,7.814,24.23,11.58,6.67,8.95,Sa),i.box(-51.64,11.27,22.37,11.66,7.64,8.26,Sa);for(let a=0;a<2;a++){let r=8.17+a*3.39;i.box(-51.64,r-.25,22.34,11.84,.41,8.91,1515049,H);for(let s=0;s<7;s++){let o=18.76+s*1.022;i.across(-57.35-.124,o,o+.956,r,r+2.79,1600428,Mt,s+a*23),e.box(-57.35-.15,r+1.4,o,.107,2.81,.055,Sa,H)}for(let s=0;s<9;s++){let o=-46.7-s*1.15;i.side(o-1.075,o,r,r+2.79,17.941,1460082,Mt,12+s+a*11,!0),e.box(o+.029,r+1.39,17.91,.062,2.876,.16,1515565,H)}}i.box(-51.63,14.913,22.17,11.91,.612,9.602,Sa,H),i.box(-51.72,11.33,17.826,11.99,.75,1.28,2897219,tt),i.plane([-57.35,11.08,17.66],[-45.86,11.08,17.66],[-45.86,14.89,16.92],[-57.35,14.89,16.92],2700096,tt);for(let a=0;a<7;a++){let r=-57.014+a*1.586;i.plane([r,11.63,17.475],[r+1.474,11.63,17.475],[r+1.474,13.92,16.978],[r,13.92,16.978],2381178,Mt,a+5)}i.side(-56.82,-46.33,14.05,14.88,16.86,Ds,Nn,37,!0);for(let a of[17.92,26.18]){for(let r=0;r<11;r++)e.box(-57.23+r*1.096,15.567,a,.049,.986,.051,pi,H);e.box(-51.71,16.043,a,11.29,.052,.052,pi,H)}i.box(-50.04,15.676,23.3,4.4,1.02,3.6,pi,zt,8),i.box(-46.971,16.373,23.61,2.23,2.41,2.48,Sa,zt,15);for(let a=0;a<5;a++){let r=3.33+a%3*1.34;e.box(-57.047+a*2.75,15.17+r/2,25.12,.048,r,.048,pi,H)}e.truss([-57.81,16.321,22.65],[-45.57,16.321,22.65],.558,.69,.061,pi),e.box(-56.5,15.988,22.65,.11,1.82,.11,pi,H),e.box(-48.8,15.988,22.65,.11,1.82,.11,pi,H),i.box(-52.31,9.421,30.49,9.88,9.16,8.193,3818060,zt,51),i.box(-52.16,13.99,30.46,10.23,.26,8.36,Ls),i.across(-57.261,26.719,33.76,9.431,11.53,3696008,Mt,19)}function o8(i,e){let a=r=>-45.75+r*5.64+(r>=28?6.31:0);for(let r=0;r<34;r++){let s=a(r),o=s+5.64*.5,[,c]=Va(r),l=21.6;i.box(o,6.361,33.06,5.64+.019,3.891,21.97,9212046,1),i.across(s,21.58,22.25,4.56,8.36,Ls,1),i.side(s+.16,s+5.64-.16,4.805,7.817,l,c,_b,r,!0),i.box(s,6.561,l,.269,3.819,.585,Ls,1),i.box(o,8.044,l,5.64,.633,.575,Sa),i.side(s+.132,s+5.64-.132,7.762,8.329,l-.296,Ds,Nn,r,!0),e.box(o,7.665,l-.057,5.64-.48,.034,.067,16055034,Et,1.92);for(let d of[-1,1])e.box(o+d*2.588,6.22,l-.047,.078,2.94,.103,pi,H);if(e.box(o,4.861,l-.131,5.64-.521,.083,.393,7829109,H),e.box(o,7.52,l-.21,5.64-.38,.104,.39,c,tt),r<28||r>28){let d=r>28,f=d?13.21:11.917;i.box(o,(8.28+f)/2,28.112,5.64+.02,f-8.28,13.03,Sa),i.box(o,f,27.901,5.64+.01,.215,14.47,10263965,H),i.box(o,8.407,21.321,5.64,.214,2.025,8554896,H);for(let h=0;h<4;h++){let p=s+h*5.64/4;i.side(p+.035,p+5.64/4-.022,8.827,f-.207,21.431,d?2314346:4085092,Mt,r*4+h,!0),e.box(p,10.061,21.308,.054,3.29,.211,8489616,H)}i.box(o,f-.121,20.601,5.64+.011,.946,.24,2632759,H),i.side(s+.055,s+5.64-.055,f-.494,f+.216,20.471,Ds,Tn,r<28?3:17,!0),e.box(o,f+.343,20.687,5.64,.106,.482,13357523,H);for(let h=0;h<5;h++)e.box(s+h*1.128,9.145,20.352,.038,1.32,.05,pi,H);if(e.box(o,9.758,20.355,5.64,.041,.056,pi,H),r%2===1&&r>28){e.box(o,14.289,21.38,.057,4.761,.057,Ls,H);let h=[16603417,14625080,16513267,543899][Math.floor(r/2)%4];e.side(o,o+1.47,15.52,16.56,21.37,h,vr,0)}}if(r>1&&r!==15){e.box(o-1.98,5.452,20.787,.708,1.279,.587,2369585,H);for(let d=0;d<4;d++)e.box(o-1.98,5.16+d*.214,20.476,.595,.132,.032,c);e.box(o-2.02,6.193,20.783,.79,.086,.729,Ls,H)}}i.box(a(28)-3.155,6.499,30.074,6.31,3.827,16.7,4277066,zt,6);for(let r=0;r<5;r++){let s=-14.9+r*40.35;i.box(s,8.167,36.18,3.87,7.83,4.12,9738651,zt,32),e.box(s,12.113,36.18,4.185,.233,4.699,Ls)}i.box(157.939,6.41,30.883,11.745,3.717,18.055,6515829,zt,28),i.box(137.342,11.39,34.77,27.95,5.36,5.4,3359830,zt,21),i.box(128.62,14.94,34.31,5.48,5.36,4.43,6450806,zt,19),i.side(126.5,148.95,12.64,13.93,32,Ds,Nn,38,!0),i.box(99.05,12.982,30.49,6.76,2.112,4.33,9409942,zt,9)}function c8(i){for(let e=0;e<10;e++){let t=-34.3+e*16.4+(e>=8?5.7:0),[,n]=Va(e*3+2+(e>3)),a=8.21;i.box(t,5.35,a,5.66,.8,1.071,Sa,tt),i.box(t,6.254,a,5.49,1.02,.336,2567222,tt);for(let r=0;r<7;r++){let s=t+r*.737-2.196;i.side(s-.316,s+.316,5.932,6.453,8.02,n,zo,1),i.box(s,6.038,a+.76,.482,.709,.43,2435118)}i.box(t,7.218,a,5.866,.135,2.002,Sa,2),i.box(t,7.401,a,5.74,.329,1.941,n,tt),i.side(t-2.73,t+2.73,7.262,7.564,7.226,Ds,Nn,e*3+2+(e>3),!0);for(let r of[-2.64,2.64])i.box(t+r,6.21,7.491,.106,2.71,.11,pi,2)}}function l8(i,e,t){function s(o,c,l=.025){for(let d=1;d<o.length;d++)e.beam(o[d-1],o[d],l,l,c,tt)}for(let o=0;o<10;o++){let c=3*o+(o>3?4:3);if(c>27)break;let l=-45.75+(c+.5)*5.64,[,d]=Va(c);i.box(l,6.871,20.985,.228,3.976,.31,1645601,H),i.box(l,7.976,18.27,.446,.265,6.551,1645601,H),i.box(l,8.191,18.42,.25,.173,5.72,d,tt),i.box(l,7.795,15.146,.515,.356,.421,1645601,H);for(let f of[-1,1]){let h=l+f*2.212;e.beam([l,7.95,17.312],[h,7.95,17.312],.189,.173,1645601,H),e.beam([l+f*.335,8.267,18.913],[h,8.051,17.35],.054,.05,11909820,H),e.box(h,7.821,17.319,.233,.362,.41,8621203,H),e.box(h,7.756,17.526,.202,.112,.091,16768705,Et,1.13),e.box(l+f*.24,7.958,17.973,.033,.178,4.959,d),e.beam([l,7.46,21.197],[l,7.81,19.271],.097,.147,1645601),s([[l,8.284,19.4],[l+.313*f,8.274,18.118],[h,8.148,17.387],[h+.205*f,7.743,17.611],[h+.265*f,6.764,18.222],[h+.086*f,5.461,18.735],[h-.224*f,5.124,18.822],[h-.416*f,4.956,18.645],[h-.974*f,4.911,18.398],[h-1.012*f,4.924,18.841],[h-.517*f,5.053,19.255],[h,5.23,20.436]],1382171,.033);let p=l+f*3.649;i.box(p,5.611,19.836,1.067,1.26,1.09,1645601,tt),e.box(p,5.966,19.267,.887,.348,.068,3159364,zo,1),e.box(p,5.451,19.247,.977,.487,.077,d),e.box(p,6.236,19.873,1.081,.042,1.183,11909820,H);for(let b of[-1,1])for(let g of[-1,1])e.box(p+b*.43,4.934,19.811+g*.378,.118,.183,.139,2237481);for(let b=0;b<2+o%2;b++){let g=p*2.014+b*1.463;t.person(p+f*(.598+.674*b+.141*Math.sin(g)),4.852,17.839+.573*(b%2)+.428*Math.cos(g),-f*.627,-.784,.78,52+o%4)}o%4!==3&&t.person(h+.641*f,4.849,16.174+.382*Math.sin(l),-f,.041,.784,56+o%4),e.box(h,7.974,17.23,.302,.142,.331,d)}for(let f=0;f<2;f++)e.box(l+(f-.5)*.149,7.671,15.087,.118,.192,.138,f?15740432:171604,Cs,f?6:-1)}for(let o=-41;o<117;o+=5.64)for(let c of[15.781,18.04]){let l=o+(c>16?-.136:.466);e.box(l,4.815,c,.271,.023,.094,16041563)}for(let o=0;o<9;o++){let c=135+o*8.734,l=17.398+Math.max(0,c-155)*-.0131;c<145&&t.person(c+1.24,4.786,l+.824,.72,-.634,.793,48+o%4),c>163&&c<173&&t.person(c+.29,4.776,l+1.314,.74,-.634,.794,51),e.box(c,4.916,l,.304,.092,.292,1645601),e.box(c,5.058,l,.172,.241,.158,15287575),e.box(c,5.184,l,.114,.143,.104,Ds),e.box(c,5.283,l,.079,.101,.083,15423773)}for(let[o,c,l]of[[132,6.38,7.32],[272.15,6.614,12.38]])i.box(o,c+.121,l,.356,.493,.224,13948106,H),i.box(o-.016,c+.382,l,.187,.164,.174,2106150,H),i.box(o+.087,c+.512,l,.342,.213,.289,1185049),i.box(o-.188,c+.526,l,.183,.143,.139,2040361,H),i.box(o-.283,c+.529,l,.019,.128,.117,1385263,Mt,6),e.beam([o+.271,c+.56,l-.088],[o+.107,c+.22,l-.151],.022,.022,1645601),e.box(o,c-.532,l,.083,1.073,.08,pi,H)}function qb(i,e,t){let n=Ji(),a=new xt(n,"Pit building and control tower"),r=new xt(n,"Windows, bay furniture and flagpoles"),s=new xt(n,"Timing stations"),o=new xt(n,"Service arms and rear signal repeaters"),c=new xt(n,"Air lines, cameras and tool trolleys"),l=Go(o,_r(14488),t);l8(o,c,l),l.finish("Service crews"),i.save(o,e,435),i.save(c,e,206),s8(a,r),o8(a,r),c8(s),i.save(a,e,690),i.save(r,e,199),i.save(s,e,276)}var Ri=1645349,Zi=9738653,rd=14738654;function Fs(i,e,t,n,a,r,s,o,c,l=1.31){let f=Jn(t).p.y,h=new xt(Ji(t,0,0,f),c),p=new xt(h.basis,"Bracing \xB7 "+c),b=(n+a)/2,g=a-n,u=o===-1;for(let M of[n,a]){h.box(0,(r-2)*.5,M,l*.83,r+2.194,.824,Ri,H),p.box(0,r+.094,M,l*1.12,.284,1.025,Zi,H),p.box(0,.617,M,l*.94,1.53,1.1,4606034);for(let _=.382;_<r-.08;_+=.332)p.box(l*.61,_,M,.066,.05,.592,Zi,H);for(let _ of[-1,1])p.box(l*.601,r*.482,M+_*.312,.073,r+.062,.064,Zi,H)}h.box(0,r+s/2,b,l,s,g+.952,Ri,H),h.box(0,r-.064,b,l+.081,.138,g+1.11,Zi,H),h.box(0,r+s+.04,b,l+.095,.094,g+1.11,Zi,H);let m=l*.5+.031;for(let M of[r+.087,r+s-.07])p.box(-m-.04,M,b,.08,.063,g+.89,rd,H);let v=u?1:Math.max(1,Math.round(g/(s*5.17)));for(let M=0;M<v;M++){let _=n-.387+M*(g+.774)/v,S=_+(g+.774)/v;h.across(-m,_,S,r+.059,r+s-.024,rd,Tn,u?17:o),h.across(m,S,_,r+.059,r+s-.024,rd,Tn,u?17:o)}if(u){let _=a+.44,S=(18.085+_)/2;h.box(0,r+.5*s,S,l-.019,s-.02,18.085-_,214316,H);for(let x of[-1,1])h.across(x*m,_,18.085,r+.044,r+s-.043,rd,Tn,17,x>0),p.box(x*(m-.062),r+.014,S,.108,.089,18.085-_,Zi);h.box(0,r-.092,S,l+.064,.172,18.085-_,2768441,H),h.box(0,(r-.427)*.5,18.085,1.05,r+.431,.73,344879,H),h.box(0,.919,n,l+.051,3.019,1.205,1460344),h.box(0,3.645,n,l+.044,3.441,.892,866694),h.box(0,3.469,a,l+.041,3.246,1.013,546103);let w=r-.512;h.box(-m-.19,w+.828,-.48,.336,1.713,2.78,461070),p.box(-m-.187,w+1.76,-.48,.67,.083,2.932,Ri,H);for(let x=0;x<5;x++)for(let y=0;y<4;y++){let A=-1.567+x*.544,T=w+.239+y*.408;p.box(-m-.424,T+.195,A,.364,.034,.454,329224),p.box(-m-.371,T,A,.074,.407,.478,1118744,H),h.across(-m-.52,A-.178,A+.178,T-.179,T+.179,y<2?16718601:y===2?7466400:16755470,Cs,y<2?x:7)}for(let x of[-4,2.905])for(let y=0;y<2;y++)p.box(-m-.057,r+.176,x+y*.76,.233,.12,.54,13428223,Et,4.6);h.box(0,r-.817,a+1.1,2.38,.201,2.616,Ri,H),h.box(0,r+.069,a+1.95,.634,1.704,.222,Ri,H),h.across(-.261,a+.283,a+1.77,r-.562,r+.582,9740258,zo);for(let x=0;x<=9;x++)p.box(-1.06,r+.019,a+.15+x*.22,.033,1.36,.031,Zi,H);p.box(-1.042,r+.703,a+1.04,.04,.04,2.37,Zi,H);for(let[x,y]of[[n,1.811],[a-.836,3.451],[2,2.126]])p.box(0,r+s+y*.5,x,.051,y,.051,2698039,H),p.box(0,r+s+y,x,.114,.131,.114,16727317,Et,2.9)}i.save(h,e,691),i.save(p,e,228)}function d8(i,e){let t=new xt(Ji(),"Pit exit \xB7 clock and signal"),n=new xt(t.basis,"Pit exit \xB7 clock housing and repeaters"),a=129.55,r=7.871,s=13.718,o=10.192,c=410415,l=9860403;t.box(a,8.284,r,1.11,7.037,.69,c,H),t.box(a,11.009,(r+s)/2-.071,1.325,1.941,s-r+.551,c,H);for(let d of[-1,1]){t.across(a+d*.673,r-.289,s+.18,10.073,11.957,15857134,Tn,18,d>0),n.box(a+d*.682,10.304,(r+s)/2,.018,.024,s-r+.408,l),n.box(a+d*.69,10.037,(r+s)/2,.041,.09,s-r+.41,Ri),n.box(a+d*.65,11.959,(r+s)/2,.065,.045,s-r+.525,c,H);for(let f=0;f<2;f++){let h=f?r+.664:r+1.465;n.box(a+d*.168,10.019,h,.39,.28,.272,Ri),n.box(a+d*.168,9.856,h,.477,.044,.31,16775386,Et,1.21)}}for(let d=0;d<3;d++){let f=6.204+d*.373;t.box(a-1.204,f,r,.241,.384,.469,Ri,H),n.box(a-1.429,f+.179,r,.547,.052,.442,Ri,H);for(let h of[-1,1])n.box(a-1.387,f+.087,r+.21*h,.482,.18,.024,Ri,H);t.across(a-1.338,r-.162,r+.162,f-.162,f+.162,d===0?65363:2689291,Cs,d===0?-1:8),t.across(a+1.338,r+.162,r-.162,f-.162,f+.162,d===0?63620:3279115,Cs,d===0?-1:8)}n.box(a,6.6,r,2.55,.146,.127,Zi,H),t.box(a+1.198,6.602,r,.244,1.201,.468,Ri,H),n.box(a+.838,6.242,r+.42,1.45,.094,.557,Zi,H),n.box(a+.471,8.258,r+.38,.614,2.176,.181,c,H),i.save(t,e,589),i.save(n,e,287)}function Xb(i,e){Fs(i,e,31.09,-14.141,8.117,5.79,1.608,-1,"Start signals",1.48),Fs(i,e,1876.86,-14.86,15.24,5.362,1.529,5,"Gantry at the Masters approach"),Fs(i,e,2779.83,-13.89,14.46,5.572,1.472,7,"Back straight gantry"),d8(i,e),Fs(i,e,979.3,-15.01,13.694,5.651,2.075,6,"Hunserug bridge",1.117),Fs(i,e,3321.2,-15.291,13.686,5.726,1.856,3,"Arena bridge",1.875),Fs(i,e,4052.5,-15.17,13.53,5.828,2.31,1,"Final bridge",2.31)}async function Kb(i,e,t){let n=new Float32Array(e.memory.buffer,e.signals(),18),a={value:new je},[r,s,o]=await Promise.all([Eb(a,n,t),Rb(i),Lb(i,a)]),c=xb(i);qb(c,r,o),Wb(c,r,o),Ob(c,r,o),Xb(c,r),Fb(c,r,o);let l=kb(c,r,o);Cb(c,r,o);let d=Hb(i,r);return(f,h,p,b,g,u,m)=>{a.value.set(g,b,u==="race"&&m>0?Math.min(5,1+Math.floor((3-m)/.54)):0,u==="race"&&m<=0?1:0),o.update(f,h,p),s(f,h,p),c.update(f,h,p),l(b),d(f,p,g)}}var Er=globalThis.__buffers.get("env/rails.bin");var Jb=`varying vec2 localUV; varying vec4 profile;
`;function Yb(i,e,t){i.customProgramCacheKey=()=>e,i.onBeforeCompile=n=>{n.vertexShader=Jb+`attribute vec4 details;
`+n.vertexShader.replace("#include <begin_vertex>",`#include <begin_vertex>
 localUV=uv;profile=details;`),n.fragmentShader=Jb+n.fragmentShader,t(n)}}function h8(i){let e=new xn({color:16777215,side:yt,roughness:.81});return e.name="Galvanized steel, concrete and modular protection",Yb(e,"crashRail",t=>{t.uniforms.fascia={value:i},t.fragmentShader=Rs+t.fragmentShader.replace("#include <map_fragment>",`
    vec2 v=localUV;
    float course=profile.z;
    float style=profile.x;
    float metal=0.;
    float gloss=.83;
    float metalAA=min(.38,.48*fwidth(v.y));
    float alongAA=min(.5,fwidth(v.x));
    float picket=abs(fract(course*.2483+.5)-.5)*4.028;
    float var0=.81+.19*fract(sin(floor(course*.2483)*8.17)*57.654);
    vec3 base=vec3(.4);
    float seam=0.;
    if(style<.5){
      vec2 rib=vec2(picket,mod(v.y-.056,.311));
      float stripe=cos((rib.y-.078)*40.4);
      float bolt=(1.-smoothstep(.016,.032+alongAA*.2,length(vec2(rib.x,rib.y-.155))))*(1.-smoothstep(.02,.17,alongAA));
      float ridge=(.67+.278*stripe)*(1.-smoothstep(.035,.172,metalAA));
      float joint=smoothstep(.001,.014+metalAA,abs(rib.y-.155));
      float shade=mix(.731,ridge+.8*smoothstep(.049,.162,metalAA),.75-.56*profile.y);
      base=vec3(.381,.426,.467)*var0*shade*(.67+.33*joint)+bolt*.36;
      metal=.52;gloss=.435;
    }else if(style<1.5){
      float joint=smoothstep(.001,.016+alongAA*.11,picket);
      float salt=sin(course*7.31+sin(course*6.45))*sin(course*29.);
      float wash=.898+.091*var0+.05*salt;
      base=(profile.y>7.?vec3(.013,.122,.043):vec3(.444,.443,.405))*wash*(.55+.45*joint);
      float strip=abs(v.y-.913);
      base*=.63+.37*smoothstep(.012,.292,v.y);
      base*=.86+.14*smoothstep(.001,.006+metalAA,strip);
    }else if(style<2.5){
      float band=abs(fract(course*.428)-.5)*2.334;
      float belt=1.-smoothstep(.02,.059+alongAA*.15,band);
      float lip=.86+.14*smoothstep(.0,.029,abs(mod(v.y+.019,.292)-.008));
      base=mix(vec3(.019,.021,.024),vec3(.072,.073,.081),belt)*lip;
      base*=.8+.22*smoothstep(.4,1.17,v.y);
      gloss=.66;
    }else if(style<3.5){
      vec2 disc=fract((v+vec2(.33,.118))/.69)-.5;
      float d=length(disc);
      float radius=smoothstep(.204,.244,d)*(1.-smoothstep(.467,.504,d));
      base=vec3(.004,.004,.005)+radius*vec3(.022,.024,.026);
      gloss=.733;
    }else if(style<4.5){
      float joint=abs(fract(course*.6666)-.5)*1.5;
      float pad=mod(floor(course*.6666+.5),4.);
      float dark=1.-smoothstep(.01,.042+alongAA*.21,joint);
      base=mix(vec3(.028,.03,.034),vec3(.613,.026,.013),1.-step(2.,pad));
      base*=1.-.81*dark;
      gloss=.61;
    }else if(style<5.5){
      base=vec3(.257,.293,.316)*(.696+.3*step(.54,profile.y));
      metal=.452;gloss=.487;
    }else if(style<6.5){
      base=(profile.y>1.5?vec3(.085,.376,.138):vec3(.43,.42,.392))*var0;
    }else{
      base=lettering(profile.y,v);
      float eyelet=length(vec2(min(fract(v.x),1.-fract(v.x))*5.,abs(abs(v.y-.5)-.464)));
      float grommet=1.-smoothstep(.014,.021+metalAA,eyelet);
      float hem=smoothstep(.0,.027,min(v.y,1.-v.y));
      float grain=sin(course*3.+sin(v.y*6.28))*sin(course*4.328)*.021;
      base=base*(.923+grain)*(.851+.149*hem)+.18*grommet;
      gloss=.654;
    }
    diffuseColor.rgb=base;
   `).replace("#include <roughnessmap_fragment>","float roughnessFactor=gloss;").replace("#include <metalnessmap_fragment>","float metalnessFactor=metal;")}),e}function f8(){let i=new Xn({color:16777215,side:yt,transparent:!0,depthWrite:!1});return i.forceSinglePass=!0,i.name="Catch fence and tension lines",Yb(i,"galvanizedNet",e=>{e.fragmentShader=`
    float meshWire(float coord,float width){
      float f=max(.001,fwidth(coord)*.57);
      float val=1.-smoothstep(max(width-f,0.),width+f,abs(fract(coord+.5)-.5));
      val*=min(1.,width*1.75/f);
      return mix(val,width*2.,smoothstep(.36,1.03,f));
    }
    `+e.fragmentShader.replace("#include <map_fragment>",`
     vec2 a=localUV;
     float x=meshWire(a.x*6.59,.014);
     float y=meshWire(a.y*11.605,.023);
     float cable=meshWire((a.y-.22)*1.872,.0122);
     float tie=meshWire(a.x*.986,.005);
     float wire=1.-(1.-x)*(1.-y)*(1.-cable)*(1.-tie);
     diffuseColor=vec4(mix(vec3(.028,.032,.034),vec3(.131,.156,.179),.19+cable*.44+y*.15),wire*.912);
    `)}),i}function u8(i,e,t){let n=i.barrier(e,t);if(!n)return;let a=new Float32Array(i.memory.buffer,i.barrier_vertices(),n*12),r=new St,s=new Hn(a.slice(),12);for(let[c,l,d]of[["position",3,0],["normal",3,3],["uv",2,6],["details",4,8]])r.setAttribute(c,new Qt(s,l,d));let o=new Uint16Array((n>>2)*6);for(let c=0,l=0;c<n;c+=4)o[l++]=c,o[l++]=c+1,o[l++]=c+2,o[l++]=c,o[l++]=c+2,o[l++]=c+3;return r.setIndex(new ut(o,1)),r}async function Zb(i,e){let t=h8(await Es()),n=f8(),a=new DataView(Er.buffer,Er.byteOffset,Er.byteLength),r=[];for(let s=0;s<Er.byteLength;){let o=a.getUint32(s,!0);s+=4,new Float32Array(e.memory.buffer,e.guide_input(),o*12).set(new Float32Array(Er.buffer,Er.byteOffset+s,o*12)),s+=o*48;let c=r.length,l=[0,1,2].map(f=>{let h=u8(e,o,f);return h?Fn(i,h,f===2?n:t,f===0,f!==2,["Barrier ","Far rail ","Mesh "][f]+c):null}),d=l[0].geometry.boundingSphere;r.push({parts:l,scope:d})}return(s,o,c)=>{for(let{parts:l,scope:d}of r){let f=d.center.distanceTo(s.position)-d.radius,h=f<(c?112:42);l[0].visible=h,l[1].visible=!h&&f<(c?641:405),l[2]&&(l[2].visible=f<(c?242:134))}}}var Qb=`
float inkline(float d,float width,float aa){
 return (1.-smoothstep(max(0.,width-aa),width+aa,abs(d)))*min(1.,2.*width/aa);
}
float filletRamp(float t,float a,float b){
 float q=clamp((t-a)/(b-a),0.,1.);
 return q+.36*q*(1.-q)*(2.*q-1.);
}
vec3 serviceLane(float t,float x,float hr,float edge,vec2 aa,float grit,out float amount){
 // Paint run measured on the PDOK orthophoto. The outer side fans out into the garage boxes.
 float entry=filletRamp(t,-272.3,-154.1);
 float narrow=filletRamp(t,-154.1,-111.);
 float split=filletRamp(t,-154.1,-103.2);
 float bypass=filletRamp(t,229.,298.);
 float merge=filletRamp(t,298.,350.);
 float taper=filletRamp(t,361.,443.);
 float inside=1.34+11.148*entry-3.4*narrow+1.053*bypass-3.58*merge-2.05*taper;
 float outside=inside+4.969+.49*split-.82*bypass+.41*merge+1.223*filletRamp(t,51.,113.)*(1.-filletRamp(t,130.,149.));
 float wall=inside-1.263;
 float start=filletRamp(t,-281.,-261.);
 float exit=filletRamp(t,293.,340.);
 float laneFront=mix(hr-1.,wall,1.-exit);
 float stop=1.-smoothstep(436.,446.,t);
 float shopFront=smoothstep(-84.,-59.,t)*(1.-smoothstep(177.,217.,t));
 float apronEdge=max(outside+.686,22.7*shopFront);
 float wet=smoothstep(inside-1.36,inside-.91,x)*(1.-smoothstep(outside+.42,outside+.89,x));
 amount=start*stop*(1.-smoothstep(apronEdge-.17,apronEdge+.09,x));
 amount*=smoothstep(min(hr+.035,laneFront)-.26,min(hr+.035,laneFront)+.11,x);
 // White border of the transit lane and pit speed limit line.
 float white=max(inkline(x-inside,.091,aa.y),inkline(x-outside,.087,aa.y));
 float parallel=inkline(x-inside-.231,.053,aa.y)*smoothstep(-143.,-104.,t)*(1.-smoothstep(187.,203.,t));
 float speed=max(inkline(t+129.1,.118,aa.x),inkline(t-129.63,.092,aa.x));
 white=max(white,max(parallel,speed*wet));
 float worn=exp(-3.9*pow(abs(abs(x-(inside+outside)*.5)-.91),2.));
 float bayTint=step(.65,x-outside)*shopFront;
 vec3 tar=mix(vec3(.097,.104,.109),vec3(.087,.126,.156),bayTint);
 tar*=1.-worn*.268*wet;
 float limit=smoothstep(-81.,-70.,t)*(1.-smoothstep(150.,167.,t));
 float red=inkline(x-outside-.302,.204,aa.y)*limit;
 // F1 configuration of the pit exit. The clock is substantially upstream
 // from the ordinary track-day speed line. Extend only the relevant lane paint.
 float before=smoothstep(-75.,-69.,t)*(1.-smoothstep(126.6,129.6,t));
 float trackpad=max(.0,step(outside+.427,x)-step(21.633,x))*before;
 float oil=exp(-2.17*abs(x-17.859+.134*sin(t*1.671)));
 float kernel=clamp(1.+.719*grit+.091*sin(t*.763+x*13.)*sin(t*3.166),.481,1.32);
 vec3 pad=vec3(.215,.21,.207)*kernel*(1.-.387*oil-.161*exp(-2.*abs(19.251-x)));
 tar=mix(tar,pad,trackpad);
 float deck=inkline(x-outside-.277,.371,aa.y+.002);

 float vdeck=1.-clamp((x-outside+.097)/.736,0.,1.);
 vec3 band=lettering(6.,vec2((t+45.52)/4.96,vdeck));
 tar=mix(tar,band*.877+vec3(.042),deck*before);
 white=max(white,inkline(t-129.81,.123,aa.x)*wet);
 float drain=inkline(x-19.38,.097,aa.y)*before;
 float grille=smoothstep(.188,.232,fract(t*22.71))*(1.-smoothstep(.015,.045,aa.x));
 tar=mix(tar,vec3(.113-.084*grille),drain);
 float atExit=smoothstep(243.39,253.16,t)*(1.-smoothstep(318.,328.,t));
 float diverge=filletRamp(t,251.,289.);
 float paintEdge=hr+.49+2.7*diverge;
 float run=step(hr-.16,x)*(1.-smoothstep(paintEdge-.07,paintEdge+.049,x))*atExit;
 float edgeLine=inkline(x-hr-.046,.102,aa.y+.003);
 float hatch=smoothstep(.383,.611,fract((t-.231*x)*.444))*(1.-smoothstep(.36,.798,aa.x));
 float layers=.334+.365*grit+.38*clamp(sin(t*38.1+x*19.)*sin(t*9.5-x*29.4),-.42,.42);
 vec3 grass=mix(vec3(.018,.183,.076),vec3(.411,.469,.387),hatch*clamp(.57*layers,0.,.625));
 tar=mix(tar,grass*kernel,run);
 white=max(white,run*edgeLine);
 amount=max(amount,run);
 // Slender white return-lane line, widening into orange apex blocks.
 float blend=smoothstep(281.,288.,t)*(1.-smoothstep(310.,317.,t));
 float blocks=inkline(x-hr-.267,.261,aa.y)*blend;
 tar=mix(tar,mix(vec3(.68,.67,.61),vec3(.918,.18,.019),smoothstep(.441,.497,fract((t-.17)*.279))),blocks);
 // Box outlines, short centre alignment bars and anti-slip crew marks.
 float i=(t+45.75-step(112.045,t)*6.31)/5.64;
 float v=fract(i);
 float bay=step(0.,i)*(1.-step(34.,i))*(1.-step(112.045,t)*step(t,118.355));
 float pair=mod(floor(i),3.);
 float duty=step(1.5,pair);
 float u=(v-.5)*5.64;
 float across=inkline(abs(x-17.6)-1.472,.076,aa.y)*step(abs(u),2.632);
 float back=inkline(u-2.631,.064,aa.x)*step(abs(x-17.6),1.478);
 float tag=inkline(x-17.6,.075,aa.y)*step(abs(u+.68),.62);
 float gold=bay*duty*max(max(across,back),tag);
 white=max(white,inkline(u+2.71,.043,aa.x)*bay*step(abs(x-20.61),1.52));
 // Checkered control stripe across the fast lane.
 float timing=inkline(t+55.74,.417,aa.x)*wet;
 float checker=mod(floor((t+55.74)/.209)+floor(x/.209),2.);
 tar=mix(tar,mix(vec3(.711),vec3(.028),checker),timing*(1.-smoothstep(.09,.33,aa.x)));
 tar=mix(tar,vec3(.739,.762,.706),white*.943);
 tar=mix(tar,vec3(.701,.027,.012),red*(1.-before));
 tar=mix(tar,vec3(.865,.658,.085),gold);
 tar*=.958+.648*grit;
 return tar;
}
`,$b=`
 vec2 filterArea=max(fwidth(localGround.xy)*.61,vec2(.002));
 if(localGround.z>.965 && localGround.y>4.4 && localGround.y<24. && localGround.x>-284. && localGround.x<450.){
    float amount;
    vec3 color=serviceLane(localGround.x,localGround.y,localGround.w,dEdge,filterArea,tram.g-.5,amount);
    tint=mix(tint,color,amount);
    sealed=mix(sealed,1.,amount);
    detail=mix(detail,tram.rb-tram.gg,amount);
 }
`,eg=`
 vec2 origin=xz-vec2(408.710152,796.777508);
 vec2 yard=vec2(dot(origin,vec2(.3917852,-.9200567)),dot(origin,vec2(.9200567,.3917852)));
 vec2 deltaY=max(.641*fwidth(yard),vec2(.0023));
 if(yard.x> -48.1 && yard.x<180.28 && yard.y>37.86 && yard.y<98.4){
  float s=yard.x,x=yard.y;
  float low=max(-47.,x-95.);
  float high=min(96.,max(69.1,112.3-.507*s));
  float clear=smoothstep(low,low+1.,s)*(1.-smoothstep(high-1.,high,x))*smoothstep(38.,42.,x);
  float stall=mod(s+45.75,5.64);
  float strip=inkline(stall-2.812,.041,deltaY.x)*step(s,124.9)*step(x,64.54);
  float path=max(inkline(x-64.53,.055,deltaY.y),inkline(x-44.792,.069,deltaY.y));
  float div=inkline(s-55.298,.59,deltaY.x)*step(64.55,x);
  float divider=inkline(s-55.298,.185,deltaY.x)*step(61.,x);
  float slope=step(141.14,s)*step(s,177.3);
  float crossway=inkline(x-59.23,1.823,deltaY.y)*slope;
  float hatch=step(136.67,s)*step(s,156.42)*inkline(x-59.23,1.63,deltaY.y);
  float bars=inkline(fract(s*.804)-.5,.205,.804*deltaY.x)*hatch;
  float paint=clamp(max(max(max(path,strip),divider),bars),.0,1.);
  float scar=1.-smoothstep(.03,.115,abs(abs(x-68.551)-.82));
  vec3 tarmac=vec3(.094,.096,.103)*clamp(.907+(tram.g-.5)*.983+.133*moisture,.32,1.47);
  tarmac*=1.-.241*scar;
  tarmac=mix(tarmac,vec3(.351,.023,.028),crossway*.82);
  tarmac=mix(tarmac,vec3(.579,.583,.565)*(tram.g+.519),.832*paint);
  float grate=(1.-smoothstep(.092,.14,abs(x-63.981)))*step(s,120.36);
  float slots=step(.476,fract(s*15.01))*(1.-smoothstep(.002,.039,deltaY.x));
  tarmac=mix(tarmac,vec3(.048-.036*slots),grate);
  // Short ambient contacts under the transporters remain visible from high cameras.
  float fleet=mod(s+34.607,17.014)-8.507;
  float swap=step(19.,s)*step(s,27.);
  float shadows=exp(-.245*fleet*fleet)*smoothstep(45.58,48.,x)*(1.-smoothstep(58.43,64.,x))*step(-31.,s)*step(s,101.);
  tarmac*=1.-.511*shadows;
  tint=mix(tint,tarmac,clear);
  sealed=mix(sealed,1.,clear);
 }
`;var tg=globalThis.__buffers.get("env/land.bin");var ng="./assets/env/heath.webp?v=f0aaef003e4f02";var ig="./assets/env/reserve.webp?v=0bce50c1156cf3";var ag="./assets/env/surface.webp?v=66ad139567c73f";var rg="./assets/env/grass.webp?v=3fc33b79e24759";var sg="./assets/env/aggregate.webp?v=6bbfbf245d11d2";var og="./assets/env/beach.webp?v=990a1511cad314";var cg=`varying float xyzShore; varying vec3 fieldXZ; varying vec4 localGround;
`,p8=`
 vec2 xz=fieldXZ.xy;
 vec3 land=texture2D(cover,xz/1600.).rgb;
 vec3 heath=texture2D(ecology,xz/1600.).rgb;
 float depth=length(vViewPosition);
 float dEdge=fieldXZ.z;
 float loose=1.-smoothstep(24.,83.,dEdge);
 vec3 grain=texture2D(roughSoil,xz*.286).rgb;
 vec3 rock=texture2D(shingle,xz*.347).rgb;
 vec3 herb=texture2D(thatch,xz*.2651).rgb;
 vec3 tram=texture2D(paving,xz*.274).rgb;
 float moisture=texture2D(thatch,xz.yx*vec2(.032,.043)).g-.5;
 float bank=mix(land.b,.53,.318*loose);
 float shore=1.-smoothstep(.032,.144,land.b);
 float edgeLife=smoothstep(.091,.798,land.r+.446*(herb.g-.5));
 float lineMask=1.-smoothstep(.41,2.19,dEdge);
 float pasture=mix(edgeLife,smoothstep(.29,.419,land.r+.172*(herb.g-.5)+.068*moisture),lineMask);
 pasture*=smoothstep(.115,.197,dEdge+(.5-herb.g)*.11);
 float beach=smoothstep(.22,.82,land.g+.37*(rock.g-.5))*(1.-pasture);
 beach*=smoothstep(.114,.674,dEdge+.031);
 float sealed=max(0.,1.-pasture-beach);
 float mixThick=smoothstep(.16,.87,heath.g+moisture*.46+(herb.g-.5)*.24);
 vec3 turf=mix(vec3(.219,.147,.059),vec3(.062,.085,.025),mixThick);
 vec3 cut=mix(vec3(.112,.134,.027),vec3(.046,.104,.017),mixThick);
 float nearField=1.-smoothstep(3.,16.,dEdge+8.*moisture);
 turf=mix(turf,cut,nearField*.76+loose*.139);
 turf*=clamp(1.+1.13*(heath.b-.47),.629,1.275);
 turf*=mix(.436,1.04,heath.r);
 vec3 sand=mix(vec3(.472,.387,.285),vec3(.383,.319,.245),loose);
 vec3 asphalt=mix(vec3(.128,.128,.122),vec3(.117,.118,.116),loose);
 vec3 tint=turf*pasture+sand*beach+asphalt*sealed;
 vec3 granular=mix(grain,rock,loose)*beach+herb*pasture+tram*sealed;
 tint*=clamp(.952+.972*(granular.g-.5)+moisture*.29,.45,1.54);
 tint*=clamp(.954+1.38*(bank-.47),.29,1.56);
 vec2 detail=(granular.rb-granular.gg)*1.6;
 // The ponds in the dunes are mapped using their Kadaster boundaries.
 vec2 ripple=(texture2D(roughSoil,xz*vec2(.076,.193)).rb-.5)*.32;
 detail=mix(detail,ripple,shore)*(1.-smoothstep(62.,175.,depth));
 tint=mix(tint,vec3(.016,.046,.049),shore);
 // Survey colours remain visible through the distance transition, including tracks and intrusions in the dunes.
 vec3 coverRGB=texture2D(photo,xz/1600.).rgb;
 float amountFar=smoothstep(18.,166.,depth);
 float replace=mix(.067,.782,amountFar)*smoothstep(5.64,46.,dEdge);
 replace*=1.-shore;
 float gloss=dot(coverRGB,vec3(.23,.644,.126));
 vec3 earthTint=clamp(coverRGB*vec3(.907,.882,.856),vec3(.007),vec3(.46,.423,.362));
 tint=mix(tint,earthTint*(.743+.289*heath.r),replace);
 tint*=1.+(heath.b-.494)*amountFar*.536;
 // Short mown grass, dry stems on the cut edge, a thin hard shoulder and aggregate at its feet.
 float bare=exp(-15.*abs(dEdge-.183-.062*(herb.g-.5)));
 tint=mix(tint,vec3(.161,.121,.063)*(.25+herb.g*1.22),pasture*bare*.689);
 tint*=1.-.164*exp(-8.*abs(dEdge-.124));
 ${eg}
 ${$b}
 // Curved painted runoff on the outside of Tarzanbocht. The surface
 // follows survey elevation, so the lettering also follows the camber.
 if(localGround.x>246. && localGround.x<317. && localGround.y< -6.48 && localGround.y> -37.){
    float s=localGround.x;float v=-localGround.y-localGround.w;
    float e=max(.014,.63*fwidth(v)),aa=max(.012,.63*fwidth(s));
    float u=s-251.11+.39*sin(1.14*v)+.51*smoothstep(1.,4.,v);
    float span=4.01+1.08*cos(s*.147)+.344*smoothstep(19.,42.,u);
    float cut=smoothstep(-aa,aa,u)*(1.-smoothstep(43.-aa,43.+aa,u));
    float rough=clamp(.954+.898*(tram.g-.5)+.213*moisture,.43,1.24);
    float field=smoothstep(.093-e,.093+e,v)*(1.-smoothstep(span-e,span+e,v));
    vec2 desk=vec2(u/43.,1.-v/span);
    vec3 paint=lettering(17.,desk);
    float yellow=dot(paint,vec3(.107,.593,.31));
    vec3 edgeColor=mix(vec3(.078,.266,.057),vec3(.31,.591,.066),smoothstep(.1,.23,yellow));
    float imprint=max(smoothstep(.33,.624,paint.r),smoothstep(.12,.259,paint.b));
    vec3 poster=mix(edgeColor,paint,imprint);
    float rubber=exp(-1.83*abs(v-.658-1.124*sin(s*.092+6.25)))*.291;
    float mat=field*cut;
    tint=mix(tint,poster*rough*(1.-rubber),mat);
    sealed=max(sealed,mat);
    // Farther lettering remains rough over coloured aggregate.
    float start=279.86+v*.392,stop=294.935+v*.403;
    float mask=smoothstep(start-aa,start+aa,s)*(1.-smoothstep(stop-aa,stop+aa,s));
    float floorInk=smoothstep(4.23-e,4.23+e,v)*(1.-smoothstep(23.2-e,23.2+e,v));
    vec2 q=vec2(1.-(v-4.43)/18.571,1.-(s-start)/(stop-start));
    vec3 ink=lettering(1.,vec2(q.x,.248+q.y*.53));
    vec3 green=vec3(.293,.556,.013);
    vec3 red=mix(green,ink,smoothstep(.29,.53,max(ink.r,ink.b))*smoothstep(.111,.39,q.x));
    tint=mix(tint,red*(.78+.357*rock.g)*rough,floorInk*mask);
 }
 float outer=max(abs(xz.x-800.),abs(xz.y-800.));
 float fadeOut=smoothstep(654.,798.,outer);
 vec3 beyond=district(xz);
 float beachDistance=xyzShore;
 beyond=mix(beyond,vec3(.51,.452,.335),.755*(1.-smoothstep(24.,116.,beachDistance)));
 tint=mix(tint,beyond,fadeOut);
 diffuseColor.rgb=tint;
`;function m8(i,e,t,n,a,r,s,o,c){let l=new xn({color:16777215});return l.name="Zandvoort field, dunes and gravel",l.userData.road=!0,l.customProgramCacheKey=()=>"dune",l.onBeforeCompile=d=>{Object.assign(d.uniforms,{fascia:{value:c},photo:{value:o},ortho:{value:s},cover:{value:i},ecology:{value:r},thatch:{value:e},shingle:{value:t},roughSoil:{value:n},paving:{value:a}}),d.vertexShader=cg+`attribute float shoreDist;attribute float margin;attribute vec4 laneStation;
`+d.vertexShader.replace("#include <begin_vertex>",`#include <begin_vertex>
xyzShore=shoreDist;fieldXZ=vec3(position.xz,margin);localGround=laneStation;`),d.fragmentShader=cg+Rs+Qb+`uniform sampler2D photo,ortho,cover,ecology,thatch,shingle,roughSoil,paving;
`+Ff+d.fragmentShader.replace("#include <map_fragment>",p8).replace("#include <roughnessmap_fragment>","float roughnessFactor=mix(.936-.156*sealed,.181,shore);").replace("#include <normal_fragment_maps>",`
     vec3 rippleN=mat3(viewMatrix)*vec3(detail.x,0.,detail.y);
     normal=normalize(normal+rippleN);
    `)},l}async function lg(i,e,t){let n=m8(...await Promise.all([jt(ag,!1,4),jt(rg),jt(sg),jt(og),e,jt(ng,!1,4),t,jt(ig,!1,3,!0),Es()]));await Wl(tg,16,(a,r,s,o)=>{let c=new Float32Array(r),l=new Float32Array(r),d=a.attributes.position.array,f=new Float32Array(r*4),h=new Uint16Array(s.buffer,s.byteOffset,r*8);for(let p=0;p<r;p++)l[p]=Lf(d[p*3],d[p*3+2]),l[p]<58&&(d[p*3+1]=Df(d[p*3],d[p*3+1],d[p*3+2])),c[p]=s[16*p+9]/4,f[p*4]=h[p*8+5]/64-400,f[p*4+1]=(h[p*8+6]-32768)/256,f[p*4+2]=s[p*16+14]/255,f[p*4+3]=s[p*16+15]/24;a.setAttribute("shoreDist",new ut(l,1)),a.setAttribute("laneStation",new ut(f,4)),a.setAttribute("margin",new ut(c,1)),Fn(i,a,n,!1,!0,"Dunes "+o)})}var dg="./assets/env/track.webp?v=29dd8d7e99517f";var hg="./assets/env/access.webp?v=90732b978c945d";var fg="./assets/env/lineage.webp?v=30652de4d55e07";var ug=`
 varying vec2 lane;
 varying vec4 course;
 varying vec3 border;
`,b8=`
 uniform sampler2D chips, binder, deposits;
 uniform vec2 lap;
 float secHash(vec2 x){
   vec3 q=fract(vec3(x.xyx)*vec3(.1031,.1030,.0973));
   q+=dot(q,q.yzx+33.33);
   return fract((q.x+q.y)*q.z);
 }
 float stripe(float x,float w,float aa){
   return 1.-smoothstep(max(w-aa,0.),w+aa,abs(x));
 }
 float stain(float x){return exp(-x*x);}
 float boxPaint(vec2 p,vec2 edge,vec2 aa){
   return stripe(p.x,edge.x,aa.x)*stripe(p.y,edge.y,aa.y);
 }
 vec3 markings(vec2 p,vec2 aa,float wear){
   // p.y is centred at the start stripe. Control line is upstream by the measured offset.
   float white=stripe(p.y,.103,aa.y);
   float checker=0.;
   float gold=0.;
   if(p.y<1. && p.y>-340.){
     vec2 t=vec2(p.x,p.y-lap.y);
     float box=stripe(t.y,.417,aa.y);
     vec2 cell=floor(t/.209);
     float check=mix(mod(cell.x+cell.y,2.),.42,smoothstep(.056,.31,max(aa.x,aa.y)));
     white=max(white,box*(1.-check));
     checker=box*check;
     float i=clamp(floor((-p.y+1.47)/8.),0.,39.);
     float side=mod(i,2.)*2.-1.;
     vec2 q=vec2(p.x+.325-side*2.915,p.y+2.53+8.*i);
     float front=boxPaint(q,vec2(1.46,.077),aa);
     float tab=boxPaint(vec2(abs(q.x)-1.397,q.y+1.674),vec2(.064,1.68),aa);
     white=max(white,max(front,tab*.89));
     gold=boxPaint(vec2(q.x+side*1.953,q.y+.363),vec2(1.78,.062),aa);
   }
   // DRS and light panel crossing lines.
   float loopmark=max(stripe(p.y-166.6,.043,aa.y),stripe(p.y-1425.3,.041,aa.y));
   loopmark=max(loopmark,stripe(p.y+lap.x-2877.3,.041,aa.y));
   float drs=max(stripe(p.y+lap.x-2570.,.109,aa.y),stripe(p.y+lap.x-3560.8,.109,aa.y));
   white=max(white,drs*.982);
   return vec3(max(white,loopmark*.55),checker,gold)*wear;
 }
`,g8=`
 vec2 p=lane;
 float x=p.x,s=p.y;
 if(s>lap.x*.5)p.y-=lap.x;
 vec2 aa=max(fwidth(lane)*.578,vec2(.0015));
 float range=length(vViewPosition);
 float close=1.-smoothstep(32.,119.,range);
 // 2.55 m scanned tile plus a second, larger aggregate scale running across the first.
 vec2 tex=vec2(x*.39,s*(1663./lap.x));
 vec3 top=texture2D(chips,tex).rgb;
 vec3 stone=texture2D(binder,vec2(s*(711./lap.x),-x*.164)).rgb;
 float tide=texture2D(binder,vec2(x*.22,s*(47./lap.x))).g-.5;
 float speck=top.g-.5,grit=stone.g-.5;
 vec2 grain=(top.rb-top.gg)*1.16+(stone.rb-stone.gg).yx*vec2(.44,-.44);
 float chipsV=clamp(.983+speck*.92+grit*.48+tide*.35,.46,1.58);
 float worn=clamp(.941+speck*.27+grit*.14+tide*.22,0.,1.);
 float edge=course.x-abs(x);
 vec3 pigment=vec3(.085,.086,.089);
 float finish=.774;
 if(isCurb){
   float t=border.x;
   float cm=(t-.5)*border.y;
   float phase=fract((s+1.685)/4.72);
   float da=clamp(aa.y/4.72+.0007,.0001,.22);
   float orange=stripe(phase-.5,.246,da);
   orange=mix(orange,.5,smoothstep(.42,2.38,aa.y));
   float saw=abs(fract(phase*2.+.5)-.5)*2.36;
   float joint=stripe(saw,.011,aa.y);
   float ridges=stripe(fract(s*2.54)-.5,.077,aa.y*2.54)*(1.-smoothstep(.04,.334,aa.y));
   float used=smoothstep(.31,.87,1.-t)*(.15+.27*abs(sin(s*.362+6.*cm))+grit*.5);
   float defect=smoothstep(.22,.43,speck+grit*.52);
   pigment=mix(vec3(.73,.738,.69),vec3(.93,.221,.009),orange);
   pigment=mix(pigment,vec3(.15,.147,.143),clamp(.08+used+defect,.0,1.));
   pigment*=1.-.34*joint-.077*ridges;
   pigment*=.91+.17*worn;
   finish=.657;
 }else{
   // Each of eight rows is a continuous piece of one lap. Sixteen-pixel
   // overlaps preserve anisotropy and gradients across atlas boundaries.
   float strip=fract(s/lap.x)*8.;
   vec2 local=vec2((fract(strip)*4064.+16.)/4096.,(floor(strip)*192.+96.+80.*x/course.x)/1536.);
   vec2 footprint=vec2(s*(32512./(4096.*lap.x)),80.*x/course.x/1536.);
   float mapped=textureGrad(deposits,local,dFdx(footprint),dFdy(footprint)).g-.5;
   mapped*=1.-.42*smoothstep(80.,292.,range);
   float laneError=x-course.y;
   float flex=sin(.0471*s+.97)+.37*sin(.1217*s);
   float brake=course.z;
   float corner=clamp(68.*abs(course.w),0.,1.);
   // Polished line, individual tyre paths and the occasional lock-up.
   float line=stain((laneError+.18*flex)*.43);
   float twins=stain((abs(laneError+.19*flex)-.91)*2.39);
   float heat=line*(.076+.139*brake+.132*corner)+twins*(.047+.095*brake+.049*corner);
   float skids=0.;
   for(int k=0;k<4;k++){
     float j=float(k);
     float cycle=(s+9.6*j)/(45.71-3.1*j);
     float random=secHash(vec2(floor(cycle),j+4.671));
     float fade=smoothstep(.02,.35,fract(cycle))*(1.-smoothstep(.61,.99,fract(cycle)));
     float delta=laneError+3.95*(random-.49)+.39*sin(s*.055+j*2.)+(.83-1.66*random)*fract(cycle);
     float skid=stripe(abs(delta)-.851,.089+random*.044,aa.x+.039);
     float centre=stripe(abs(delta)-.851,.019,aa.x+.014);
     skids+=skid*(1.-.39*centre)*fade*(.05+.29*brake+.139*corner)*(.38+random);
   }
   // Braking rubber extends around the wide first turn. Laid-down
   // arcs differ from the short dark skid pair produced by each lock-up.
   float first=smoothstep(161.,214.,s)*(1.-smoothstep(334.,395.,s));
   if(first>.0001){
     float mainLine=-4.74+9.065*smoothstep(257.,306.,s)-8.296*smoothstep(310.,366.,s);
     float arc=(s-270.)*.131;
     for(int k=0;k<8;k++){
       float j=float(k);
       float l=mainLine-.94+mod(j,4.)*1.03+sin(1.79*j)*.562+.433*cos(arc+.931*j);
       float v=abs(x-l)-.816;
       float m=stripe(v,.105,.053+aa.x);
       float change=.049+.116*smoothstep(.03,.872,sin(.122*s+.733*j));
       skids+=first*(m*.638+.277*stain(v*3.82))*change;
     }
     heat+=first*(.093*stain(.384*(x-mainLine))+.019);
   }
   float rubber=min(.673,heat+skids*(.832+speck*.621));
   // Slightly different ages of asphalt, transverse patches, cold joints, and loose rubber near the margins.
   float batch=floor((s+57.)/109.);
   float batchTint=secHash(vec2(batch,10.))*.101+.916;
   float seam=stripe(fract((s+57.)/109.+.5)-.5,.00027,aa.y/109.);
   float belt=stripe(fract((x+tide*.01+1.78)/3.41)-.5,.0035,(aa.x+.016)/3.41);
   float scatter=(1.-smoothstep(.22,2.71,edge))*smoothstep(1.55,3.66,abs(laneError))*(.29+.71*corner);
   float ball=step(.945,secHash(floor(lane*49.7)))*(1.-smoothstep(.003,.023,max(aa.x,aa.y)));
   float marbles=(ball*.54+max(0.,-speck)*.87)*scatter;
   pigment=(pigment+.018*grit+.018*tide)*batchTint*(1.-.186*seam-.067*belt-rubber-marbles);
   pigment*=clamp(1.+mapped*.925,.583,1.29);
   finish-=.167*heat+.081*corner*line-.234*mapped;
   float edgePaint=stripe(edge,.076,aa.x+.002);
   if(x>0. && p.y>-275. && p.y<449.){
     // Dashed convergence line on the straight and the tapered return lane past Tarzanbocht.
     float join=smoothstep(-275.,-264.,p.y)*(1.-smoothstep(-211.,-202.,p.y));
     float split=smoothstep(369.,377.,p.y)*(1.-smoothstep(427.,439.,p.y));
     float t=(p.y+270.)/3.33;
     float broken=1.-smoothstep(.229,.279,abs(fract(t)-.5));
     float returnDash=stripe(x-6.34+.031*(p.y-367.),.078,aa.x+.002)*split*broken;
     float guide=stripe(x-1.34-.0942*(p.y+272.3),.085,aa.x+.002)*join*broken;
     edgePaint=max(edgePaint,max(guide,returnDash));
   }
   vec3 paint=markings(p,aa,worn);
   float fade=1.-.58*smoothstep(.32,.41,abs(speck)+grit*.41);
   float ink=max(paint.r,edgePaint*.994*worn)*fade;
   pigment=mix(pigment,vec3(.787,.805,.773),ink);
   pigment=mix(pigment,vec3(.017,.018,.021),paint.g);
   pigment=mix(pigment,vec3(.841,.611,.103),paint.b*.89);
   finish=mix(finish,.591,ink);
   grain*=1.-.46*ink;
 }
 diffuseColor.rgb=pigment*mix(1.,chipsV,.62+.38*close);
`;function pg(i,e,t,n){let a=new xn({color:16777215});return a.name=n?"Profiled orange and white kerbs":"Rubber, aggregate and paint",a.userData.road=!0,a.customProgramCacheKey=()=>n?"curb":"circuit",a.onBeforeCompile=r=>{Object.assign(r.uniforms,{chips:{value:i},binder:{value:e},deposits:{value:t},lap:{value:new Be(Sn,Am)}}),r.vertexShader=ug+`attribute vec4 visit; attribute vec3 kerb;
`+r.vertexShader.replace("#include <begin_vertex>",`#include <begin_vertex>
lane=uv;course=visit;border=kerb;`),r.fragmentShader=ug+b8+"const bool isCurb="+n+`;
`+r.fragmentShader.replace("#include <map_fragment>",g8).replace("#include <roughnessmap_fragment>","float roughnessFactor=clamp(finish+.094*speck,.365,.947);").replace("#include <normal_fragment_maps>",`
         vec2 dx=dFdx(lane),dy=dFdy(lane);
         vec3 across=normalize((dFdy(vViewPosition)*dx.y-dFdx(vViewPosition)*dy.y)*sign(dx.x*dy.y-dx.y*dy.x));
         vec3 along=normalize(cross(normal,across));
         normal=normalize(normal+(across*grain.x+along*grain.y)*(.26+.42*close));`)},a}async function mg(i,e){let[t,n,a]=await Promise.all([jt(dg,!0,8),jt(hg,!0,6),jt(fg,!1,8)]),r=pg(t,n,a,!1),s=pg(t,n,a,!0);for(let o=0;o<32;o++)for(let c of[0,1,-1]){let l=e.build_sector(o,c);if(!l)continue;let d=129*(c?7:21),f=new St,h=new Hn(new Float32Array(e.memory.buffer,e.vertices(),d*15).slice(),15);for(let[p,b,g]of[["position",3,0],["normal",3,3],["uv",2,6],["visit",4,8],["kerb",3,12]])f.setAttribute(p,new Qt(h,b,g));f.setIndex(new ut(new Uint16Array(e.memory.buffer,e.indices(),l).slice(),1)),Fn(i,f,c?s:r,!1,!0,(c?"Kerbs ":"Asphalt ")+o)}return n}async function bg(i,e,t){let n=hb(),a=mg(i,e),[,r,s,o,c,l]=await Promise.all([lg(i,a,n),Zb(i,e),Kb(i,e,t),bb(i),n.then(f=>fb(i,f)),ob()]),d=cb(i,l);return(f,h,p,b,g,u,m)=>{d(b,p),r(f,h,p),s(f,h,p,b,g,u,m),o(f,h,p,b,g),c(f,p,b,g)}}var gg=globalThis.__buffers.get("engine.wasm");var Se=i=>document.getElementById(i);async function x8(){let i=(await WebAssembly.instantiate(gg)).instance.exports;new Float32Array(i.memory.buffer,i.track(),4096*13).set(Ai.flat()),Em(i);let e=Array.from({length:8},($,ne)=>new Float32Array(i.memory.buffer,i.states()+136*ne,34)),t=Array.from({length:8},($,ne)=>new Float32Array(i.memory.buffer,i.residue()+16*ne,4)),n=Array.from({length:8},($,ne)=>new Float32Array(i.memory.buffer,i.aero_data()+16*ne,4)),a=Array.from({length:8},($,ne)=>new Float32Array(i.memory.buffer,i.drive_data()+96*ne,24));if(vn.length!==i.catalogue_len())throw Error("Game catalogue mismatch");let r=Array.from({length:8},($,ne)=>new Float32Array(i.memory.buffer,i.power_data()+32*ne,8)),s=new Ol({canvas:Se("scene"),antialias:!0,alpha:!0,powerPreference:"high-performance"}),o=new oa,c=new cn(53,1,.072,4720),l=new $t;o.add(l);let d=_m(),f=Wm(),h=(async()=>(i.reset(Sn),await bg(l,i,d)))(),p=qm(s,o,await f),b=Mm(s,d),g=r0(o),u=0,m=0,v=!0,M={},_=new URLSearchParams(location.search).has("review"),S=_&&!location.search.includes("stream"),w=!0,x=0,y="menu",A=!1,T=0,I=!1,k=0,E=0,L=0,F=0,z=performance.now(),U=!1,V,G=am(i),q=fm(i,e,a,vn),te=new Array(20).fill(!1),ie=0,Le=!1,K=0,ce=0,he=0,Ee=0,le=0,Te=!1,ht=!1,re=1,ze=0,it=0,Fe=0,nt=hm(i,{racing:()=>y==="race",before(){ve()},after(){w=!0,z=performance.now()},changed($,ne){$==="time"&&et(ne),$==="lamps"&&(fe.lights=ne-1),$==="audio"&&U!==ne&&se(),$==="angle"&&(T=ne),($==="render"||$==="quality")&&(re=1,v=Ce.quality!==2,pe()),w=!0}}),{prefs:Ce}=nt;v=Ce.quality!==2,_&&location.search.includes("quick")&&(Ce.quality=2,v=!1);let He=Se("map").getContext("2d"),fe=c0(()=>w=!0,$=>Y($),$=>nt.set("lamps",$+1));fe.lights=Ce.lamps-1;let et=($,ne=!1)=>{u=$,ne||(Ce.time=$);for(let qe of document.querySelectorAll(".clock"))qe.textContent=ys[u],qe.title=ys[u]+" \u2022 Switch to "+ys[(u+1)%ys.length]+" (T)";w=!0},Rt=()=>nt.set("time",(u+1)%ys.length),Ct=o0(()=>w=!0,()=>u,$=>et($,!0)),Gt=Se("roadLights"),Xt="";function B($){let ne=fe.lights+1,qe=$.amp.y>0?$.full?"high":"low":"idle",dt=ne+"-"+qe+"-"+$.fog;Xt!==dt&&(Xt=dt,Gt.dataset.mode=ne,Gt.dataset.on=qe,Gt.dataset.fog=$.fog,Gt.title=pr[ne]+(ne===0&&qe==="low"?" \xB7 Low beam":"")+($.fog?" \xB7 Fog lamps":"")+" \xB7 Switch to "+pr[(ne+1)%4]+" (L)",Gt.setAttribute("aria-label",Gt.title))}function Kt(){fe.lamp(),y==="race"&&q.announce(pr[fe.lights+1])}Gt.onclick=Kt,Se("nightView").onclick=Ct.enter,document.querySelectorAll(".clock").forEach($=>$.onclick=Rt),et(Ce.time);function vt(){nt.set("quality",(Ce.quality+1)%3)}Se("graphics").onclick=vt,vn.forEach(($,ne)=>{let qe=document.createElement("button"),dt=new Image,nn=document.createElement("span");qe.className="card",dt.src=Ql[ne],dt.alt="",nn.textContent=vn[ne][0],qe.append(dt,nn),qe.onclick=()=>Y(ne),Se("cars").append(qe)}),i.reset(Sn);let mt=await h,ue=wm(o),Dt=bm(s,l,p),Ge=pm(s,o,l),We=nb(o,Dt,Ge,()=>w=!0,S),{fleet:P}=We,R=ab(i,()=>x,Y,()=>y==="menu");S?await Promise.all(vn.map(($,ne)=>We.ready(ne))):await We.ready(0);let j=!1,ae=null,ee=[];function me(){i.use_mixed(+j),ee=Array.from({length:8},($,ne)=>i.grid_id(x,ne)),Se("mixed").textContent=j?"Mixed grid":x<8?"Film grid":"Road grid",Se("mixed").setAttribute("aria-pressed",String(j)),Se("mixed").title="Change grid \u2022 "+ee.map($=>vn[$][0]).join(" \xB7 ")}Se("mixed").onclick=()=>{j=!j,me()};function pe(){s.shadowMap.enabled=v,w=!0;let $=Math.min(v?1.55:1,(v?2250:1340)/Math.max(innerHeight,innerWidth),devicePixelRatio);s.setPixelRatio(Math.max(.26,$*Ce.render*.01*re)),s.setSize(innerWidth,innerHeight,!1),c.aspect=innerWidth/innerHeight,c.updateProjectionMatrix()}pe(),addEventListener("resize",pe);function Q(){b(o,c,m,v,y==="race"),We.finish(y==="race"||ae?ee:[x])}function Y($){w=!0,x=($+vn.length)%vn.length,We.focus(x),me(),R.selected(x);let[ne,qe,dt,nn,ti,at]=vn[x];Se("name").textContent=ne.toUpperCase(),Se("details").textContent=nn+"   \xB7   "+ti+"   \xB7   "+at,Se("spec").style.borderColor=dt,Array.from(Se("cars").children).forEach(($e,Jt)=>$e.setAttribute("aria-pressed",Jt===x)),Array.from(Se("cars").children).forEach(($e,Jt)=>$e.hidden=Jt>>2!==x>>2),Se("switch").title="Next group \xB7 "+["Racers","Classics","Modern","Tuners"][x>>2],i.reset(Sn),e[0][0]=-40,e[0][1]=-2.13,F=0,fe.commit(x)}function ge(){for(let at of P)at&&(at.root.visible=!1);if(Ct.open){let at=Jn(3830),$e=at.p;Ct.pose(c,at),m=p(u,$e,c,!1),Dt.update($e,u,v),g([],$e,F,m),ue([],m),mt(c,$e,v,m,F,"menu",0);return}let $=[];for(let at=0;at<8;at++){let $e=P[ee[at]];if(!$e)continue;let{root:Jt,body:Qi,wheels:Ci}=$e,Wt=e[at],Aa=a[at];if(Jt.visible=y==="race"||at===0,!Jt.visible)continue;$e.outfit&&$e.outfit(fe.wardrobe);let kr=Jn(Wt[0],Wt[1]);Jt.position.copy(kr.at(Wt[1],.003)),Jt.quaternion.copy(kr.quat),Jt.rotateY(-Wt[4]);let Ns=i.pitch_pivot($e.id);Qi.position.y=-Wt[11]+Ns*(1-Math.cos(Wt[10])),Qi.position.z=-Ns*Math.sin(Wt[10]),Qi.rotation.z=Wt[9],Qi.rotation.x=Wt[10],Ci.forEach(({wh:C,rotor:O,f:J,x:W,y:X},ye)=>{let Ae=[0,2,1,3][ye],xe=J<0?q.patches[at][16*Ae+9]:0,we=Wt[18+Ae]+Aa[12+Ae];C.rotation.y=-xe,C.rotation.z=i.inclination($e.id,Ae,Wt[9],we,xe,Aa[15]-Aa[14]),C.position.x=W+i.lateral_shift($e.id,Ae,Wt[9],we),C.position.y=X+Aa[12+Ae],O.rotation.x=-Wt[30+Ae]}),Jt.matrixWorldNeedsUpdate=!0,Jt.updateMatrixWorld(),$.push($e)}let ne=e[0],qe=Jn(ne[0],ne[1]),dt=qe.at(ne[1]);if(c.up.set(0,1,0),c.clearViewOffset(),fe.open)fe.pose(c,qe,x,c.aspect,ne[1]);else if(y==="menu"){let at=c.aspect<=1,$e=.66,Jt=at?9.8:9.35;c.fov=at?Math.min(99,40/c.aspect):Math.max(28,57/c.aspect),c.position.copy(qe.at(ne[1]+Math.sin($e)*Jt,1.52,Math.cos($e)*Jt)),c.lookAt(qe.at(ne[1],x===2?1.13:x===1?.9:.78)),c.setViewOffset(innerWidth,innerHeight,at?0:-innerWidth*.162,at?-innerHeight*.035:0,innerWidth,innerHeight)}else G.pose(c,ne,qe,x,T,ie,Ce,Le,K,P[x]);c.updateProjectionMatrix(),m=p(u,dt,c,y==="menu"),Dt.update(dt,u,v);let nn=y==="menu"?F:k;$.forEach((at,$e)=>{let Jt=c.position.distanceTo(at.root.position);if(at.root.visible=Jt<(v?350:240)&&(!e[$e][16]||k-e[$e][16]<3.38),!at.root.visible)return;let Qi=y==="menu"||$e===0&&v?0:Jt>(v?44:24)?2:Jt>(v?11.5:6.5)?1:0;if(at.lod(Qi),at.seat?.update){let Ci=y==="race",Wt=e[$e],Aa=r[$e]?.[0]||Ti[at.id-8].idle,kr=Ci?Aa:Ti[at.id-8].idle+(fe.demo===1?2400+920*Math.sin(5*nn):0);at.display&&($e===0||Jt<12)&&at.display(nn,Math.hypot(Wt[2],Wt[3]),Ci?Wt[15]:0,Wt[0],Ce.imperial),at.seat.update($e===0&&Ci&&T===6&&!Le,Ci?Wt[6]:0,Ci?Math.hypot(Wt[2],Wt[3]):0,kr,m)}at.driver.update(c,nn,m,e[$e],a[$e],y==="menu",fe.demo,Jt<90,$e===0?fe.lights:-1,y==="menu"?fe.expression:0,y==="menu"?fe.travel**2*(3-2*fe.travel):n[$e][0],y==="menu"?Jm(fe.wear):t[$e],$e===0&&Ce.fog),$e||B(at.driver)}),mt(c,dt,v,m,nn,y,E),v&&(g([],dt,nn,m),ue([],m)),Ge.update(qe,dt,ne[1],v,u,y==="menu",P);let ti=$.filter(at=>at.root.visible);g(ti,dt,nn,m),ue(ti,m)}function Re(){return i.rank()}function D(){let $=e[0];if(Se("pos").textContent="P"+Re()+" / 8",Se("time").textContent=Si(k),Se("center").textContent=E>0?Math.ceil(E):k<.72?"GO":"",q.update(Ce,x,k,A,Fe,ce),Se("nitrous").hidden=x>=4,document.querySelector('[data-k="ShiftLeft"]').hidden=x>=4,Se("shaft").hidden=x<8,x>=8){let[qe,dt,nn,ti,at]=r[0],$e=Ti[x-8];Se("shaft").textContent=Math.round(qe||$e.idle)+" rpm   \xB7   "+Math.round(dt)+" kW   \xB7   "+Math.round(nn)+" Nm",Se("split").hidden=!$e.nominalSplit,Se("split").textContent="Drive "+Math.round(at*100)+" / "+Math.round((1-at)*100)}else Se("split").hidden=!0;if(Se("tank").style.width=100*a[0][1]+"%",Se("nitrous").classList.toggle("active",a[0][2]>.05),Se("rpm").style.width=Math.min($[17]*100,100)+"%",Se("tyre").textContent="Tyres "+Math.round($[12])+"\xB0C   \xB7   "+Math.round(100*$[13])+"% load",Se("drive").style.background=A?"#f4601d":"#1b2636",!Ce.map)return;He.clearRect(0,0,530,455),He.beginPath();let ne=([qe,dt])=>[qe*.47-80,dt*.47-218];for(let qe=0;qe<4096;qe+=6)He.lineTo(...ne(Ai[qe]));He.closePath(),He.lineWidth=13,He.strokeStyle="#0c111b88",He.stroke(),He.lineWidth=6,He.strokeStyle="#fffe",He.stroke();for(let qe=7;qe>=0;qe--){let dt=Jn(e[qe][0]).p;He.fillStyle=qe?"#232a39":"#ff6216",He.beginPath(),He.arc(...ne([dt.x,dt.z]),qe?9:13,0,7),He.fill(),He.lineWidth=3,He.stroke()}}function Z(){Se("sound").innerHTML='<svg viewBox="0 0 24 24"><path d="M4 9h4l5-5v16l-5-5H4z"/><path d="'+(U?"M16 8q4 4 0 8m3-11q6 7 0 14":"M16 9l6 6m0-6-6 6")+'"/></svg>'}function se(){U=!U,Ce.audio=U,Z();try{U&&!V&&(V=tm()),U?V.ctx.resume().catch($):V?.mute()}catch{$()}function $(){U=Ce.audio=!1,Z(),nt.update(),q.announce("Audio unavailable")}}function de(){V?.update(U&&!I&&y==="race"&&!nt.open,Ce,ee,e,a,r,q.patches,T)}async function be($){if(!ae){if(R.open&&R.close(),ee.some(ne=>!P[ne])){let ne=ae=new AbortController,qe=Se("gridLoad");qe.hidden=!1;let dt=ti=>Se("gridProgress").textContent="Preparing grid   "+ti+" / 8";dt(0),Se("abortRace").textContent="Cancel";let nn=()=>{ne.abort(),ae=null,qe.hidden=!0,w=!0};Se("abortRace").onclick=nn;try{if(await We.prepare(ee,dt,ne.signal),ne.signal.aborted)return;ae=null,qe.hidden=!0}catch(ti){ne.signal.aborted||(console.warn(ti.message),Se("gridProgress").textContent="A car could not load. Try starting again.",Se("abortRace").textContent="Back to grid");return}}Ct.open&&Ct.leave(),fe.open&&fe.leave(),ve(),A=$,T=Ce.angle,G.reset(),ze=it=Fe=0,y="race",Se("fps").textContent="",document.activeElement.blur(),E=3,k=L=0,I=!1,i.distance_laps(Ce.laps,dm[Ce.strength]),i.reset(Sn),z=performance.now(),Se("menu").hidden=Se("overlay").hidden=!0,Se("hud").hidden=!1,D()}}function Me(){I=!1,Se("fps").textContent="",y="menu",ve(),re=1,v=Ce.quality!==2,pe(),Se("menu").hidden=!1,Se("overlay").hidden=Se("hud").hidden=!0,Y(x)}function Ne($=!1){if(I)return;I=!0,V?.mute(),Se("overlay").hidden=!1,Se("heading").textContent=$?"FINISH   /   P"+Re():y==="menu"?"CONTROLS":"PAUSED",ve(),Se("standings").hidden=y==="menu";let ne=y==="race"?q.board(ee,Ce.laps,$):"";Se("desc").innerHTML=$?vn[x][0]+"   \xB7   "+Si(e[0][16])+"<br>"+ne:y==="race"?"Lap "+Math.min(Ce.laps,q.score[0][0]+1)+" / "+Ce.laps+"   \xB7   "+Si(k):"WASD or arrows   \xB7   Steer, accelerate and brake<br>Q   Reverse   \xB7   E   Handbrake   \xB7   Shift   Boost<br>F   Recover   \xB7   Space   Auto driver<br>C   Camera   \xB7   Hold V   Look back<br>T   Time   \xB7   L   Lights   \xB7   M   Audio   \xB7   O   Settings<br>I   Inspect   \xB7   N   Sky   \xB7   D   Specifications<br>X   Grid type   \xB7   G   Graphics<br>R   Restart   \xB7   Esc   Pause<br><br>Controller   \xB7   Left stick to steer, triggers for throttle and brake, A to boost, B for handbrake, Y to change view, X to recover. Hold LB to reverse or RB to look back.",Se("rescue").hidden=Se("restartBtn").hidden=y==="menu"||$,Se("resume").textContent=$?"RACE AGAIN":y==="menu"?"CLOSE":"RESUME",Se("resume").onclick=()=>{I=!1,Se("overlay").hidden=!0,z=performance.now(),$&&be(A)},Se("return").hidden=y==="menu"}Se("help").onclick=()=>Ne(),Se("watch").onclick=()=>be(!0),Se("rescue").onclick=()=>{oe(),Se("resume").click()},Se("restartBtn").onclick=()=>be(A);function oe(){y!=="race"||e[0][16]||(i.recover_player(),G.reset(),A=!1,ve(),q.announce("Back on track"))}function Ze(){T=(T+1)%Po.length,q.announce(Po[T])}function Ie(){A=!A,ve(),q.announce(A?"Auto on":"Manual control")}function ve(){It=null,Rr(0);for(let $ in M)M[$]=0;ce=he=Ee=K=le=0,Te=Le=ht=!1,i.control_device(0,0),i.handbrake(0)}Se("start").onclick=()=>be(!1),Se("drive").onclick=Ie,Se("pause").onclick=()=>Ne(),Se("camera").onclick=Ze,Se("return").onclick=Me,Se("sound").onclick=se,Z(),Se("full").onclick=()=>document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen(),addEventListener("keydown",$=>{if($.repeat)return;let ne=$.code;if(ae){ne==="Escape"&&Se("abortRace").click();return}if(!(R.open||nt.open||$.altKey||$.ctrlKey||$.metaKey)){if(I||(M[ne]=1),y==="race"&&!I&&["KeyW","KeyS","KeyA","KeyD","KeyQ","KeyE","ArrowUp","ArrowDown","ArrowLeft","ArrowRight"].includes(ne)&&(A=!1),["Space","Enter","ArrowUp","ArrowDown","ArrowLeft","ArrowRight"].includes(ne)&&$.preventDefault(),I){if(ne==="KeyO"){nt.show();return}(ne==="Escape"||ne==="Enter")&&Se("resume").click();return}if(Ct.open){Ct.key(ne,$);return}if(ne==="KeyN"&&y==="menu"&&!fe.open){Ct.enter();return}if(ne==="KeyO"&&!fe.open){nt.show();return}if(ne==="KeyT"&&!$.repeat&&Rt(),ne==="KeyG"&&vt(),ne==="KeyL"&&!$.repeat&&Kt(),ne==="KeyM"&&se(),ne==="Enter"&&document.activeElement.tagName==="BUTTON"&&y==="menu"&&document.activeElement.matches(":focus-visible")){document.activeElement.click();return}if(fe.open){(ne==="ArrowLeft"||ne==="ArrowRight")&&Y(x+(ne==="ArrowLeft"?-1:1)),ne==="KeyH"&&fe.toggle(),ne==="Space"&&fe.effects(),(ne==="Escape"||ne==="KeyI")&&fe.leave(),ne.startsWith("Digit")&&document.querySelector('[data-view="'+(Number(ne.at(-1))-1)+'"]')?.click();return}y==="menu"?(ne==="KeyI"&&fe.enter(),ne==="KeyD"&&!$.ctrlKey&&!$.metaKey&&R.show(),ne==="KeyX"&&Se("mixed").click(),(ne==="ArrowLeft"||ne==="ArrowRight")&&Y(x+(ne==="ArrowLeft"?-1:1)),(ne==="Enter"||ne==="Space")&&be(ne==="Space")):((ne==="Escape"||ne==="KeyP")&&Ne(),ne==="KeyC"&&Ze(),ne==="KeyF"&&oe(),ne==="Space"&&Ie(),ne==="KeyR"&&be(A))}}),addEventListener("keyup",$=>M[$.code]=0),document.addEventListener("visibilitychange",()=>{document.hidden&&y==="race"&&!I&&Ne()}),addEventListener("blur",()=>{for(let $ in M)M[$]=0;y==="race"&&!I&&!nt.open&&Ne()});let Ke=Se("steerPad"),It=null,yn=0;function Rr($){let ne=Math.min(1,Math.max(-1,$));yn=Math.sign(ne)*Math.max(0,Math.abs(ne)-.05)/.95,Ke.style.setProperty("--thumb",(50+35*yn).toFixed(2)+"%"),Ke.setAttribute("aria-valuenow",Math.round(yn*100))}function Cr($){if($.pointerId!==It)return;let ne=Ke.getBoundingClientRect();Rr(($.clientX-ne.x-.5*ne.width)/(.4*ne.width)),yn!==0&&(A=!1)}Ke.onpointerdown=$=>{It!==null||y!=="race"||I||(It=$.pointerId,Ke.setPointerCapture($.pointerId),Cr($))},Ke.onpointermove=Cr,Ke.onpointerup=Ke.onlostpointercapture=Ke.onpointercancel=$=>{It===$.pointerId&&(It=null,Rr(0))};for(let $ of document.querySelectorAll("[data-k]"))$.onpointerdown=ne=>{$.setPointerCapture(ne.pointerId),M[$.dataset.k]=1,$.dataset.k!=="ShiftLeft"&&(A=!1)},$.onpointerup=$.onpointercancel=$.onlostpointercapture=()=>M[$.dataset.k]=0;Se("switch").onclick=()=>Y(((x>>2)+1)%4*4),Y(0);function Vo(){let $=um(Ce,te,dt=>{dt==="pause"?I?Se("resume").click():Ne():I||(dt==="camera"&&Ze(),dt==="recover"&&oe(),dt==="auto"&&Ie())});if(I)return;let ne=(M.KeyD||M.ArrowRight||0)-(M.KeyA||M.ArrowLeft||0),qe=!ne&&(It!==null||!!$);Ee=ne||(It!==null?yn:$?.steer||0),ht=!!(M.KeyQ||$?.reverse),Te=!!(M.KeyE||$?.hand),ce=ht?1:Math.max(M.KeyW||M.ArrowUp||0,$?.gas||0),he=Math.max(M.KeyS||M.ArrowDown||0,$?.stop||0),le=M.ShiftLeft||M.ShiftRight||$?.boost||0,Le=!!(M.KeyV||$?.back||ht),K=$?.look||0,A&&(Math.abs(Ee)>.02||ce>.035||he>.035||Te||ht)&&(A=!1),i.control_device(+qe,+ht),i.handbrake(+Te)}function jo($){if($<=0||($>.6&&Fe>3&&Ce.quality===0&&v&&(v=!1,re=.78,pe()),ze+=Math.min(.6,$),it++,Fe++,ze<.75||it<6))return;let ne=it/ze;if(Se("fps").textContent=Math.round(ne)+" fps   \xB7   "+s.domElement.width+" \xD7 "+s.domElement.height,it=ze=0,Ce.quality!==0)return;let qe=[30,45,60][Ce.rate],dt=re;if(ne<qe*.79){if(v&&(re<=.78||ne<qe*.42)){v=!1,re=1,pe();return}re=Math.max(.56,re-.14)}else ne>qe*.978&&(re=Math.min(1,re+.055));dt!==re&&pe()}function Ir($){if(globalThis.__apexWindow&&!globalThis.__apexWindow()){V?.ctx&&V.ctx.close().catch(()=>{}),s.dispose();return}let ne=Math.max(0,($-z)/1e3),qe=Math.min(ne,.25);if(z=$,y==="race"&&!nt.open&&Vo(),!I&&!R.open&&!nt.open){if(ie=qe,F+=qe,y==="menu"&&x===5&&fe.slide(qe)&&(w=!0),y==="race"){jo(ne);let dt=Math.max(0,qe-Math.max(E,0));if(E-=qe,E<=0){for(L+=dt;L>=1/120;)if(k=i.tick(ce,he,Ee,+A,x,le),L-=1/120,e[0][16]){Ne(!0);break}}D()}(w||y!=="menu"||!Ct.open&&P[x]?.driver.moving||fe.open&&(x===1||x===3||fe.demo))&&(ge(),Q(),w=!1)}de(),requestAnimationFrame(Ir)}new URLSearchParams(location.search).has("review")&&(window.review={cam:c,scene:o,fleet:P,renderer:s,w:i,drives:a,air:n,state:e,power:r,residue:t,inspect:fe,lens:Ct,select:Y,position:ge,render:Q,group:R,garageManager:We,driveHUD:q,settings:nt,prefs:Ce,camera:G,modal:Ne,hud:D,nextView:Ze,controller:Vo,get auto(){return A},get view(){return T},get paused(){return I},get audio(){return V},get inputs(){return{steer:Ee,gas:ce,stop:he,hand:Te,boost:le,reversing:ht,lookBack:Le,look:K}},get grid(){return ee.slice()},get hour(){return u},set hour($){et($)},race:be,home:Me,step:Ir,clock:Rt,get mode(){return y},get chosen(){return x},set dt($){F=$,w=!0},set speed($){k=$},set view($){T=$},set high($){v=$,pe()},get time(){return k},get count(){return E},updateWorld:mt,get light(){return m},weather:p,cast:ue,emit:g,road:Ai,frame:Jn,L:Sn}),Ir(performance.now()),Se("load").hidden=!0}x8().catch(i=>{Se("load").textContent="Unable to start \xB7 "+i,console.error(i)});
/*! Bundled license information:

three/build/three.core.js:
three/build/three.module.js:
  (**
   * @license
   * Copyright 2010-2026 Three.js Authors
   * SPDX-License-Identifier: MIT
   *)
*/
