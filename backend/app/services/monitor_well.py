"""监测井管理领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class MonitorWellService(BaseModuleService):
    MODULE = "monitor_well"
    ENTITY = "监测井档案"
    OPERATION_TERM = "建井登记"
    ACTION_HOLD = None
    LIST_FIELDS = ["井位编号", "关联地块", "井深", "成井日期", "洗井记录", "水位", "管理人", "备注说明"]
    REQUIRED_FIELDS = ["井位编号", "关联地块", "井深"]
    STATUS_ORDER = ["待建井", "已建井", "运行中", "已废弃", "已封堵"]
    ACTION_RULES = {"建井登记": "已建井", "投入运行": "运行中", "废弃登记": "已废弃", "封堵登记": "已封堵"}
    NEGATIVE_ACTIONS = []
