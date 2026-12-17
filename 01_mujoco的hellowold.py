"""
01_mujoco 的 hello world
功能：一个木块在重力作用下自由下落，每隔 200ms 打印一次木块高度，初始高度 1m。
依赖：pip install mujoco
运行：python 01_mujoco的hellowold.py
"""
import mujoco

# ===== 需求参数（集中为常量）=====
H0 = 1.0              # 木块初始高度 (m)
PRINT_INTERVAL = 0.2  # 打印间隔 (s)，即 200ms
SIM_DURATION = 10.0   # 最长模拟时长 (s)，落地静止后会提前结束
SHOW_VIEWER = True   # 想看可视化就改成 True（需要有显示环境）

# 内联 MJCF 模型：单文件交付，不依赖外部 xml
XML = f"""
<mujoco model="block_fall">
  <option gravity="0 0 -9.81" timestep="0.002"/>
  <worldbody>
    <light pos="0 0 3" dir="0 0 -1"/>
    <geom name="ground" type="plane" size="5 5 0.1" rgba="0.9 0.9 0.9 1"/>
    <body name="block" pos="0 0 {H0}">
      <freejoint/>
      <geom name="box" type="box" size="0.1 0.1 0.1" rgba="0.8 0.2 0.2 1"/>
    </body>
  </worldbody>
</mujoco>
"""

model = mujoco.MjModel.from_xml_string(XML)
data = mujoco.MjData(model)

# timestep 默认 0.002s，200ms 对应 100 步；用"步数整除"触发打印，
# 避免 wall-clock 与仿真时间不同步造成的抖动。
steps_per_print = max(1, int(round(PRINT_INTERVAL / model.opt.timestep)))

print(f"木块初始高度: {H0} m，每 {PRINT_INTERVAL * 1000:.0f} ms 打印一次高度")
print(f"{'时间(s)':>10} {'高度(m)':>10}")
print(f"{data.time:10.3f} {data.qpos[2]:10.4f}")  # 先打印 t=0 的初始高度

viewer = None
if SHOW_VIEWER:
    try:
        import mujoco.viewer
        viewer = mujoco.viewer.launch_passive(model, data)
    except Exception as e:
        print(f"[提示] 无法启动可视化窗口，将仅以打印模式运行：{e}")
        viewer = None

step_count = 0
while data.time < SIM_DURATION:
    mujoco.mj_step(model, data)
    step_count += 1

    if viewer is not None:
        viewer.sync()

    # 每 200ms 打印一次：自由关节的平移在 qpos[0..2]，z 高度取 qpos[2]
    if step_count % steps_per_print == 0:
        print(f"{data.time:10.3f} {data.qpos[2]:10.4f}")

    # 落地静止判定：box 半边长 0.1，落地后中心高度约 0.1m
    if data.qpos[2] <= 0.101 and abs(data.qvel[2]) < 0.01 and data.time > 0.05:
        print(f"木块已落地静止 (t={data.time:.3f}s, 高度={data.qpos[2]:.4f}m)，模拟结束。")
        break

if viewer is not None:
    viewer.close()
