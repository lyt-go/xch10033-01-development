"""地块登记领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class PlotRegisterService(BaseModuleService):
    MODULE = "plot_register"
    ENTITY = "地块档案"
    OPERATION_TERM = "确认登记"
    ACTION_HOLD = None
    LIST_FIELDS = ["地块编号", "地块位置", "地块类型", "地块面积", "历史用途", "权属单位", "登记日期", "备注说明"]
    REQUIRED_FIELDS = ["地块编号", "地块位置", "地块类型"]
    STATUS_ORDER = ["待登记", "已登记", "详查中", "已详查", "已注销"]
    ACTION_RULES = {"确认登记": "已登记", "开始详查": "详查中", "完成详查": "已详查", "注销地块": "已注销"}
    NEGATIVE_ACTIONS = []
