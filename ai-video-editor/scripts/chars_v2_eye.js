function eye(g,x,sc){const k=1.12;const e=new THREE.Group();e.position.set(x*1.0,.02,0);const z=.8*sc;
 const w=ball(.2*sc*k,0xffffff,0,0,z,1,1.12,.5);
 const P=new THREE.Group();P.position.set(0,-.012*sc,0);
 const ir=ball(.15*sc*k,0x3a2210,0,0,z+.07*sc,1,1.08,.3);const ir2=ball(.105*sc*k,0x8a5420,0,-.015*sc,z+.085*sc,1,1.05,.3);
 const pu=ball(.07*sc*k,0x050505,0,0,z+.1*sc,1,1,.3);
 const h1=ball(.045*sc*k,0xffffff,-.05*sc,.065*sc,z+.115*sc,1,1,.3);const h2=ball(.02*sc*k,0xffffff,.055*sc,-.055*sc,z+.115*sc,1,1,.3);
 h1.castShadow=h2.castShadow=false;P.add(ir,ir2,pu,h1,h2);e.add(w,P);
 const lash=mk(new THREE.TorusGeometry(.205*sc*k,.02*sc,6,20,Math.PI*.9),M(0x0a0a0a),0,.03*sc,z+.04*sc,false);lash.rotation.z=Math.PI*.05;lash.scale.set(1,.95,.45);e.add(lash);
 e.userData.p=P;g.add(e);return e;}
