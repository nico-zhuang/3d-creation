---
name: 3d-creation
description: Create and inspect actual editable 3D geometry, industrial parts, architectural massing, product visualization, camera blocking, director's previs, short deterministic 3D animations and transparent compositing assets using Sculta, Bob, Blender or build123d. Trigger for 三维建模、白模、工业园区体块、产品三维样机、机械结构、三维分镜、摄影机轨迹、运镜预演、爆炸图动画、3D素材、GLB/STL/STEP/3MF exports; including video tasks that need explicit spatial geometry. Not for ordinary AI image/video generation, 2D diagrams, or replacing a requested native CAD workflow.
---

# 3D Creation

Deliver actual geometry and reproducible scripts, not a generated picture pretending to be a model. Choose the least complex engine that meets the **final artifact** requirements. This skill supplies spatial assets and previs; for a complete video, load the applicable video workflow skill and follow its delivery rules. Do not silently change the requested video model or bypass LibTV authorization. **做白模预演时先读 §2：复杂度按“控制镜头所需”封顶，不要把预演做成最终场景资产。**

## 1. Choose route by output

| Required result | Route | Reason / boundary |
|---|---|---|
| Single part, precise dimensions, fast booleans, layout, STEP/3MF, sectional clues | Sculta | Strict mesh checks, millimetre units, engineering previews. STEP export still needs independent CAD validation before manufacture. |
| Product still, materials, camera/lights, simple object motion or repeatable orbit | Bob | Path tracer, actual cameras, lights, script-per-frame motion. Local Apple Silicon build is experimental, not formally verified. |
| Mixed scene: exact geometry + cinematic render | Start geometry in Sculta; then Bob if common pipe ops or OBJ/STL work; otherwise Blender | Preserve source units and identity. Bob cannot import GLB/STEP/3MF; use Blender for GLB handoff. Never assume entire scripts are interchangeable. |
| 白模预演 / 白模参考视频（给 AI 视频锁空间、机位、走位与切镜） | **Sculta 体块 → Bob 机位渲染**（默认）；需要骨骼表演、复杂动作、物理或原生 `.blend` 编辑再用 Blender | 按 §2 的最小必要粒度建模；比完整 Blender 场景更快、更小、迭代更快。先用低分辨率预览，再接下游生成。 |
| Rigged characters, dialogue blocking, complex choreography, physical simulation, complex compositing, precise Blender editing | Blender | Use its native animation and richer capabilities. Do not pretend Bob GLB contains its camera animation. |
| Manufacturing tolerance, B-Rep design/editing, engineering DXF | build123d / CAD | Prefer OpenCASCADE-backed precision. For DXF load the dedicated dxf skill. Validate dimensions, tolerances and CAD re-import. |

Use a single geometry source across shots. A product should not change shape between reference frames. A semantic script is a better source of truth than a screenshot. Use draft geometry only as draft; explicitly label generated products, non-manufacturing CAD and previs.

## 2. 白模预演：只建“恰好够用”的粒度

白模是给镜头、站位、空间关系和切镜时间用的施工图，不是最终场景资产。视频模型只需要读懂体量、位置、朝向、运动和明暗；多余细节既拖慢迭代，也会把生成结果拉向“精致低模/游戏感”，或让不该继承的道具、服装、人脸进入成片。默认按下面的最小粒度做，并优先用 **Sculta → Bob**（更轻、更快、可脚本化），不要为预演先搭一套完整 Blender 场景。

**先判断要不要做**：场景简单、人物位置能由文字或参考图说清、单镜头无复杂运镜时，直接用文字/参考图，不做白模。需要锁定空间关系、机位轨迹、人物走位或切镜时间时才做，且只做当前镜头、当前分镜需要的那一部分；先有分镜/镜头表，再做白模。

| 必须建 | 可以省 | 预演阶段不要建 |
|---|---|---|
| 地面、道路、墙、楼板等决定体量与透视线的大块；影响构图的建筑轮廓和故事地标（门楼、柜台、大屏、桌椅） | 只在背景出现、不影响构图的道具；文字能交代的环境 | 写实人体、五官、头发、眼镜、帽子、服装、手指 |
| 人物：**球头 + 柱身/方身**的纯色胶囊，按角色配色区分；需要方向感时加一个朝向块 | 手掌、鞋、衣褶、配饰、名牌；复杂骨骼 | 骨骼绑定/表情/精细动作、写实角色、游戏级角色 |
| 两种左右的哑光灰区分体块，角色用醒目纯色（如红/蓝/黄）；一盏日光/环境光够用 | 贴图、写实材质、反射、程序化纹理、复杂布光 | 材质库、倒角、窗格、百叶、屋顶设备、管线、招牌小字 |
| 取景会扫到的重复物用少量体块示意，或直接省略 | 树、灯、旗杆、车、座椅等只做整体体量 | 逐棵细树、每盏路灯、每辆带轮子的车、栏杆花格、成排小物件 |

