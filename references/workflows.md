# Workflow recipes

Use engine `spec` as the actual grammar. Do not invent parameters from another engine.

## Sculta: mounting plate
```text
units("mm")
plate = box(120,80,12)
  | bevel(vertical,8,segs=8)
  | cut(cyl(16,20,segs=96))
  | cut(cyl(5,20,segs=64),at=[(-43,-25,0),(-43,25,0),(43,-25,0),(43,25,0)])
section(plate,0)
features(plate)
```
Expected: bounds 120x80x12 mm, one closed component, genus 5, 6 section loops, one 32mm and four 10mm bores. SVG draft only, not a fully toleranced engineering drawing. STEP analytic surface declarations are not equivalent to independent CAD re-import.

## Bob: camera-driven product scene
```text
smooth(35)
body = cyl(0.04,0.034,segs=96,z0=0) | bevel(top_rim,0.0025,segs=4) | mat("brushed_steel",roughness=0.22)
cap = cyl(0.036,0.0045,segs=96,z0=0.034) | mat("plastic",color=(0.10,0.13,0.17))
light("area",at=(-0.16,-0.22,0.27),look=(0,0,0.022),size=0.2,power=1.6)
light("area",at=(0.18,0.06,0.19),look=(0,0,0.024),size=0.15,power=0.95)
a = radians(-28 + 85*ease(t/5))
camera((0.2*sin(a),-0.2*cos(a),0.125-0.028*ease(t/5)),(0,0,0.024),fov=31)
render(size=(960,540),spp=48)
```
Geometry is independent of t; camera evolves. Keep a single verified script across all shots, parameterize camera and light only. Use separate samples for shot angles; for full 5s choose 120 frames at 24fps. For fast test of timeline, 5 frames at 1 fps gives t=0,1,2,3,4; inspect with intended time range before final fps. This Bob build rejects non-integer fps on the CLI. For alpha use transparent=true, PNG sequences, verify alpha (Metal routes transparency to CPU). Render low-res first; do not extrapolate exact speed to complex scenes. Camera/lights in GLB are frame 0 only.

## Sculta → Bob: minimal white-model previs
Build only what the camera and blocking need (SKILL.md §2): a ground slab, 3–8 landmark masses, a few coloured capsule actors, one matte material family, one sun + ambient world. No bevels, window grids, small props, trees, lamps, textures or realistic characters. Keep one Sculta file per colour group so Bob can assign a material per `load()`.

```text
# env.sculta (metres, abridged — full file in examples/previs/)
units("m")
site = box(34,44,0.2,z0=-0.2) | mat("site",color=(0.72,0.72,0.70),roughness=0.95)
wall_l = box(0.4,32,3.2,z0=0,at=(-8,2,0)) | mat("wall",color=(0.80,0.80,0.78),roughness=0.9)
gate_l = box(0.9,0.9,4.0,z0=0,at=(-3.2,8,0)) | mat("gate",color=(0.86,0.86,0.83),roughness=0.85)
gate_beam = box(7.3,1.0,0.7,z0=4.0,at=(0,8,0)) | mat("gate",color=(0.86,0.86,0.83),roughness=0.85)
stall = box(3.4,1.2,1.0,z0=0,at=(-4.8,2,0)) | mat("prop",color=(0.62,0.62,0.60),roughness=0.9)
```
```text
# actor_red.sculta — sphere head + cylinder body, one accent colour
units("m")
actor_red = cyl(0.25,1.25,segs=12,z0=0.05) | add(sphere(0.27,segs=12),at=(0,0,1.52)) | mat("actor_red",color=(0.80,0.32,0.26),roughness=0.85) | move(1.0,5.0,0)
```
```sh
for n in env actor_red actor_blue; do
  "$ENGINE" sculta eval --strict --json --scene --out "objs/$n.obj" "$n.sculta" > "objs/$n.json"
done
"$ENGINE" bob eval --strict --json --render previs.png --size 480x270 --spp 8 previs.pipe   # check framing
"$ENGINE" bob render --out previs.y4m --frames 72 --fps 24 --size 960x540 --spp 8 previs.pipe # 3.0 s
```
Bob side: `load()` each OBJ with one matte material, one `light("sun", ...)`, one `world(...)`, and a single camera whose start/look/fov encode the shot; use `e = ease(clamp(t/3, 0, 1))` for the move. Full working files: [`examples/previs/`](../examples/previs/) (9 environment parts + 2 actors, 960×540 / 72 frames / 24 fps / 3.0 s). Inspect start/middle/end at low resolution before rendering the final. If a shot doesn't need 3D to lock space or camera, skip previs and use text/reference only.

## Geometry handoff
- Direct reuse of common pipe primitives: run both current specs, copy or translate to separate named script, maintain same units and parameters, compare part count/bounds/volumes. Do not pass Sculta-only operations blindly (NURBS, remesh, unwrap, decimate etc.).
- Sculta GLB -> Blender is safer for rich multi-object arrangements. Bob OBJ/STL import is mesh-only; material and part identity need explicit reconstruction and coordinate/unit tests. Bob does not import GLB/STEP/3MF. Never use model file names as proof of geometry.
- Bob GLB -> Blender imports static geometry, PBR factors, camera, lights; procedural textures are not fully baked in. Use upstream optional Bob Blender importer (`tools/blender/bob_import.py`) only if required and authorized; otherwise reconstruct node materials. Verify selected frames in Blender after animation transfer.
- With video generation, treat reference frames as spatial constraints rather than identity guarantee. Carry narrative purpose, consistent hero props, continuity and intended angles to downstream model. When using LibTV, connect actual resource nodes and use real supported model contract; final generated video needs separate review.

## Common faults
- Shape cutters must cross both outer surfaces; don't leave thin skin. Avoid coplanar contact in subtractive operations. If strict rejects perturbation, change geometry intentionally; do not publish permissive approximate output as precise.
- A dimensional mesh may be watertight but still have wrong holes/size; inspect features and exported bounds. Zero warnings is necessary for the intended design, not sufficient.
- For Bob render failure check `bob devices`, use explicit CPU or Blender. Don't render 120 high-resolution frames before inspecting framing and 3 representative frames.
- For mixed material elements keep named objects separate; do not union just to suppress intentional joint gap warnings. Review each warning and document intent or correct geometry.
- Previs bloat: realistic mannequins, clothes/hair, textures and rows of detailed props slow iteration and leak a “game low-poly” look into downstream video. Replace them with boxes, 3–8 landmarks and coloured sphere-head/cylinder-body actors; add a detail only if the shot cannot be read without it.
