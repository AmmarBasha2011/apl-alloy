"""مولّد تلقائياً — مكتبة alloy لـ APL.

مكتبة alloy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية alloy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ALLOY_FUNCS = {
    "مكتبة_إنشاء_ينتيربريتير": "alloy.create_interpreter",
    "مكتبة_است_نوديس_AST_نود": "alloy.ast_nodes.ASTNode",
    "مكتبة_است_نوديس_اجينت_بلوك": "alloy.ast_nodes.AgentBlock",
    "مكتبة_است_نوديس_اجينت_ديفينيتيون": "alloy.ast_nodes.AgentDefinition",
    "مكتبة_است_نوديس_اجينت_ريفيرينك": "alloy.ast_nodes.AgentReference",
    "مكتبة_است_نوديس_اجينت_ستاتيمينت": "alloy.ast_nodes.AgentStatement",
    "مكتبة_است_نوديس_اجينت_كوماند": "alloy.ast_nodes.AgentCommand",
    "مكتبة_است_نوديس_اري_ليتيرال": "alloy.ast_nodes.ArrayLiteral",
    "مكتبة_است_نوديس_است_إلى_صف": "alloy.ast_nodes.ast_to_tuple",
    "مكتبة_است_نوديس_اسيجنمينت": "alloy.ast_nodes.Assignment",
    "مكتبة_است_نوديس_بروجرام": "alloy.ast_nodes.Program",
    "مكتبة_است_نوديس_بلوك": "alloy.ast_nodes.Block",
    "مكتبة_است_نوديس_بولين_ليتيرال": "alloy.ast_nodes.BooleanLiteral",
    "مكتبة_است_نوديس_بيناري_وبيراتيون": "alloy.ast_nodes.BinaryOperation",
    "مكتبة_است_نوديس_تول_استدعاء": "alloy.ast_nodes.ToolCall",
    "مكتبة_است_نوديس_تول_ديفينيتيون": "alloy.ast_nodes.ToolDefinition",
    "مكتبة_است_نوديس_رقم_ليتيرال": "alloy.ast_nodes.NumberLiteral",
    "مكتبة_است_نوديس_ستاتيمينت": "alloy.ast_nodes.Statement",
    "مكتبة_است_نوديس_سلسلة_وبيراتيون": "alloy.ast_nodes.ChainOperation",
    "مكتبة_است_نوديس_صف_اسيجنمينت": "alloy.ast_nodes.TupleAssignment",
    "مكتبة_است_نوديس_فور_لوب": "alloy.ast_nodes.ForLoop",
    "مكتبة_است_نوديس_نص_ليتيرال": "alloy.ast_nodes.StringLiteral",
    "مكتبة_است_نوديس_وبجيكت_ليتيرال": "alloy.ast_nodes.ObjectLiteral",
    "مكتبة_است_نوديس_وهيل_لوب": "alloy.ast_nodes.WhileLoop",
    "مكتبة_است_نوديس_وهين_ستاتيمينت": "alloy.ast_nodes.WhenStatement",
    "مكتبة_است_نوديس_يدينتيفير": "alloy.ast_nodes.Identifier",
    "مكتبة_است_نوديس_يكسبريسيون": "alloy.ast_nodes.Expression",
    "مكتبة_جلب_بارسير": "alloy.get_parser",
    "مكتبة_جلب_ليكسير": "alloy.get_lexer",
    "مكتبة_ريبل_الوي_REPL": "alloy.repl.AlloyREPL",
    "مكتبة_ريبل_الوي_REPL_شغّل": "alloy.repl.AlloyREPL.run",
    "مكتبة_كلي_بدء_ريبل": "alloy.cli.start_repl",
    "مكتبة_كلي_مين": "alloy.cli.main",
    "مكتبة_كلي_يكسيكوت_ملف": "alloy.cli.execute_file",
    "مكتبة_ينتيربريتير_إنشاء_ينتيربريتير": "alloy.interpreter.create_interpreter",
    "مكتبة_ينتيربريتير_شغّل_الوي_كود": "alloy.interpreter.run_alloy_code",
    "مكتبة_ينتيربريتير_ينتيربريتير": "alloy.interpreter.Interpreter",
    "مكتبة_ينتيربريتير_ينتيربريتير_فيسيت": "alloy.interpreter.Interpreter.visit",
    "مكتبة_ينتيربريتير_ينتيربريتير_يكسيكوت_اجينت": "alloy.interpreter.Interpreter.execute_agent",
    "مكتبة_ينتيربريتير_ينتيربريتير_ينتيربريت": "alloy.interpreter.Interpreter.interpret",
    "مكتبة_ينفيرونمينت_رونتيم_خطأ": "alloy.environment.RuntimeError",
    "مكتبة_ينفيرونمينت_ينفيرونمينت": "alloy.environment.Environment",
    "مكتبة_ينفيرونمينت_ينفيرونمينت_إنشاء_تشيلد": "alloy.environment.Environment.create_child",
    "مكتبة_ينفيرونمينت_ينفيرونمينت_جلب": "alloy.environment.Environment.get",
    "مكتبة_ينفيرونمينت_ينفيرونمينت_جلب_اجينت": "alloy.environment.Environment.get_agent",
    "مكتبة_ينفيرونمينت_ينفيرونمينت_جلب_تول": "alloy.environment.Environment.get_tool",
    "مكتبة_ينفيرونمينت_ينفيرونمينت_جلب_كل_اجينتس": "alloy.environment.Environment.get_all_agents",
    "مكتبة_ينفيرونمينت_ينفيرونمينت_جلب_كل_تولس": "alloy.environment.Environment.get_all_tools",
    "مكتبة_ينفيرونمينت_ينفيرونمينت_جلب_كل_فارس": "alloy.environment.Environment.get_all_vars",
    "مكتبة_ينفيرونمينت_ينفيرونمينت_جلب_كل_كوماندس": "alloy.environment.Environment.get_all_commands",
    "مكتبة_ينفيرونمينت_ينفيرونمينت_جلب_كوماند": "alloy.environment.Environment.get_command",
    "مكتبة_ينفيرونمينت_ينفيرونمينت_ديفين": "alloy.environment.Environment.define",
    "مكتبة_ينفيرونمينت_ينفيرونمينت_ديفين_اجينت": "alloy.environment.Environment.define_agent",
    "مكتبة_ينفيرونمينت_ينفيرونمينت_ديفين_تول": "alloy.environment.Environment.define_tool",
    "مكتبة_ينفيرونمينت_ينفيرونمينت_ديفين_كوماند": "alloy.environment.Environment.define_command",
    "مكتبة_ينفيرونمينت_ينفيرونمينت_ضبط": "alloy.environment.Environment.set",
    "مكتبة_ينفيرونمينت_ينفيرونمينت_يملك_اجينت": "alloy.environment.Environment.has_agent",
    "مكتبة_ينفيرونمينت_ينفيرونمينت_يملك_تول": "alloy.environment.Environment.has_tool",
    "مكتبة_ينفيرونمينت_ينفيرونمينت_يملك_فار": "alloy.environment.Environment.has_var",
    "مكتبة_ينفيرونمينت_ينفيرونمينت_يملك_كوماند": "alloy.environment.Environment.has_command",
}

ALLOY_CONSTS = {
}

IMPORT_MODULES = ['alloy', 'alloy.ast_nodes', 'alloy.cli', 'alloy.environment', 'alloy.interpreter', 'alloy.lexer', 'alloy.parser', 'alloy.repl']
IMPORT_CHECK = r"(?<![\w.])(?:alloy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ALLOY_HELP = [
    "# alloy - مكتبة alloy للغة APL",
]

_ALLOY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _alloy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ALLOY_CONSTS:
        return ALLOY_CONSTS[word]
    if word in ALLOY_FUNCS:
        return ALLOY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ALLOY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ALLOY_TOKEN.sub(_alloy_replace, text)
