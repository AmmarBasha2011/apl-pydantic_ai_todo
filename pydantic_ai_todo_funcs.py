"""مولّد تلقائياً — مكتبة pydantic_ai_todo لـ APL.

مكتبة pydantic_ai_todo للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pydantic_ai_todo، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYDANTIC_AI_TODO_FUNCS = {
    "بيدانتيك_ي_تودو_أنواع_تودو": "pydantic_ai_todo.types.Todo",
    "بيدانتيك_ي_تودو_أنواع_تودو_ستاتوس_حدّث": "pydantic_ai_todo.types.TodoStatusUpdate",
    "بيدانتيك_ي_تودو_أنواع_تودو_عنصر": "pydantic_ai_todo.types.TodoItem",
    "بيدانتيك_ي_تودو_تولسيت_إنشاء_تودو_تولسيت": "pydantic_ai_todo.toolset.create_todo_toolset",
    "بيدانتيك_ي_تودو_تولسيت_جلب_تودو_سيستيم_برومبت": "pydantic_ai_todo.toolset.get_todo_system_prompt",
    "بيدانتيك_ي_تودو_تولسيت_جلب_تودو_سيستيم_برومبت_اسينك": "pydantic_ai_todo.toolset.get_todo_system_prompt_async",
    "بيدانتيك_ي_تودو_ستوراج_إنشاء_ستوراج": "pydantic_ai_todo.storage.create_storage",
    "بيدانتيك_ي_تودو_ستوراج_اسينك_بوستجريس_ستوراج": "pydantic_ai_todo.storage.AsyncPostgresStorage",
    "بيدانتيك_ي_تودو_ستوراج_اسينك_بوستجريس_ستوراج_أضف_تودو": "pydantic_ai_todo.storage.AsyncPostgresStorage.add_todo",
    "بيدانتيك_ي_تودو_ستوراج_اسينك_بوستجريس_ستوراج_أغلق": "pydantic_ai_todo.storage.AsyncPostgresStorage.close",
    "بيدانتيك_ي_تودو_ستوراج_اسينك_بوستجريس_ستوراج_احذف_تودو": "pydantic_ai_todo.storage.AsyncPostgresStorage.remove_todo",
    "بيدانتيك_ي_تودو_ستوراج_اسينك_بوستجريس_ستوراج_جلب_تودو": "pydantic_ai_todo.storage.AsyncPostgresStorage.get_todo",
    "بيدانتيك_ي_تودو_ستوراج_اسينك_بوستجريس_ستوراج_جلب_تودوس": "pydantic_ai_todo.storage.AsyncPostgresStorage.get_todos",
    "بيدانتيك_ي_تودو_ستوراج_اسينك_بوستجريس_ستوراج_حدّث_تودو": "pydantic_ai_todo.storage.AsyncPostgresStorage.update_todo",
    "بيدانتيك_ي_تودو_ستوراج_اسينك_بوستجريس_ستوراج_ضبط_تودوس": "pydantic_ai_todo.storage.AsyncPostgresStorage.set_todos",
    "بيدانتيك_ي_تودو_ستوراج_اسينك_بوستجريس_ستوراج_ينيتياليز": "pydantic_ai_todo.storage.AsyncPostgresStorage.initialize",
    "بيدانتيك_ي_تودو_ستوراج_اسينك_تودو_ستوراج_بروتوكول": "pydantic_ai_todo.storage.AsyncTodoStorageProtocol",
    "بيدانتيك_ي_تودو_ستوراج_اسينك_تودو_ستوراج_بروتوكول_أضف_تودو": "pydantic_ai_todo.storage.AsyncTodoStorageProtocol.add_todo",
    "بيدانتيك_ي_تودو_ستوراج_اسينك_تودو_ستوراج_بروتوكول_احذف_تودو": "pydantic_ai_todo.storage.AsyncTodoStorageProtocol.remove_todo",
    "بيدانتيك_ي_تودو_ستوراج_اسينك_تودو_ستوراج_بروتوكول_جلب_تودو": "pydantic_ai_todo.storage.AsyncTodoStorageProtocol.get_todo",
    "بيدانتيك_ي_تودو_ستوراج_اسينك_تودو_ستوراج_بروتوكول_جلب_تودوس": "pydantic_ai_todo.storage.AsyncTodoStorageProtocol.get_todos",
    "بيدانتيك_ي_تودو_ستوراج_اسينك_تودو_ستوراج_بروتوكول_حدّث_تودو": "pydantic_ai_todo.storage.AsyncTodoStorageProtocol.update_todo",
    "بيدانتيك_ي_تودو_ستوراج_اسينك_تودو_ستوراج_بروتوكول_ضبط_تودوس": "pydantic_ai_todo.storage.AsyncTodoStorageProtocol.set_todos",
    "بيدانتيك_ي_تودو_ستوراج_اسينك_ريديس_ستوراج": "pydantic_ai_todo.storage.AsyncRedisStorage",
    "بيدانتيك_ي_تودو_ستوراج_اسينك_ريديس_ستوراج_أضف_تودو": "pydantic_ai_todo.storage.AsyncRedisStorage.add_todo",
    "بيدانتيك_ي_تودو_ستوراج_اسينك_ريديس_ستوراج_أغلق": "pydantic_ai_todo.storage.AsyncRedisStorage.close",
    "بيدانتيك_ي_تودو_ستوراج_اسينك_ريديس_ستوراج_احذف_تودو": "pydantic_ai_todo.storage.AsyncRedisStorage.remove_todo",
    "بيدانتيك_ي_تودو_ستوراج_اسينك_ريديس_ستوراج_جلب_تودو": "pydantic_ai_todo.storage.AsyncRedisStorage.get_todo",
    "بيدانتيك_ي_تودو_ستوراج_اسينك_ريديس_ستوراج_جلب_تودوس": "pydantic_ai_todo.storage.AsyncRedisStorage.get_todos",
    "بيدانتيك_ي_تودو_ستوراج_اسينك_ريديس_ستوراج_حدّث_تودو": "pydantic_ai_todo.storage.AsyncRedisStorage.update_todo",
    "بيدانتيك_ي_تودو_ستوراج_اسينك_ريديس_ستوراج_ضبط_تودوس": "pydantic_ai_todo.storage.AsyncRedisStorage.set_todos",
    "بيدانتيك_ي_تودو_ستوراج_اسينك_ريديس_ستوراج_ينيتياليز": "pydantic_ai_todo.storage.AsyncRedisStorage.initialize",
    "بيدانتيك_ي_تودو_ستوراج_اسينك_ميموري_ستوراج": "pydantic_ai_todo.storage.AsyncMemoryStorage",
    "بيدانتيك_ي_تودو_ستوراج_اسينك_ميموري_ستوراج_أضف_تودو": "pydantic_ai_todo.storage.AsyncMemoryStorage.add_todo",
    "بيدانتيك_ي_تودو_ستوراج_اسينك_ميموري_ستوراج_احذف_تودو": "pydantic_ai_todo.storage.AsyncMemoryStorage.remove_todo",
    "بيدانتيك_ي_تودو_ستوراج_اسينك_ميموري_ستوراج_جلب_تودو": "pydantic_ai_todo.storage.AsyncMemoryStorage.get_todo",
    "بيدانتيك_ي_تودو_ستوراج_اسينك_ميموري_ستوراج_جلب_تودوس": "pydantic_ai_todo.storage.AsyncMemoryStorage.get_todos",
    "بيدانتيك_ي_تودو_ستوراج_اسينك_ميموري_ستوراج_حدّث_تودو": "pydantic_ai_todo.storage.AsyncMemoryStorage.update_todo",
    "بيدانتيك_ي_تودو_ستوراج_اسينك_ميموري_ستوراج_ضبط_تودوس": "pydantic_ai_todo.storage.AsyncMemoryStorage.set_todos",
    "بيدانتيك_ي_تودو_ستوراج_تودو_ستوراج": "pydantic_ai_todo.storage.TodoStorage",
    "بيدانتيك_ي_تودو_ستوراج_تودو_ستوراج_بروتوكول": "pydantic_ai_todo.storage.TodoStorageProtocol",
    "بيدانتيك_ي_تودو_كابابيليتي_تودو_كابابيليتي": "pydantic_ai_todo.capability.TodoCapability",
    "بيدانتيك_ي_تودو_كابابيليتي_تودو_كابابيليتي_جلب_تولسيت": "pydantic_ai_todo.capability.TodoCapability.get_toolset",
    "بيدانتيك_ي_تودو_كابابيليتي_تودو_كابابيليتي_جلب_سيرياليزاتيون_اسم": "pydantic_ai_todo.capability.TodoCapability.get_serialization_name",
    "بيدانتيك_ي_تودو_كابابيليتي_تودو_كابابيليتي_جلب_ينستروكتيونس": "pydantic_ai_todo.capability.TodoCapability.get_instructions",
    "بيدانتيك_ي_تودو_يفينتس_تودو_يفينت": "pydantic_ai_todo.events.TodoEvent",
    "بيدانتيك_ي_تودو_يفينتس_تودو_يفينت_نوع": "pydantic_ai_todo.events.TodoEventType",
    "بيدانتيك_ي_تودو_يفينتس_تودو_يفينت_يميتير": "pydantic_ai_todo.events.TodoEventEmitter",
    "بيدانتيك_ي_تودو_يفينتس_تودو_يفينت_يميتير_عند": "pydantic_ai_todo.events.TodoEventEmitter.on",
    "بيدانتيك_ي_تودو_يفينتس_تودو_يفينت_يميتير_عند_ديليتيد": "pydantic_ai_todo.events.TodoEventEmitter.on_deleted",
    "بيدانتيك_ي_تودو_يفينتس_تودو_يفينت_يميتير_عند_ستاتوس_تشانجيد": "pydantic_ai_todo.events.TodoEventEmitter.on_status_changed",
    "بيدانتيك_ي_تودو_يفينتس_تودو_يفينت_يميتير_عند_كريتيد": "pydantic_ai_todo.events.TodoEventEmitter.on_created",
    "بيدانتيك_ي_تودو_يفينتس_تودو_يفينت_يميتير_عند_كومبليتيد": "pydantic_ai_todo.events.TodoEventEmitter.on_completed",
    "بيدانتيك_ي_تودو_يفينتس_تودو_يفينت_يميتير_عند_وبداتيد": "pydantic_ai_todo.events.TodoEventEmitter.on_updated",
    "بيدانتيك_ي_تودو_يفينتس_تودو_يفينت_يميتير_وف": "pydantic_ai_todo.events.TodoEventEmitter.off",
    "بيدانتيك_ي_تودو_يفينتس_تودو_يفينت_يميتير_يميت": "pydantic_ai_todo.events.TodoEventEmitter.emit",
}

PYDANTIC_AI_TODO_CONSTS = {
    "بيدانتيك_ي_تودو_ADD_TODO_ديسكريبتيون": "pydantic_ai_todo.ADD_TODO_DESCRIPTION",
    "بيدانتيك_ي_تودو_ADD_سوبتاسك_ديسكريبتيون": "pydantic_ai_todo.ADD_SUBTASK_DESCRIPTION",
    "بيدانتيك_ي_تودو_GET_افيلابل_TASKS_ديسكريبتيون": "pydantic_ai_todo.GET_AVAILABLE_TASKS_DESCRIPTION",
    "بيدانتيك_ي_تودو_READ_TODO_ديسكريبتيون": "pydantic_ai_todo.READ_TODO_DESCRIPTION",
    "بيدانتيك_ي_تودو_SET_ديبيندينسي_ديسكريبتيون": "pydantic_ai_todo.SET_DEPENDENCY_DESCRIPTION",
    "بيدانتيك_ي_تودو_TODO_TOOL_ديسكريبتيون": "pydantic_ai_todo.TODO_TOOL_DESCRIPTION",
    "بيدانتيك_ي_تودو_TODO_سيستيم_برومبت": "pydantic_ai_todo.TODO_SYSTEM_PROMPT",
    "بيدانتيك_ي_تودو_احذف_TODO_ديسكريبتيون": "pydantic_ai_todo.REMOVE_TODO_DESCRIPTION",
    "بيدانتيك_ي_تودو_تولسيت_ADD_TODO_ديسكريبتيون": "pydantic_ai_todo.toolset.ADD_TODO_DESCRIPTION",
    "بيدانتيك_ي_تودو_تولسيت_ADD_سوبتاسك_ديسكريبتيون": "pydantic_ai_todo.toolset.ADD_SUBTASK_DESCRIPTION",
    "بيدانتيك_ي_تودو_تولسيت_GET_افيلابل_TASKS_ديسكريبتيون": "pydantic_ai_todo.toolset.GET_AVAILABLE_TASKS_DESCRIPTION",
    "بيدانتيك_ي_تودو_تولسيت_READ_TODO_ديسكريبتيون": "pydantic_ai_todo.toolset.READ_TODO_DESCRIPTION",
    "بيدانتيك_ي_تودو_تولسيت_SET_ديبيندينسي_ديسكريبتيون": "pydantic_ai_todo.toolset.SET_DEPENDENCY_DESCRIPTION",
    "بيدانتيك_ي_تودو_تولسيت_TODO_TOOL_ديسكريبتيون": "pydantic_ai_todo.toolset.TODO_TOOL_DESCRIPTION",
    "بيدانتيك_ي_تودو_تولسيت_TODO_سيستيم_برومبت": "pydantic_ai_todo.toolset.TODO_SYSTEM_PROMPT",
    "بيدانتيك_ي_تودو_تولسيت_احذف_TODO_ديسكريبتيون": "pydantic_ai_todo.toolset.REMOVE_TODO_DESCRIPTION",
    "بيدانتيك_ي_تودو_تولسيت_حدّث_TODO_ستاتوس_ديسكريبتيون": "pydantic_ai_todo.toolset.UPDATE_TODO_STATUS_DESCRIPTION",
    "بيدانتيك_ي_تودو_تولسيت_حدّث_TODO_ستاتوسيس_ديسكريبتيون": "pydantic_ai_todo.toolset.UPDATE_TODO_STATUSES_DESCRIPTION",
    "بيدانتيك_ي_تودو_حدّث_TODO_ستاتوس_ديسكريبتيون": "pydantic_ai_todo.UPDATE_TODO_STATUS_DESCRIPTION",
    "بيدانتيك_ي_تودو_حدّث_TODO_ستاتوسيس_ديسكريبتيون": "pydantic_ai_todo.UPDATE_TODO_STATUSES_DESCRIPTION",
    "بيدانتيك_ي_تودو_ستوراج_TYPE_تشيكينج": "pydantic_ai_todo.storage.TYPE_CHECKING",
    "بيدانتيك_ي_تودو_كابابيليتي_TODO_سيستيم_برومبت": "pydantic_ai_todo.capability.TODO_SYSTEM_PROMPT",
    "بيدانتيك_ي_تودو_يفينتس_تودو_يفينت_نوع_ديليتيد": "pydantic_ai_todo.events.TodoEventType.DELETED",
    "بيدانتيك_ي_تودو_يفينتس_تودو_يفينت_نوع_ستاتوس_تشانجيد": "pydantic_ai_todo.events.TodoEventType.STATUS_CHANGED",
    "بيدانتيك_ي_تودو_يفينتس_تودو_يفينت_نوع_كريتيد": "pydantic_ai_todo.events.TodoEventType.CREATED",
    "بيدانتيك_ي_تودو_يفينتس_تودو_يفينت_نوع_كومبليتيد": "pydantic_ai_todo.events.TodoEventType.COMPLETED",
    "بيدانتيك_ي_تودو_يفينتس_تودو_يفينت_نوع_وبداتيد": "pydantic_ai_todo.events.TodoEventType.UPDATED",
}

IMPORT_MODULES = ['pydantic_ai_todo', 'pydantic_ai_todo.capability', 'pydantic_ai_todo.events', 'pydantic_ai_todo.storage', 'pydantic_ai_todo.toolset', 'pydantic_ai_todo.types']
IMPORT_CHECK = r"(?<![\w.])(?:pydantic_ai_todo)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYDANTIC_AI_TODO_HELP = [
    "# pydantic_ai_todo - مكتبة pydantic_ai_todo للغة APL",
]

_PYDANTIC_AI_TODO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pydantic_ai_todo_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYDANTIC_AI_TODO_CONSTS:
        return PYDANTIC_AI_TODO_CONSTS[word]
    if word in PYDANTIC_AI_TODO_FUNCS:
        return PYDANTIC_AI_TODO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYDANTIC_AI_TODO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYDANTIC_AI_TODO_TOKEN.sub(_pydantic_ai_todo_replace, text)
