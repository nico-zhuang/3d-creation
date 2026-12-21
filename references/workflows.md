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
