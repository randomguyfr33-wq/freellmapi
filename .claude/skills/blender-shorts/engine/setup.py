from cast import *
def clear(): bpy.ops.wm.read_factory_settings(use_empty=True)
def area(loc,to,size,power,col=(1,1,1),spread=180):
    l=bpy.data.lights.new('a','AREA');l.energy=power;l.size=size;l.color=col;l.spread=math.radians(spread);o=bpy.data.objects.new('a',l);bpy.context.scene.collection.objects.link(o);o.location=loc;o.rotation_euler=(V(to)-V(loc)).to_track_quat('-Z','Y').to_euler();return o
def world(c=(.05,.06,.08),s=1):
    w=bpy.data.worlds.new('w');bpy.context.scene.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=(*c,1);b.inputs[1].default_value=s
def cam(loc,to,fov=25,focus=None,f=1.6):
    S=bpy.context.scene;c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);S.collection.objects.link(o);S.camera=o;o.location=loc;o.rotation_euler=(V(to)-V(loc)).to_track_quat('-Z','Y').to_euler();c.sensor_fit='VERTICAL';c.angle=math.radians(fov);c.dof.use_dof=focus is not None;c.dof.focus_distance=focus or 1;c.dof.aperture_fstop=f;c.clip_start=.02;return o
def cyc(w=540,h=960,spp=16,look='AgX - Medium High Contrast',exp=0):
    S=bpy.context.scene;S.render.engine='CYCLES';S.cycles.samples=spp;S.cycles.use_adaptive_sampling=True;S.cycles.adaptive_threshold=.06;S.cycles.use_denoising=True;S.cycles.denoiser='OPENIMAGEDENOISE';S.cycles.max_bounces=4;S.cycles.diffuse_bounces=2;S.cycles.glossy_bounces=2;S.cycles.transparent_max_bounces=12;S.cycles.transmission_bounces=3;S.cycles.caustics_reflective=S.cycles.caustics_refractive=False;S.cycles.sample_clamp_indirect=3;S.render.use_persistent_data=True;S.render.resolution_x=w;S.render.resolution_y=h;S.render.hair_type='STRIP';S.view_settings.view_transform='AgX';S.view_settings.look=look;S.view_settings.exposure=exp
def shot(f): bpy.context.scene.render.filepath=os.path.abspath(f);bpy.ops.render.render(write_still=True)
