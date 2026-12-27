# -*- coding: utf-8 -*-
"""将 KeyboardChatterBlocker 官方源码的界面文本汉化为简体中文。
仅替换面向用户的显示文本，并同步修改依赖显示文本的逻辑映射；
配置键名、枚举序列化、控件名、快捷键解析均保持英文不变。
"""
import os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "KeyboardChatterBlocker")

def patch(filename, pairs):
    path = os.path.join(ROOT, filename)
    with open(path, "r", encoding="utf-8-sig", newline="") as f:
        text = f.read()
    for old, new in pairs:
        cnt = text.count(old)
        if cnt == 0:
            raise RuntimeError(f"NOT FOUND in {filename}: {old!r}")
        text = text.replace(old, new)
        print(f"  {filename}: {cnt}x {old[:60]!r}")
    with open(path, "w", encoding="utf-8-sig", newline="") as f:
        f.write(text)

# 特殊按键下拉项与 NeedInputForm.cs 中的 switch case 一一对应
SPECIAL_KEYS = [
    ("Enter", "回车 (Enter)"),
    ("Tab", "Tab 键"),
    ("Escape", "Esc 键"),
    ("Left Ctrl", "左 Ctrl"),
    ("Right Ctrl", "右 Ctrl"),
    ("Left Alt", "左 Alt"),
    ("Right Alt", "右 Alt"),
    ("Left Shift", "左 Shift"),
    ("Right Shift", "右 Shift"),
    ("Left Windows", "左 Win"),
    ("Right Windows", "右 Win"),
    ("Mouse Left", "鼠标左键"),
    ("Mouse Right", "鼠标右键"),
    ("Mouse Middle (M3)", "鼠标中键 (M3)"),
    ("Mouse Wheel Change", "鼠标滚轮"),
    ("Mouse Side Forward (M4)", "鼠标侧键前进 (M4)"),
    ("Mouse Side Backward (M5)", "鼠标侧键后退 (M5)"),
    ("Arrow Up", "方向键 ↑"),
    ("Arrow Down", "方向键 ↓"),
    ("Arrow Right", "方向键 →"),
    ("Arrow Left", "方向键 ←"),
]

