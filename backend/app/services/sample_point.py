"""采样布点领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class SamplePointService(BaseModuleService):
    MODULE = "sample_point"
    ENTITY = "采样点位"
    OPERATION_TERM = "设计方案"
    ACTION_HOLD = None
    LIST_FIELDS = ["关联地块", "点位编号", "经纬度", "采样深度", "采样介质", "布点人", "布点日期", "备注说明"]
    REQUIRED_FIELDS = ["关联地块", "点位编号", "经纬度"]
    STATUS_ORDER = ["待布设", "已布设", "已采样", "已废弃"]
    ACTION_RULES = {"设计方案": "已布设", "确认布设": "已采样", "完成采样": "已废弃", "废弃点位": "待布设"}
    NEGATIVE_ACTIONS = []
