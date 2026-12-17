"""
02_t800_info_.py
加载工作区里的 t800.xml 模型，打印模型的基本结构信息。
  - 身体部件数量 (nbody，含 world)
  - 身体关节数量 (njnt)
  - 身体电机数量 (nu)
"""
import os

import mujoco

# 用脚本所在目录定位 t800.xml，避免受运行时当前目录影响
XML_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "t800.xml")

model = mujoco.MjModel.from_xml_path(XML_PATH)

print(f"模型文件: {XML_PATH}")
print(f"身体部件数量 nbody = {model.nbody}  (含 world，实际 body = {model.nbody - 1})")
print(f"身体关节数量 njnt  = {model.njnt}")
print(f"身体电机数量 nu    = {model.nu}")
