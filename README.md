# 3d-creation

用自然语言完成三维建模、产品渲染、运镜预演的 Agent Skill。一个入口，按最终产物自动路由到 [Sculta](https://github.com/wrong-nebula/sculta)、[Bob](https://github.com/Bndrwe/bob) 或 Blender，输出可编辑模型、工程文件、渲染图与短视频。

它不生成"看起来像三维的图片"——所有结果都来自真实的几何建模与渲染，并带有可复查的验证记录。

| 机械安装板（Sculta） | 微缩工业园区（Sculta） |
|---|---|
| ![安装板四视图](examples/bracket/bracket.png) | ![工业园区](examples/park/park.png) |
| 产品旋钮（Bob，Metal 路径追踪） | 桌面音箱运镜预演（Bob，3 秒 / 72 帧） |
| ![产品旋钮](examples/product/product.png) | ![音箱首帧](examples/speaker/reference-01.png) |

## 能做什么

| 你要的结果 | 路由 | 说明 |
|---|---|---|
| 工程零件、精确尺寸、STEP / 3MF 导出 | **Sculta** | 严格封闭几何检查、mm 单位、布尔/倒角/螺纹、四视图与尺寸示意图；STEP 仍须独立 CAD 复核 |
| 产品渲染图、材质灯光、简单运镜动画 | **Bob** | 路径追踪、HDRI、物理天空、程序化材质、真实摄影机与灯光；Apple Silicon 原生 Metal 为实验性构建 |
| 可编辑场景、复杂动画、骨骼与合成 | **Blender** | GLB 重导入、重建相机动画、角色与高级合成 |
| 精密工程 CAD、公差、DXF | **build123d / 专业 CAD** | 制造级设计不靠网格引擎，另走现有 CAD 流程 |
| 需要同时"精确几何 + 电影感画面" | Sculta → Bob / Blender | 同一套尺寸参数，保持物体在各镜头间形状一致 |
| 白模预演 / 给 AI 视频锁机位与走位 | **Sculta 体块 → Bob 机位渲染**（默认） | 只建最小必要粒度：地面与地标体块、球头柱身纯色角色、少量哑光灰；需要骨骼表演再转 Blender |

## 快速开始

环境要求：Node.js 18+（Sculta WASM）、可选 Rust + Xcode Command Line Tools（Bob 原生构建）、可选 Blender 5.x、ffmpeg/ffprobe。

```sh
git clone https://github.com/nico-zhuang/3d-creation.git
cd 3d-creation
sh scripts/install.sh --with-bob   # 技能 + Sculta；Apple Silicon 上顺便构建 Bob
```

脚本会把技能装到 `~/.agents/skills/3d-creation`，运行时装到 `~/.local/share/3d-creation`，最后执行 `engine doctor`。**不会**注册全局 MCP，也不会改动你的 shell 配置。

- 没有 Apple Silicon 或 Rust？省略 `--with-bob`，按 [references/runtime.md](references/runtime.md) 选择 Linux 发行版或 Docker/QEMU 方式运行 Bob。
- 手动安装 Sculta：`npm install --prefix ~/.local/share/3d-creation/sculta --ignore-scripts --save-exact sculta-3d@0.4.7`。
- 检查环境：`~/.agents/skills/3d-creation/scripts/engine doctor`。

## 怎么触发

在支持该 Skill 的 Agent（如 DeepSeek Harness）中直接描述需求即可自动匹配；也可以显式点名：

```text
用 3d-creation 做一个 120×80×12 mm 的圆角安装板，中心 Ø32 通孔，
四角各一个 Ø10 安装孔，输出 GLB、STEP 和预览图，并写清尺寸和孔位验证。
```

```text
用 3d-creation 给一款深蓝色金属圆柱桌面音箱做 3 秒产品运镜预演，
正面低位开始，升高并向右侧移动，末帧展示顶面控制区；
输出 720×404、24fps 的 MP4、首尾参考图和可编辑 .blend。
```

```text
用 3d-creation 做一个 3 秒长街白模预演：镜头从街口推进到门楼，两个角色一前一后，
红色在近处、蓝色在远处。只保留地面、两侧墙体、门楼和一个摊位；人物用球头柱身的
纯色胶囊。输出 960×540、24fps 的 MP4 和静帧。
```

想指定引擎时，在句子里说"用 Bob 渲染""要 STEP""要 .blend 可编辑场景"即可切换。

## 仓库结构

```text
SKILL.md                 技能主文件：路由、流程、验收规则
references/
  runtime.md             引擎版本、构建方式、限制与许可证
  workflows.md           具体建模/渲染/交接配方与常见故障
scripts/
  engine                 统一 CLI 分发器：sculta | bob | blender | doctor
  verify.py              产物检查：GLB 容器、引擎 JSON 诊断、MP4 帧数/解码
  install.sh             安装脚本
evals/evals.json         两项真实评估任务
docs/
  benchmark.md           对照评估原始汇总
  evaluation.md          评估方法、结果与结论
examples/                本次真实产物（模型、工程图、视频、Blender 场景）
```

## 设计原则

- **按产物选引擎**，而不是按喜好选工具；能用一个引擎解决就不引入第二个。
- **先验证几何再渲染**：严格模式检查封闭性、非流形边、警告与装配接触；尺寸由引擎特征和独立 Blender 重导入共同确认。
- **真实产物才算完成**：脚本、模型、视频、验证记录一起交付；不把预览当终稿，不把 GLB 当动画载体。
- **白模只建够用的粒度**：预演是施工图，不是最终资产；地面、地标体块、球头柱身角色、少量纯色即可，避免写实人物/贴图/成排小物拖慢迭代并污染生成结果。
- **不掩盖边界**：Bob 的 GLB 只含静态场景与帧 0 相机灯光，时间动画必须重建；Sculta 的 STEP 需独立 CAD 复核；Bob 原生 Metal 仍是实验性构建。
- **CLI 按需调用**，不把大量工具 schema 塞进每次会话。

## 评估结果（如实说明）

用两个独立任务、技能组与无技能基准组各跑一次：

| 任务 | 技能组 | 基准组 |
|---|---|---|
| 80×50×6 mm 圆角安装板，输出模型/STEP/预览/验证 | Sculta：GLB+STEP+STL+SVG，独立 Blender 与射线检查 | 自选 Sculta：同样达标，额外产出 `.blend` |
| 3 秒深蓝金属桌面音箱运镜预演，720×404 / 24fps | Bob 原生 Metal：72 帧，`.pipe` 源文件 + 重建 `.blend` | 自选 Blender Cycles：72 帧达标，分件更细、按键更清晰，耗时约 65 秒 |

**两组断言通过率都是 100%**，这轮没有拉开"能否完成"的差距；差异在路线选择、源文件形态与速度。评估中暴露的两点已补回 `SKILL.md`：要求可编辑素材时需交付重建动画的 `.blend`；产品顶面控制区要在成片角度可读。

详见 [docs/evaluation.md](docs/evaluation.md) 与 [docs/benchmark.md](docs/benchmark.md)。

## 示例文件

- [机械安装板](examples/bracket/)：`bracket.sculta` 源文件、GLB、STEP、STL、四视图 PNG、SVG 示意图
- [工业园区](examples/park/)：`park.sculta`、场景 GLB、渲染图
- [产品旋钮](examples/product/)：`product.pipe`、GLB、渲染图、3 秒运镜 MP4
- [桌面音箱](examples/speaker/)：`speaker.pipe`、GLB、`.blend`（重建相机动画）、MP4、首尾参考图
- [最小白模预演](examples/previs/)：9 个环境体块 + 2 个球头柱身角色，3 秒 / 72 帧 / 960×540 MP4 与静帧

## 第三方项目与许可

本项目不包含第三方二进制或源码，安装时从上游获取：

- [Sculta](https://github.com/wrong-nebula/sculta) — GPL-3.0-or-later。集成或分发衍生软件前请自行确认合规义务。
- [Bob](https://github.com/Bndrwe/bob) — MIT。Apple Silicon 原生 Metal 构建为实验性实现，不具备正式证明版本的保证。
- Blender — GPL，由本机已有安装提供。

本仓库自身代码与文档采用 [MIT License](LICENSE)，详见 [THIRD_PARTY.md](THIRD_PARTY.md)。