print("== MainBlockerForm.Designer.cs ==")
patch("MainBlockerForm.Designer.cs", [
    ('this.Time.HeaderText = "Time";', 'this.Time.HeaderText = "时间";'),
    ('this.Key.HeaderText = "Key";', 'this.Key.HeaderText = "按键";'),
    ('this.ChatterDelay.HeaderText = "Chatter Delay (ms)";', 'this.ChatterDelay.HeaderText = "连击间隔(毫秒)";'),
    ('this.ChatterConfigure.HeaderText = "Configure";', 'this.ChatterConfigure.HeaderText = "配置";'),
    ('this.EnabledCheckbox.Text = "Enable";', 'this.EnabledCheckbox.Text = "启用";'),
    ('this.ChatterThresholdLabel.Text = "Global Chatter Threshold:\\r\\n";',
     'this.ChatterThresholdLabel.Text = "防抖阈值(毫秒)：";'),
    # 中文标签比英文宽，右移阈值标签与数字框并加宽窗体，避免与「最小化到托盘」重叠
    ('this.ChatterThresholdLabel.Location = new System.Drawing.Point(214, 67);',
     'this.ChatterThresholdLabel.Location = new System.Drawing.Point(246, 67);'),
    ('this.ChatterThresholdBox.Location = new System.Drawing.Point(347, 65);',
     'this.ChatterThresholdBox.Location = new System.Drawing.Point(385, 65);'),
    ('this.ClientSize = new System.Drawing.Size(464, 407);',
     'this.ClientSize = new System.Drawing.Size(500, 407);'),
    ('this.MaximumSize = new System.Drawing.Size(480, 5000);',
     'this.MaximumSize = new System.Drawing.Size(516, 5000);'),
    ('this.MinimumSize = new System.Drawing.Size(480, 300);',
     'this.MinimumSize = new System.Drawing.Size(516, 300);'),
    ('"Keyboard Chatter Blocker"', '"键盘防抖助手"'),
    ('this.ContextMenuShowButton.Text = "Show Interface";', 'this.ContextMenuShowButton.Text = "显示界面";'),
    ('this.ContextMenuExitButton.Text = "Force Exit";', 'this.ContextMenuExitButton.Text = "强制退出";'),
    ('this.TrayIconCheckbox.Text = "Start In Tray";', 'this.TrayIconCheckbox.Text = "最小化到托盘";'),
    ('this.StartWithWindowsCheckbox.Text = "Start With Windows";', 'this.StartWithWindowsCheckbox.Text = "开机自动启动";'),
    ('this.ChatterLogTabPage.Text = "Chatter Log";', 'this.ChatterLogTabPage.Text = "连击日志";'),
    ('this.StatsTabPage.Text = "Stats";', 'this.StatsTabPage.Text = "统计";'),
    ('this.StatsKeyColumn.HeaderText = "Key";', 'this.StatsKeyColumn.HeaderText = "按键";'),
    ('this.StatsCountColumn.HeaderText = "Count";', 'this.StatsCountColumn.HeaderText = "次数";'),
    ('this.StatsChatterColumn.HeaderText = "Chatter";', 'this.StatsChatterColumn.HeaderText = "连击";'),
    ('this.StatsRateColumn.HeaderText = "Rate";', 'this.StatsRateColumn.HeaderText = "比率";'),
    ('this.KeysTabPage.Text = "Configure Keys";', 'this.KeysTabPage.Text = "按键设置";'),
    ('this.AddKeyButton.Text = "Add Key";', 'this.AddKeyButton.Text = "添加按键";'),
    ('this.ConfigureKeyColumn.HeaderText = "Key";', 'this.ConfigureKeyColumn.HeaderText = "按键";'),
    ('this.ConfigureThresholdColumn.HeaderText = "Chatter Threshold";',
     'this.ConfigureThresholdColumn.HeaderText = "防抖阈值";'),
    ('this.RemoveColumn.HeaderText = "Remove";', 'this.RemoveColumn.HeaderText = "移除";'),
    ('this.AutoDisableProgramsTabPage.Text = "Auto Disable Programs";',
     'this.AutoDisableProgramsTabPage.Text = "自动禁用程序";'),
    ('this.AutoDisableOnFullscreenCheckbox.Text = "Auto Disable If Any Fullscreen";',
     'this.AutoDisableOnFullscreenCheckbox.Text = "全屏时自动禁用";'),
    ('this.RemoveProgramButton.Text = "Remove From List";', 'this.RemoveProgramButton.Text = "从列表移除";'),
    ('this.AddToListButton.Text = "Add Program To List";', 'this.AddToListButton.Text = "添加程序到列表";'),
    ('this.AddProgramTextBox.Text = "Program Name";', 'this.AddProgramTextBox.Text = "程序名称";'),
    ('this.DisableOnFocusCheckbox.Text = "Disable only if focused";',
     'this.DisableOnFocusCheckbox.Text = "仅在获得焦点时禁用";'),
    ('this.otherSettingsTabPage.Text = "Other Settings";', 'this.otherSettingsTabPage.Text = "其他设置";'),
    ('this.SaveStatsCheckbox.Text = "Save Persistent Stats";', 'this.SaveStatsCheckbox.Text = "保存长期统计";'),
    ('this.SaveChatterLogCheckbox.Text = "Save Chatter Log";', 'this.SaveChatterLogCheckbox.Text = "保存连击日志";'),
    ('this.label1.Text = "Measure From:";', 'this.label1.Text = "计时起点：";'),
    ('            "Press",\n            "Release"});', '            "按下",\n            "松开"});'),
    ('this.OtherKeyResetsCheckbox.Text = "Other Keys Reset Timeout";',
     'this.OtherKeyResetsCheckbox.Text = "其他按键重置计时";'),
    ('this.AboutTab.Text = "About";', 'this.AboutTab.Text = "关于";'),
    ('this.versionAboutLabel.Text = "Version Placeholder";', 'this.versionAboutLabel.Text = "版本占位";'),
    ('this.AboutLabel5.Text = "License, source code, and more info on GitHub";',
     'this.AboutLabel5.Text = "许可证、源码及更多信息见 GitHub";'),
    ('this.AboutLavel4.Text = "Made available to the public under the terms of the MIT License.";',
     'this.AboutLavel4.Text = "依据 MIT 许可证公开发布。";'),
    ('this.AboutLabel3.Text = "Copyright (C) 2019-2026, All Rights Reserved.";',
     'this.AboutLabel3.Text = "版权所有 (C) 2019-2026，保留所有权利。";'),
    ('this.AboutLabel2.Text = "Created by Alex \\"mcmonkey\\" Goodwin and Frenetic LLC";',
     'this.AboutLabel2.Text = "由 Alex \\"mcmonkey\\" Goodwin 与 Frenetic LLC 创建";'),
    ('this.EnableNoteLabel.Text = "EnableNote";', 'this.EnableNoteLabel.Text = "";'),
    ('this.ExcludeInjectedCheckbox.Text = "Exclude Injected";', 'this.ExcludeInjectedCheckbox.Text = "排除注入按键";'),
])

