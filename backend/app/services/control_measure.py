"""管控措施领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class ControlMeasureService(BaseModuleService):
    MODULE = "control_measure"
    ENTITY = "管控档案"
    OPERATION_TERM = "制定措施"
    ACTION_HOLD = None
    LIST_FIELDS = ["关联地块", "管控类型", "管控范围", "管控措施", "责任单位", "执行人", "生效日期", "备注说明"]
    REQUIRED_FIELDS = ["关联地块", "管控类型", "管控范围"]
    STATUS_ORDER = ["待管控", "已管控", "管控中", "已解除", "已调整"]
    ACTION_RULES = {"制定措施": "已管控", "开始管控": "管控中", "监测运行": "已解除", "解除管控": "已调整"}
    NEGATIVE_ACTIONS = []
