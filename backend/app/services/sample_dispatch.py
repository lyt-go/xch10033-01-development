"""样品流转领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class SampleDispatchService(BaseModuleService):
    MODULE = "sample_dispatch"
    ENTITY = "流转档案"
    OPERATION_TERM = "采集登记"
    ACTION_HOLD = None
    LIST_FIELDS = ["采样点位", "样品编号", "样品类型", "采样日期", "送样日期", "接收实验室", "流转状态", "备注说明"]
    REQUIRED_FIELDS = ["采样点位", "样品编号", "样品类型"]
    STATUS_ORDER = ["已采集", "运输中", "已接收", "异常退回"]
    ACTION_RULES = {"采集登记": "运输中", "送检运输": "已接收", "接收确认": "异常退回", "退回处理": "已采集"}
    NEGATIVE_ACTIONS = []