print("== MainBlockerForm.cs ==")
patch("MainBlockerForm.cs", [
    ('$"Process \'{priorProcesses[0].ProcessName}\' (PID={priorProcesses[0].Id}) is already running."\n'
     '                    + " Would you like to close it?\\nYes = Close other process\\nNo = allow the duplicate\\nCancel = close this window.", "Duplicate Process Detected"',
     '$"进程 \'{priorProcesses[0].ProcessName}\' (PID={priorProcesses[0].Id}) 已在运行。"\n'
     '                    + " 是否关闭它？\\n是 = 关闭已有进程\\n否 = 允许重复运行\\n取消 = 关闭本窗口。", "检测到程序已在运行"'),
    ('"Failed to close other processes. Continue anyway?\\nYes = run duplicate\\nNo = Close", "Failed"',
     '"无法关闭已有进程。仍要继续吗？\\n是 = 允许重复运行\\n否 = 关闭", "操作失败"'),
    ('versionAboutLabel.Text = "Version: " + Application.ProductVersion;',
     'versionAboutLabel.Text = "版本：" + Application.ProductVersion;'),
    ('shortcut.Description = "Auto-Start Keyboard Chatter Blocker.";',
     'shortcut.Description = "开机自动运行键盘防抖助手。";'),
    ('$"(Automatically disabled due to {reason})"', '$"（已自动禁用：{reason}）"'),
    ('SetAutoDisable(true, "fullscreen application");', 'SetAutoDisable(true, "检测到全屏程序");'),
    ('SetAutoDisable(true, $"open process ({proc})");', 'SetAutoDisable(true, $"运行中的进程（{proc}）");'),
    ('MessageBox.Show("Error: configure keys grid misconfigured, invalid key name!", "Keyboard Chatter Blocker"',
     'MessageBox.Show("错误：按键配置表异常，存在无效键名！", "键盘防抖助手"'),
    ('MessageBox.Show("Error: chatter log grid misconfigured, invalid key name!", "Keyboard Chatter Blocker"',
     'MessageBox.Show("错误：连击日志表异常，存在无效键名！", "键盘防抖助手"'),
    ('"Program Name"', '"程序名称"'),
    ('MeasureFromComboBox.Text = Program.Blocker.MeasureMode.ToString();',
     'MeasureFromComboBox.Text = Program.Blocker.MeasureMode == KeyBlocker.MeasureFrom.Release ? "松开" : "按下";'),
    ('            if (Enum.TryParse(MeasureFromComboBox.Text, true, out KeyBlocker.MeasureFrom mode))\n'
     '            {\n'
     '                Program.Blocker.MeasureMode = mode;\n'
     '                Program.Blocker.SaveConfig();\n'
     '            }',
     '            if (MeasureFromComboBox.Text == "松开")\n'
     '            {\n'
     '                Program.Blocker.MeasureMode = KeyBlocker.MeasureFrom.Release;\n'
     '                Program.Blocker.SaveConfig();\n'
     '            }\n'
     '            else if (MeasureFromComboBox.Text == "按下")\n'
     '            {\n'
     '                Program.Blocker.MeasureMode = KeyBlocker.MeasureFrom.Press;\n'
     '                Program.Blocker.SaveConfig();\n'
     '            }'),
])

