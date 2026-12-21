from tools.normalize_markdown import normalize


def test_headings_lose_bold_emoji_and_labels() -> None:
    text = "# **Chapter I A: How Knowledge Is Made**\n\n## **🧬 1\\. Data**\n"
    assert normalize(text).text == ("# How Knowledge Is Made\n\n## 1. Data\n")


def test_seed_preamble_is_cut() -> None:
    text = (
        "# **\\*\\*\\*** Seed prompt here\n\nWrite a chapter.\n\n"
        "\\*\\*\\*\n\n# **Title**\n\nBody.\n"
    )
    result = normalize(text)
    assert result.text == "# Title\n\nBody.\n"
    assert "Write a chapter." in result.seed


def test_escapes_removed_but_line_start_kept() -> None:
    text = "# T\n\nA \\= B \\- C (see \\[AU\\]).\n\n1\\. Not a list\n"
    assert normalize(text).text == (
        "# T\n\nA = B - C (see [AU]).\n\n1\\. Not a list\n"
    )


def test_table_bars_stay_escaped() -> None:
    text = "# T\n\n| a \\| b | c \\= d |\n| --- | --- |\n"
    assert "| a \\| b | c = d |" in normalize(text).text


def test_latex_line_becomes_display_math() -> None:
    text = "# T\n\nH(X) \\= \\-\\\\sum\\_{x} p(x)  \nNext.\n"
    assert normalize(text).text == (
        "# T\n\n$$\nH(X) = -\\sum_{x} p(x)\n$$\n\nNext.\n"
    )


def test_bold_lines_become_headings_when_none_exist() -> None:
    text = (
        "**Module 4-2: Strategies**\n\n**Introduction**\n\nText.\n\n"
        "**1\\. Scoring**\n\n**1.1 Gaps**\n\n**Key Features:**\n"
    )
    out = normalize(text).text
    assert "## Strategies\n" in out
    assert "### Introduction\n" in out
    assert "### 1. Scoring\n" in out
    assert "#### 1.1 Gaps\n" in out
    assert "**Key Features:**" in out  # a lead-in, not a heading


def test_fasta_record_is_fenced() -> None:
    text = "# T\n\nExample:\n\n\\>seq1 demo\n\nACGT\n\nACGG\n\nAfter.\n"
    assert normalize(text).text == (
        "# T\n\nExample:\n\n```text\n>seq1 demo\nACGT\nACGG\n```\n\nAfter.\n"
    )


def test_lists_are_tightened_and_use_dashes() -> None:
    text = "# T\n\n* one  \n\n* two\n"
    assert normalize(text).text == "# T\n\n- one\n- two\n"


def test_base64_image_is_extracted() -> None:
    text = "# T\n\n![Loop][image1]\n\n[image1]: <data:image/png;base64,iVBO>\n"
    result = normalize(text, "01_x")
    assert "![Loop](../resources/images/01_x--1.png)" in result.text
    assert list(result.images) == ["01_x--1.png"]


def test_idempotent() -> None:
    text = (
        "**Module 1: A**\n\n**Introduction**\n\n* x\n\n* y\n\n"
        "I(x) \\= \\-\\\\log\\_2 p(x)  \n\n\\>s\n\nACGT\n"
    )
    once = normalize(text).text
    assert normalize(once).text == once
