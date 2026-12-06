"""Defines the sqlalchemy orm for each table"""

from models.users import User
from models.task_group import TaskGroup
from models.task import Task

__all__ = [User, TaskGroup, Task]