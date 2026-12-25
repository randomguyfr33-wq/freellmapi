from land import *
M=['male_casualsuit01','male_casualsuit02','male_casualsuit03','male_casualsuit05','male_worksuit01','toigo_male_double-breasted_suit','male_elegantsuit01'];W=['female_casualsuit02','female_sportsuit01','female_elegantsuit01','toigo_female_suit','toigo_female_double-breasted_suit','female_casualsuit01']
def row(names,who):
    def f():
        world((.5,.55,.6),.5);floor(20,10,plain((.2,.2,.2)));area((-2,-4,4),(0,0,1),2,300)
        for i,n in enumerate(names): h=make(who,outfit=n,tex={},st=None,hair=None);h.stand();h.apply();h.rig.location=((i-(len(names)-1)/2)*.75,0,0)
        cam((0,-9,1),(0,0,.95),13);bpy.context.scene.camera.data.sensor_fit='AUTO';return (lambda t:None),1
    return f
def li():
    world((.35,.4,.5),.3);e,E,p=lion();area((-1,-2,2),(0,0,.8),1,60);cam((-.55,-1.7,1.05),(0,-.2,.86),32);return (lambda t:None),1
def cr():
    world((.35,.4,.5),.6);floor(5,5,plain((.4,.35,.25)));e,p=crab();area((-1,-1,1),(0,0,0),.5,20);p(.3,1,.5);cam((.12,-.42,.22),(0,0,.03),36);return (lambda t:p(t,1,.5)),1
def ha():
    world((.35,.4,.5),.6);h=make('guy',st=None);h.stand();h.arm('R',(-.15,-.35,1.45),fingers=(0,-.25,1),palm=(0,1,.25));h.curl('R',0,4);h.apply();area((-1,-2,2),(0,-.3,1.5),.5,30);cam((-.13,-.85,1.62),(-.15,-.4,1.55),22);return (lambda t:None),1
FN=dict(M=row(M[:4],'guy'),N=row(M[4:],'guy'),W=row(W[:3],'woman'),X=row(W[3:],'woman'),L=li,C=cr,H=ha);SPEED=1;CUTS=[(k,i,0) for i,k in enumerate(FN)]
