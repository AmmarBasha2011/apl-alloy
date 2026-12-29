Last updated: 2026-12-27

# مكتبة alloy للغة APL

مكتبة alloy للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `alloy`.

## التثبيت

```
عمار مكتبة تحميل alloy
```

أو من داخل مشروعك:

```apl
استورد alloy
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `alloy`، فلازم تكون متسطبة:

```
pip install alloy-lang
```

## الكلمات اللي بتضيفها

**60 عنصراً عربياً** (الدوال: 60، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مكتبة_إنشاء_ينتيربريتير` | `alloy.create_interpreter` | دالة |
| `مكتبة_است_نوديس_AST_نود` | `alloy.ast_nodes.ASTNode` | دالة |
| `مكتبة_است_نوديس_اجينت_بلوك` | `alloy.ast_nodes.AgentBlock` | دالة |
| `مكتبة_است_نوديس_اجينت_ديفينيتيون` | `alloy.ast_nodes.AgentDefinition` | دالة |
| `مكتبة_است_نوديس_اجينت_ريفيرينك` | `alloy.ast_nodes.AgentReference` | دالة |
| `مكتبة_است_نوديس_اجينت_ستاتيمينت` | `alloy.ast_nodes.AgentStatement` | دالة |
| `مكتبة_است_نوديس_اجينت_كوماند` | `alloy.ast_nodes.AgentCommand` | دالة |
| `مكتبة_است_نوديس_اري_ليتيرال` | `alloy.ast_nodes.ArrayLiteral` | دالة |
| `مكتبة_است_نوديس_است_إلى_صف` | `alloy.ast_nodes.ast_to_tuple` | دالة |
| `مكتبة_است_نوديس_اسيجنمينت` | `alloy.ast_nodes.Assignment` | دالة |
| `مكتبة_است_نوديس_بروجرام` | `alloy.ast_nodes.Program` | دالة |
| `مكتبة_است_نوديس_بلوك` | `alloy.ast_nodes.Block` | دالة |
| `مكتبة_است_نوديس_بولين_ليتيرال` | `alloy.ast_nodes.BooleanLiteral` | دالة |
| `مكتبة_است_نوديس_بيناري_وبيراتيون` | `alloy.ast_nodes.BinaryOperation` | دالة |
| `مكتبة_است_نوديس_تول_استدعاء` | `alloy.ast_nodes.ToolCall` | دالة |
| `مكتبة_است_نوديس_تول_ديفينيتيون` | `alloy.ast_nodes.ToolDefinition` | دالة |
| `مكتبة_است_نوديس_رقم_ليتيرال` | `alloy.ast_nodes.NumberLiteral` | دالة |
| `مكتبة_است_نوديس_ستاتيمينت` | `alloy.ast_nodes.Statement` | دالة |
| `مكتبة_است_نوديس_سلسلة_وبيراتيون` | `alloy.ast_nodes.ChainOperation` | دالة |
| `مكتبة_است_نوديس_صف_اسيجنمينت` | `alloy.ast_nodes.TupleAssignment` | دالة |
| `مكتبة_است_نوديس_فور_لوب` | `alloy.ast_nodes.ForLoop` | دالة |
| `مكتبة_است_نوديس_نص_ليتيرال` | `alloy.ast_nodes.StringLiteral` | دالة |
| `مكتبة_است_نوديس_وبجيكت_ليتيرال` | `alloy.ast_nodes.ObjectLiteral` | دالة |
| `مكتبة_است_نوديس_وهيل_لوب` | `alloy.ast_nodes.WhileLoop` | دالة |
| `مكتبة_است_نوديس_وهين_ستاتيمينت` | `alloy.ast_nodes.WhenStatement` | دالة |
| `مكتبة_است_نوديس_يدينتيفير` | `alloy.ast_nodes.Identifier` | دالة |
| `مكتبة_است_نوديس_يكسبريسيون` | `alloy.ast_nodes.Expression` | دالة |
| `مكتبة_جلب_بارسير` | `alloy.get_parser` | دالة |
| `مكتبة_جلب_ليكسير` | `alloy.get_lexer` | دالة |
| `مكتبة_ريبل_الوي_REPL` | `alloy.repl.AlloyREPL` | دالة |
| `مكتبة_ريبل_الوي_REPL_شغّل` | `alloy.repl.AlloyREPL.run` | دالة |
| `مكتبة_كلي_بدء_ريبل` | `alloy.cli.start_repl` | دالة |
| `مكتبة_كلي_مين` | `alloy.cli.main` | دالة |
| `مكتبة_كلي_يكسيكوت_ملف` | `alloy.cli.execute_file` | دالة |
| `مكتبة_ينتيربريتير_إنشاء_ينتيربريتير` | `alloy.interpreter.create_interpreter` | دالة |
| `مكتبة_ينتيربريتير_شغّل_الوي_كود` | `alloy.interpreter.run_alloy_code` | دالة |
| `مكتبة_ينتيربريتير_ينتيربريتير` | `alloy.interpreter.Interpreter` | دالة |
| `مكتبة_ينتيربريتير_ينتيربريتير_فيسيت` | `alloy.interpreter.Interpreter.visit` | دالة |
| `مكتبة_ينتيربريتير_ينتيربريتير_يكسيكوت_اجينت` | `alloy.interpreter.Interpreter.execute_agent` | دالة |
| `مكتبة_ينتيربريتير_ينتيربريتير_ينتيربريت` | `alloy.interpreter.Interpreter.interpret` | دالة |
| `مكتبة_ينفيرونمينت_رونتيم_خطأ` | `alloy.environment.RuntimeError` | دالة |
| `مكتبة_ينفيرونمينت_ينفيرونمينت` | `alloy.environment.Environment` | دالة |
| `مكتبة_ينفيرونمينت_ينفيرونمينت_إنشاء_تشيلد` | `alloy.environment.Environment.create_child` | دالة |
| `مكتبة_ينفيرونمينت_ينفيرونمينت_جلب` | `alloy.environment.Environment.get` | دالة |
| `مكتبة_ينفيرونمينت_ينفيرونمينت_جلب_اجينت` | `alloy.environment.Environment.get_agent` | دالة |
| `مكتبة_ينفيرونمينت_ينفيرونمينت_جلب_تول` | `alloy.environment.Environment.get_tool` | دالة |
| `مكتبة_ينفيرونمينت_ينفيرونمينت_جلب_كل_اجينتس` | `alloy.environment.Environment.get_all_agents` | دالة |
| `مكتبة_ينفيرونمينت_ينفيرونمينت_جلب_كل_تولس` | `alloy.environment.Environment.get_all_tools` | دالة |
| `مكتبة_ينفيرونمينت_ينفيرونمينت_جلب_كل_فارس` | `alloy.environment.Environment.get_all_vars` | دالة |
| `مكتبة_ينفيرونمينت_ينفيرونمينت_جلب_كل_كوماندس` | `alloy.environment.Environment.get_all_commands` | دالة |
| `مكتبة_ينفيرونمينت_ينفيرونمينت_جلب_كوماند` | `alloy.environment.Environment.get_command` | دالة |
| `مكتبة_ينفيرونمينت_ينفيرونمينت_ديفين` | `alloy.environment.Environment.define` | دالة |
| `مكتبة_ينفيرونمينت_ينفيرونمينت_ديفين_اجينت` | `alloy.environment.Environment.define_agent` | دالة |
| `مكتبة_ينفيرونمينت_ينفيرونمينت_ديفين_تول` | `alloy.environment.Environment.define_tool` | دالة |
| `مكتبة_ينفيرونمينت_ينفيرونمينت_ديفين_كوماند` | `alloy.environment.Environment.define_command` | دالة |
| `مكتبة_ينفيرونمينت_ينفيرونمينت_ضبط` | `alloy.environment.Environment.set` | دالة |
| `مكتبة_ينفيرونمينت_ينفيرونمينت_يملك_اجينت` | `alloy.environment.Environment.has_agent` | دالة |
| `مكتبة_ينفيرونمينت_ينفيرونمينت_يملك_تول` | `alloy.environment.Environment.has_tool` | دالة |
| `مكتبة_ينفيرونمينت_ينفيرونمينت_يملك_فار` | `alloy.environment.Environment.has_var` | دالة |
| `مكتبة_ينفيرونمينت_ينفيرونمينت_يملك_كوماند` | `alloy.environment.Environment.has_command` | دالة |