print("== KeyConfigurationForm.Designer.cs ==")
patch("KeyConfigurationForm.Designer.cs", [
    ('this.label1.Text = "New chatter threshold, in milliseconds:";',
     'this.label1.Text = "新的防抖阈值（毫秒）：";'),
    ('this.ConfigureKeyLabel.Text = "Configure Key";', 'this.ConfigureKeyLabel.Text = "配置按键";'),
    ('this.DoneButton.Text = "Done";', 'this.DoneButton.Text = "完成";'),
    ('this.WasLabel.Text = "Was: 100";', 'this.WasLabel.Text = "原值：100";'),
    ('this.GlobalLabel.Text = "Global Default: 100";', 'this.GlobalLabel.Text = "全局默认：100";'),
    ('this.Text = "Keyboard Chatter Blocker - Configure Key";', 'this.Text = "键盘防抖助手 - 配置按键";'),
])

print("== KeyConfigurationForm.cs ==")
patch("KeyConfigurationForm.cs", [
    ('"Configure Key: "', '"配置按键："'),
    ('"Global Default: "', '"全局默认："'),
    ('"Was: "', '"原值："'),
])

print("== NeedInputForm.Designer.cs ==")
need_pairs = [
    ('this.MessageLabel.Text = "Press a key, any key. The key you press will be added (unless it\\\'s already listed" +\n'
     '    ").\\r\\n\\r\\nOr, select from this dropdown list of special keys:\\r\\n";',
     'this.MessageLabel.Text = "请按任意键，按下的键会被加入列表（已在列表中的除外）。\\r\\n\\r\\n或从下拉列表中选择特殊按键：\\r\\n";'),
    ('this.GUICancelButton.Text = "Cancel";', 'this.GUICancelButton.Text = "取消";'),
    ('this.Text = "Keyboard Chatter Blocker: Need Input";', 'this.Text = "键盘防抖助手：请按键";'),
]
need_pairs += [(f'            "{en}",' if en != "Arrow Left" else f'            "{en}"}});',
                f'            "{zh}",' if en != "Arrow Left" else f'            "{zh}"}});')
               for en, zh in SPECIAL_KEYS]
patch("NeedInputForm.Designer.cs", need_pairs)

print("== NeedInputForm.cs ==")
patch("NeedInputForm.cs", [(f'case "{en}":', f'case "{zh}":') for en, zh in SPECIAL_KEYS])

print("== KeyBlocker.cs ==")
patch("KeyBlocker.cs", [
    ('$"Could not apply setting: {line}:\\n{ex}", "Failed to load config"',
     '$"无法应用设置：{line}：\\n{ex}", "配置加载失败"'),
    ('$"Could not load stats file - delete \'blocker_stats.csv\' to bypass this error:\\n{ex}", "Failed to load stats"',
     '$"无法加载统计文件——可删除 blocker_stats.csv 以跳过此错误：\\n{ex}", "统计加载失败"'),
    ('"Config file contains setting \'" + setting + "\', which names an invalid key.", "KeyboardChatterBlocker Configuration Error"',
     '"配置文件中的设置 \'" + setting + "\' 指定了无效按键。", "键盘防抖助手配置错误"'),
    ('$"Could not save stats file: is the data folder invalid, or have you opened the CSV in locking software?\\nClose any locks before pressing OK to retry.", "Failed to save stats"',
     '$"无法保存统计文件：数据目录无效，或 CSV 文件正被其他程序占用？\\n请先关闭占用程序，再点「确定」重试。", "统计保存失败"'),
])

print("ALL DONE")
