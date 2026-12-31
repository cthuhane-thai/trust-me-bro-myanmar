# Copy of myanmar cartoon/Blender/toon.py, changed: soft-lit colours, light mouth and brows for dark heads, no outline.
import bpy, math, numpy as np
from mathutils import Matrix, Vector
INK=(.06,.035,.03)
def lin(c): return tuple((v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4) for v in c)
def hexc(h): return tuple(int(h[i:i+2],16)/255 for i in (0,2,4))
SHINY=set()   # colours with a soft shine (bronze, gold)
def material(name,rgb,cull=False):
    m=bpy.data.materials.get(name)
    if m: return m
    m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree; n.nodes.clear()
    e=n.nodes.new('ShaderNodeBsdfPrincipled'); o=n.nodes.new('ShaderNodeOutputMaterial')
    e.inputs['Base Color'].default_value=(*lin(rgb),1); e.inputs['Roughness'].default_value=.38 if name in SHINY else .75; e.inputs['Metallic'].default_value=0; n.links.new(e.outputs[0],o.inputs[0])
    m.diffuse_color=(*lin(rgb),1); m.use_backface_culling=cull; return m
def ss(a,b,x):
    t=min(1,max(0,(x-a)/(b-a))); return t*t*(3-2*t)

class Char:
    def __init__(s,name,line=.0085):
        s.name=name; s.line=line; s.V=[];s.F=[];s.M=[];s.W=[];s.mats=[];s.keys={};s.hull=[];s.bones=[]
    def mat(s,h):
        if h not in s.mats: s.mats.append(h)
        return s.mats.index(h)
    def add(s,v,f,m,w,outline=True,line=None):
        v=np.array(v,float); 
        vol=sum(np.dot(v[q[0]],np.cross(v[q[i]],v[q[i+1]])) for q in f for i in range(1,len(q)-1))
        if vol<0: f=[tuple(reversed(q)) for q in f]
        b=len(s.V); s.V+=list(v); s.F+=[tuple(i+b for i in q) for q in f]
        s.M+=[s.mat(m)]*len(f) if isinstance(m,str) else [s.mat(x) for x in m]
        w=[w]*len(v) if isinstance(w,str) else w
        s.W+=[{x:1.} if isinstance(x,str) else x for x in w]
        if outline:
            n=np.zeros_like(v)
            for q in f:
                k=np.zeros(3)
                for i in range(1,len(q)-1): k+=np.cross(v[q[i]]-v[q[0]],v[q[i+1]]-v[q[0]])
                for i in q: n[i]+=k
            n/=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-12)
            s.hull.append((b,v+n*(line or s.line),f))
        return b
    def ell(s,c,r,m,w,rot=None,seg=28,rings=16,**k):
        R=rot or Matrix.Identity(3); v=[];f=[]
        for i in range(1,rings):
            a=math.pi*i/rings
            for j in range(seg):
                t=2*math.pi*j/seg
                v.append(tuple(Vector(c)+R@Vector((r[0]*math.sin(a)*math.cos(t),r[1]*math.sin(a)*math.sin(t),r[2]*math.cos(a)))))
        for i in range(rings-2):
            for j in range(seg):
                p=i*seg+j;q=i*seg+(j+1)%seg; f.append((p,q,q+seg,p+seg))
        n=len(v); v+=[tuple(Vector(c)+R@Vector((0,0,r[2]))),tuple(Vector(c)-R@Vector((0,0,r[2])))]
        for j in range(seg):
            f.append((n,(j+1)%seg,j)); z=(rings-2)*seg; f.append((n+1,z+j,z+(j+1)%seg))
        return s.add(v,f,m,w,**k)
    def sweep(s,cs,rs,m,wf,seg=28,flat=False,ref=(0,1,0),**k):
        """rings through centres cs with radii rs; wf(i,point)->weights; m colour or fn(ring,seg)"""
        cs=[Vector(c) for c in cs]; v=[];w=[];f=[];mm=[]
        for i,c in enumerate(cs):
            d=(cs[min(i+1,len(cs)-1)]-cs[max(i-1,0)]).normalized()
            if flat: x,y=Vector((1,0,0)),Vector((0,1,0))
            else:
                x=d.cross(Vector(ref)).normalized(); y=d.cross(x).normalized()
            for j in range(seg):
                t=2*math.pi*j/seg; p=c+x*rs[i][0]*math.cos(t)+y*rs[i][1]*math.sin(t)
                v.append(tuple(p)); w.append(wf(i,p))
        for i in range(len(cs)-1):
            for j in range(seg):
                p=i*seg+j;q=i*seg+(j+1)%seg; f.append((p,q,q+seg,p+seg)); mm.append(m if isinstance(m,str) else m(i,j))
        n=len(v); v+=[tuple(cs[0]),tuple(cs[-1])]; w+=[wf(0,cs[0]),wf(len(cs)-1,cs[-1])]
        for j in range(seg):
            z=(len(cs)-1)*seg
            f.append((n,(j+1)%seg,j)); mm.append(mm[0]); f.append((n+1,z+j,z+(j+1)%seg)); mm.append(mm[-2])
        return s.add(v,f,mm,w,**k)
    # --- drawings projected on the head
    def proj(s,x,z,off):
        a,b,h=s.hr; q=max(.02,1-(x/a)**2-(z/h)**2)
        return (x+s.hc[0],s.hc[1]-b*math.sqrt(q)-off,z+s.hc[2])
    def draw(s,pts,faces,m,off,keys={}):
        v=[s.proj(x,z,off) for x,z in pts]
        good=[]
        for q in faces:
            A=0
            for i in range(len(q)):
                a,b=pts[q[i]],pts[q[(i+1)%len(q)]]; A+=a[0]*b[1]-b[0]*a[1]
            good.append(tuple(q) if A>=0 else tuple(reversed(q)))
        b=len(s.V); s.V+=[np.array(p) for p in v]; s.F+=[tuple(i+b for i in q) for q in good]
        s.M+=[s.mat(m)]*len(good); s.W+=[{'head':1.}]*len(v)
        for kn,fn in keys.items():
            d=s.keys.setdefault(kn,{})
            for i,p in enumerate(pts):
                x,z=fn(i,*p); d[b+i]=np.array(s.proj(x,z,off))-np.array(v[i])
    def disc(s,cx,cz,rx,rz,m,off,keys={},seg=20,rr=4):
        p=[(cx,cz)];f=[]
        for i in range(1,rr+1):
            for j in range(seg):
                t=2*math.pi*j/seg; p.append((cx+rx*i/rr*math.cos(t),cz+rz*i/rr*math.sin(t)))
        for j in range(seg):
            k=(j+1)%seg; f.append((0,1+j,1+k))
            for i in range(rr-1): f.append((1+i*seg+j,1+(i+1)*seg+j,1+(i+1)*seg+k,1+i*seg+k))
        s.draw(p,f,m,off,keys)
    def eyes(s,ex,ez,rw,rh,pr,iris='2a1710'):
        for sx in(-1,1):
            c=sx*ex
            def sq(k,up=0,fl=0):
                return lambda i,x,z:(x,ez+(z-ez)*k+up*rh*(1-((x-c)/rw)**2)+fl)
            def grow(k): return lambda i,x,z:(c+(x-c)*k,ez+(z-ez)*k)
            def clip(t): return lambda i,x,z:(x,min(z,ez+t*rh))
            s.disc(c,ez,rw*1.13,rh*1.11,'fffdf5',.003,{'blink':sq(.13,-.25),'happy':sq(.17,.45),'wide':grow(1.2),'half':clip(.24)})
            s.disc(c,ez,rw,rh,'fffdf5',.006,{'blink':sq(.0,-.25),'happy':sq(.0,.45),'wide':grow(1.22),'half':clip(.1)})
            px=c-sx*rw*.12
            def mv(dx,dz): return lambda i,x,z:(x+dx,z+dz)
            for (x0,z0,r,col,o) in((px,ez-.02*rh,pr,iris,.009),(px+pr*.32,ez+pr*.4,pr*.3,'fffdf5',.012)):
                s.disc(x0,z0,r,r*1.12,col,o,{'blink':sq(.0,-.25),'happy':sq(.0,.45),'wide':(lambda i,x,z:(px+(x-px)*.8,ez+(z-ez)*.8)),'half':clip(.1),
                  'look_right':mv(-rw*.5,0),'look_left':mv(rw*.5,0),'look_up':mv(0,rh*.4),'look_down':mv(0,-rh*.4)})
            s.keys.setdefault('wink_l' if sx>0 else 'wink_r',{}).update({i:v for i,v in s.keys['blink'].items() if s.V[i][0]*sx>0})   # one eye
    def brows(s,ex,z0,w,t,m):
        N=9
        for sx in(-1,1):
            p=[]
            for i in range(N):
                u=-1+2*i/(N-1); th=t*(1-.55*u*u)
                for e in(-1,1): p.append((sx*ex+u*w,z0+.22*w*(1-u*u)+e*th))
            f=[(2*i,2*i+2,2*i+3,2*i+1) for i in range(N-1)]
            inn=lambda x:(1-sx*(x-sx*ex)/w)/2
            s.draw(p,f,m,.011,{('brow_one_l' if sx>0 else 'brow_one_r'):lambda i,x,z,inn=inn:(x,z+w*(1.0-.35*inn(x))),'brow_up':lambda i,x,z:(x,z+w*.55),'brow_angry':lambda i,x,z,inn=inn:(x,z-w*(.75*inn(x)-.12)),'brow_sad':lambda i,x,z,inn=inn:(x,z+w*(.75*inn(x)-.25))})
    def mouth(s,mz,k):
        # width, curve, open up, open down
        S={'rest':(.05,.012,0,0),'open':(.042,.004,.012,.045),'wide':(.062,.012,.006,.026),'narrow':(.028,.0,.004,.012),
           'round':(.024,.0,.02,.03),'teeth':(.055,.008,.012,.014),'smile':(.075,.034,0,0),'laugh':(.074,.03,-.004,.066),'frown':(.05,-.028,0,0)}
        N,R=19,6
        def pts(sh,u0,v0,v1,shut):
            w,c,up,dn=[a*k for a in S[sh]]; t=.0045*k; o=[]
            for i in range(N):
                u=-1+2*i/(N-1); U=u*u0
                q=math.sqrt(max(0,1-U*U)); mid=c*(U*U-.5); hi=mid+t*(1-.6*U*U)+up*q; lo=mid-t*(1-.6*U*U)-dn*q
                for j in range(R):
                    v=v0+(v1-v0)*j/(R-1)
                    o.append((U*w,mz+(mid if shut else lo+(hi-lo)*v)))
            return o
        f=[(i*R+j,(i+1)*R+j,(i+1)*R+j+1,i*R+j+1) for i in range(N-1) for j in range(R-1)]
        for col,off,u0,v0,v1,on in((getattr(s,'linecol','fffdf5'),.005,1,0,1,None),('2a1710',.008,.84,.16,.84,('open','wide','laugh','round'))):
            base=pts('rest',u0,v0,v1,on is not None); ks={}
            for n in S:
                if n=='rest': continue
                q=pts(n,u0,v0,v1,on is not None and n not in on); ks['m_'+n]=(lambda i,x,z,q=q:q[i])
            ks['m_smirk']=lambda i,x,z:(x*1.15+.006*k,z+.020*k*max(-.4,x/(.05*k)))   # one corner up
            s.draw(base,f,col,off,ks)
    def finish(s):
        V=[tuple(v) for v in s.V];F=list(s.F);M=list(s.M);W=list(s.W); ink=s.mat('INK')
        for b,hv,f in s.hull:
            o=len(V); V+=[tuple(v) for v in hv]; W+=[s.W[b+i] for i in range(len(hv))]
            F+=[tuple(reversed([i+o for i in q])) for q in f]; M+=[ink]*len(f)
        me=bpy.data.meshes.new(s.name); me.from_pydata(V,[],F); ob=bpy.data.objects.new(s.name,me); bpy.context.collection.objects.link(ob)
        for h in s.mats: me.materials.append(material('Ink',INK,True) if h=='INK' else material('C_'+h,hexc(h),True))
        me.polygons.foreach_set('material_index',M); me.polygons.foreach_set('use_smooth',[True]*len(F)); me.update()
        gs={}
        for i,w in enumerate(W):
            t=sum(w.values())
            for n,x in w.items():
                if x<=0: continue
                if n not in gs: gs[n]=ob.vertex_groups.new(name=n)
                gs[n].add([i],x/t,'REPLACE')
        ob.shape_key_add(name='Basis',from_mix=False)
        for n,d in s.keys.items():
            k=ob.shape_key_add(name=n,from_mix=False); k.value=0
            for i,x in d.items(): k.data[i].co=Vector(V[i])+Vector(x)
        ad=bpy.data.armatures.new(s.name+'_rig'); rg=bpy.data.objects.new(s.name+'_rig',ad); bpy.context.collection.objects.link(rg)
        bpy.context.view_layer.objects.active=rg; bpy.ops.object.mode_set(mode='EDIT')
        for n,h,t,p in s.bones:
            e=ad.edit_bones.new(n); e.head=h; e.tail=t
            if p: e.parent=ad.edit_bones[p]
        bpy.ops.object.mode_set(mode='OBJECT')
        miss=set(gs)-set(b[0] for b in s.bones); assert not miss,miss
        ob.parent=rg; md=ob.modifiers.new('Rig','ARMATURE'); md.object=rg
        return rg,ob

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc=bpy.context.scene
    for e in('BLENDER_EEVEE','BLENDER_EEVEE_NEXT'):
        try: sc.render.engine=e; break
        except TypeError: pass
    sc.view_settings.view_transform='Standard'; sc.eevee.taa_render_samples=16
    w=bpy.data.worlds.new('W'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(*lin(hexc('bfe3df')),1)
    return sc
