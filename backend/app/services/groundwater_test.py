"""地下水检测领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class GroundwaterTestService(BaseModuleService):
    MODULE = "groundwater_test"
    ENTITY = "地下水数据"
    OPERATION_TERM = "安排采样"
    ACTION_HOLD = None
    LIST_FIELDS = ["关联监测井", "检测项目", "检出值", "地下水标准", "判定结论", "采样人", "采样日期", "备注说明"]
    REQUIRED_FIELDS = ["关联监测井", "检测项目", "检出值"]
    STATUS_ORDER = ["待采样", "已采样", "已检测", "达标", "超标"]
    ACTION_RULES = {"安排采样": "已采样", "采样完成": "已检测", "检测录入": "达标", "判定结论": "超标"}
    NEGATIVE_ACTIONS = []
