"""质量控制领域服务：字段、状态和动作来自业务配置，数据处理骨架由基类复用。"""
from __future__ import annotations

from app.services.base import BaseModuleService


class QualityControlService(BaseModuleService):
    MODULE = "quality_control"
    ENTITY = "质控记录"
    OPERATION_TERM = "质控登记"
    ACTION_HOLD = None
    LIST_FIELDS = ["质控项目", "质控措施", "平行样", "空白样", "加标回收", "质控员", "质控日期", "备注说明"]
    REQUIRED_FIELDS = ["质控项目", "质控措施", "平行样"]
    STATUS_ORDER = ["待质控", "已质控", "合格", "不合格", "已整改"]
    ACTION_RULES = {"质控登记": "已质控", "记录结果": "合格", "判定合格": "不合格", "整改处理": "已整改"}
    NEGATIVE_ACTIONS = []
