"""Integrity tests for the rounded table URDF/xacro description.

Run from the repo root: pytest tests
"""
import shutil
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parent.parent
EXPECTED_LINKS = {"world", "rounded_table_base", "table_base", "table_support_leg", "table_surface"}


@pytest.fixture(scope="session")
def urdf(tmp_path_factory: pytest.TempPathFactory) -> Path:
    path = tmp_path_factory.mktemp("urdf") / "rounded_table.urdf"
    path.write_text(subprocess.run(
        ["xacro", "rounded_table.urdf.xacro"],
        cwd=REPO / "urdf", capture_output=True, text=True, check=True,
    ).stdout)
    return path


def test_urdf_is_syntactically_valid(urdf: Path) -> None:
    if shutil.which("check_urdf") is None:
        pytest.skip("check_urdf not installed (apt install liburdfdom-tools)")
    result = subprocess.run(["check_urdf", str(urdf)], capture_output=True, text=True)
    assert result.returncode == 0, result.stdout + result.stderr


def test_expected_links_exist(urdf: Path) -> None:
    links = {link.get("name") for link in ET.parse(urdf).getroot().findall("link")}
    assert EXPECTED_LINKS <= links, EXPECTED_LINKS - links


def test_tree_is_rooted_at_world(urdf: Path) -> None:
    root = ET.parse(urdf).getroot()
    children = {j.find("child").get("link") for j in root.findall("joint")}
    roots = {l.get("name") for l in root.findall("link")} - children
    assert roots == {"world"}, roots


def test_joint_limits_are_plausible(urdf: Path) -> None:
    for joint in ET.parse(urdf).getroot().findall("joint"):
        if joint.get("type") in ("revolute", "prismatic"):
            limit = joint.find("limit")
            assert limit is not None, joint.get("name")
            assert float(limit.get("lower")) < float(limit.get("upper")), joint.get("name")