做法与验收：
- 先列 3–8 个“故事地标”，每个用一两个盒子/圆柱表达；角色站在走位点，相机只写起点、终点、注视点、FOV、时长与切镜时间。整个预演场景通常不超过约 20 个独立体块；开始做倒角、阵列小物或逐棵环境前，先停下来确认它是否真的影响构图。
- 先用 480×270 / 640×360、低 spp 抽首/中/尾帧，确认“谁在哪、和谁什么关系、镜头怎么走、什么时候切”；确认后再出目标分辨率成片。默认 720p/24fps 足够做参考，除非上游明确要求更高。
- 成片里一眼读不出的细节就删；白模里出现的东西视频模型容易继承——不要把写实人脸、服装 logo、复杂家具、细节材质带进参考视频。
- 白模只锁空间与控制信息，不承诺最终画风、人物一致性；生成端仍按上游技能/模型契约执行。可参考 [最小预演配方](references/workflows.md#sculta--bob-minimal-white-model-previs)。

## 3. Discover installed runtime without changing settings

`ENGINE="$HOME/.agents/skills/3d-creation/scripts/engine"` (or resolve from this skill's actual installed directory). Run `"$ENGINE" doctor`, then `"$ENGINE" sculta spec` or `"$ENGINE" bob spec`. Use topic specs only as needed. See [runtime](references/runtime.md) if missing or build differs; do not install anything automatically. No global MCP registration. Existing project assets must not be overwritten; use a new output directory.

## 4. Author and verify

- 白模预演先套 §2 的粒度：体块、地标、球头柱身角色、单一哑光材质；不要为预演添加写实角色、贴图、倒角或成排环境小物。
- Work in explicit units (Sculta `units("mm")` for parts; both engines Z-up; metres for scenes); note that GLB uses metres/Y-up. Check bounds after export, not just authoring. Bob default metres; do not assume unit handling across exporters.
- Put dimensions and placement at top-level parameters; name independent solids by function. Keep materials separate in Bob (boolean may discard other material). Keep separate assemblies separate, verify contact/intent rather than merging just to remove warnings.
- Establish geometry and camera plan before rendering: target, camera path, lens/FOV, framing, lighting direction, object scale, and start/end intent. If a shot is a transition, specify the motivated visual match and spatial rule; don't use arbitrary orbit as a substitute for a meaningful shot.
- Run strict evaluation with machine-readable diagnostics, inspect every part for watertightness, non-manifold/boundaries, warnings, expected component count, sizes, intended holes/contacts; correct unintended errors. Scene assemblies can intentionally have multiple components or contacts. For manufactured geometry use independent CAD checks; never infer tolerances from screenshots.
- Preview and visually inspect PNG (whole scene, framing and legibility). Then export final deliverables. `--scene` is required for all named parts, not just the last-modified part. For Bob, camera/lights are carried in static scene GLB; temporal script must be preserved separately.
- Verify actual GLB import in Blender if handoff requested; inspect object names/types, dimensions, material factors and camera/lights. Procedural material fidelity requires Bob Blender add-on or explicit node reconstruction; don't claim exact parity from import alone.
- When the brief asks for a **后续可编辑三维素材**, deliver a native Blender scene (`.blend`) with the camera animation rebuilt from the same parameters when using Bob, not only a static GLB; verify framing at start/middle/end and state that it is a reconstruction, not a pixel-identical re-render. For product control areas, make labels/knobs/buttons legible in the hero angle and check them in actual frames.
- For animation, first render a few frames at low resolution/spp, inspect start/middle/end and camera/subject continuity; then render the requested duration and fps. Use FFmpeg to encode and ffprobe + full decode to check exact frame count, duration and artifact integrity. Bob supports Y4M/PNG sequences, not direct finished MP4. A rendered previs is not a finished live-action film. For complex characters and longer shots use Blender or downstream video tools.
- Keep source script, actual artifacts, verification evidence and a brief handoff note. Deliver useful source/GLB/STEP/PNG/MP4 links rather than claiming a run without files.

## 5. Concrete commands

Sculta (engineering):
```sh
"$ENGINE" sculta eval --strict --json --critique --out part.glb,part.step,part.stl --render part.png --draw part.svg part.sculta > part-result.json
"$ENGINE" sculta eval --strict --json --scene --out scene.glb --render scene.png --view iso scene.sculta > scene-result.json
```
Bob (visual):
```sh
"$ENGINE" bob eval --strict --json --scene --out shot.glb --render shot.png --size 960x540 --spp 48 shot.pipe > shot-result.json
"$ENGINE" bob render --out check.png --frames 5 --fps 1 --size 480x270 --spp 8 shot.pipe # t=0..4 for this 5-second example
# Example: 5 s / 24 fps. Adjust for actual brief, not always orbit.
"$ENGINE" bob render --out shot.y4m --frames 120 --fps 24 --size 480x270 --spp 8 shot.pipe
ffmpeg -v error -i shot.y4m -c:v libx264 -pix_fmt yuv420p -movflags +faststart shot.mp4
ffprobe -v error -show_entries stream=width,height,r_frame_rate,nb_frames:format=duration -of json shot.mp4
ffmpeg -v error -i shot.mp4 -f null -
```
For precise timeline review, sample the actual intended duration (e.g. three previews using fixed shot parameters or representative frames), not just the first three frames. Bob `--preview` is not final quality. Metal may fail on unsupported scenes; test `--cpu` explicitly, or hand off to Blender. Do not silently downgrade requested resolution or duration.

Run the bundled read-only checker for persisted outputs when useful: `python3 "$HOME/.agents/skills/3d-creation/scripts/verify.py" shot.mp4 --frames 120 --fps 24 --size 480x270` (also accepts `.glb` or engine result `.json`). It checks actual container/diagnostic fields and full video decode; it does not replace visual or independent CAD checks. Read [examples and handoff](references/workflows.md) for pipe semantics, geometry-to-visual handoff and common failure modes.
