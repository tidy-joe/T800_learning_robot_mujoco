"""
03_t800_dims_.py
最简实例：直接加载 t800.xml，打印模型的维度信息。
  - nq: 广义坐标（位置）维度
  - nv: 广义速度（自由度）维度
  - nu: 执行器（电机）数量
"""
import os

import mujoco

# 用脚本所在目录定位 t800.xml，避免受运行时当前目录影响
XML_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "t800.xml")

model = mujoco.MjModel.from_xml_path(XML_PATH)

print(f"nq = {model.nq}")
print(f"nv = {model.nv}")
print(f"nu = {model.nu}")
