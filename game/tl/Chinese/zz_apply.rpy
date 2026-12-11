# 失忆症28：双重永恒 · 简体中文 · 语言与字体启用
#
# 背景：原版是俄语游戏，界面字体全部是只有西里尔/拉丁字形的字体
#       （Underdog、Neucha、PT Sans 等），没有简体汉字。
#       翻译成中文后，这些字渲染不出来 —— 表现为一排方框 □□□ 或整行空白。
#
# 对策：把游戏用到的所有字体，在引擎层统一换成带简体汉字的 NotoSansSC。

init -1000 python:
    # 1) 语言钉死在中文。原版只在首次启动弹语言选择，之后不再设置，
    #    导致中文翻译虽然存在但从未启用。
    config.language = "Chinese"

    # 中文字体路径（必须在最早阶段定义，供下面的字体替换表使用）
    ZH_FONT = "fonts/NotoSansSC-Regular.otf"


init -100 python:
    # 2) 引擎层字体替换表。
    #    任何字体加载请求都会先查这张表，命中就换成中文字体。
    #    这比逐个改 style 更底层、更可靠，且不影响布局与字号。
    #
    #    格式：键 (字体名, 粗体, 斜体) -> 值 (字体名, 粗体, 斜体)
    #    注意！值是三元组，不能只写字体路径：
    #      renpy/text/font.py 里是  fn, bold, italics = map.get(t, t)
    #      只写字符串会被按字符解包，直接 ValueError 崩溃。
    for _f in (
        "PT_Sans-Web-Regular.ttf", "PT_Sans-Web-Italic.ttf", "PT_Sans-Web-Bold.ttf",
        "Neucha.ttf", "Marmelad-Regular.ttf", "Underdog-Regular.ttf",
        "Caveat-Regular.ttf", "tovari-sans.otf", "frenchpress.ttf",
        "Comic_CAT.otf", "NotoSansJP.otf", "PretendardJP-Regular.otf",
        "AmaticSC-Regular.ttf", "AmazHand_First.ttf", "AmazHand_First_Hard.ttf",
        "Arsenal-Italic.ttf", "Bellota-BoldItalic.ttf",
        "OldNewspaperTypes-Regular.ttf", "ofont.ru_Unutterable.ttf",
        "BadScript-Regular.ttf", "Cuprum-Italic.ttf", "Lobster-Regular.ttf",
        "LTSuperior-Regular.otf", "CormorantInfant-SemiBoldItalic.ttf",
        "Comfortaa-VariableFont_wght.ttf", "BalsamiqSans-Italic.ttf",
        "DejaVuSans.ttf", "DejaVuSans-Bold.ttf",
        "Pangolin-Regular.ttf", "Saytag-Regular 3.ttf",
    ):
        config.font_replacement_map[(_f, False, False)] = (ZH_FONT, False, False)
        config.font_replacement_map[(_f, True, False)] = (ZH_FONT, False, False)
        config.font_replacement_map[(_f, False, True)] = (ZH_FONT, False, False)
        config.font_replacement_map[(_f, True, True)] = (ZH_FONT, False, False)


style default:
    font "fonts/NotoSansSC-Regular.otf"

style say_dialogue:
    font "fonts/NotoSansSC-Regular.otf"

style say_label:
    font "fonts/NotoSansSC-Regular.otf"

style namebox:
    font "fonts/NotoSansSC-Regular.otf"

style input:
    font "fonts/NotoSansSC-Regular.otf"


# 3) 兜底：遍历所有已存在样式，把仍指向原版西里尔字体的换成中文字体。
init 9999 python:

    ZH_OLD_FONTS = {
        "PT_Sans-Web-Regular.ttf", "PT_Sans-Web-Italic.ttf", "PT_Sans-Web-Bold.ttf",
        "Neucha.ttf", "Marmelad-Regular.ttf", "Underdog-Regular.ttf",
        "Caveat-Regular.ttf", "tovari-sans.otf", "frenchpress.ttf",
        "Comic_CAT.otf", "NotoSansJP.otf", "PretendardJP-Regular.otf",
        "AmaticSC-Regular.ttf", "AmazHand_First.ttf", "AmazHand_First_Hard.ttf",
        "Arsenal-Italic.ttf", "Bellota-BoldItalic.ttf",
        "OldNewspaperTypes-Regular.ttf", "ofont.ru_Unutterable.ttf",
        "BadScript-Regular.ttf", "Cuprum-Italic.ttf", "Lobster-Regular.ttf",
        "LTSuperior-Regular.otf", "CormorantInfant-SemiBoldItalic.ttf",
        "Comfortaa-VariableFont_wght.ttf", "BalsamiqSans-Italic.ttf",
        "DejaVuSans.ttf", "DejaVuSans-Bold.ttf",
    }

    _changed = 0

    for _n in dir(style):
        if _n.startswith("_"):
            continue
        try:
            _st = getattr(style, _n)
            _cur = _st.font
        except Exception:
            continue
        if not isinstance(_cur, str):
            continue
        if _cur.rsplit("/", 1)[-1] in ZH_OLD_FONTS:
            try:
                _st.font = ZH_FONT
                _changed += 1
            except Exception:
                pass
